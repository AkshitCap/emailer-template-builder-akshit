import streamlit as st
from streamlit_image_coordinates import streamlit_image_coordinates
from PIL import Image
import anthropic
import os
import json
import zipfile
import io

# 1. Page Configuration & Title
st.set_page_config(page_title="Production Emailer Builder", layout="wide")
st.title("✉️ Production-Ready Emailer Builder")
st.caption("Upload your design mockup, click to define slices, and generate code.")

# 2. Initialize Anthropic Client Safely
api_key = os.getenv("ANTHROPIC_API_KEY")
if not api_key:
    st.error("🔒 Missing Anthropic API Key. Please configure it in your environment/hosting settings.")
    st.stop()
client = anthropic.Anthropic(api_key=api_key)

# 3. Load your strict HTML source of truth (examples.md)
try:
    with open("examples.md", "r", encoding="utf-8") as f:
        examples_content = f.read()
except FileNotFoundError:
    st.error("❌ 'examples.md' not found in the root directory. Please make sure it is uploaded.")
    st.stop()

# 4. Initialize Session State to remember bounding box clicks
if "boxes" not in st.session_state:
    st.session_state.boxes = []
if "click_history" not in st.session_state:
    st.session_state.click_history = []

# --- SIDEBAR: Image Upload ---
with st.sidebar:
    st.header("1. Upload Design")
    uploaded_file = st.file_uploader("Choose a mockup image (PNG/JPG)", type=["png", "jpg", "jpeg"])
    
    if st.button("Reset Bounding Boxes"):
        st.session_state.boxes = []
        st.session_state.click_history = []
        st.rerun()

# --- MAIN INTERFACE ---
if uploaded_file is not None:
    # Load and normalize image size if needed (e.g., standardizing to 600px width for emailers)
    base_image = Image.open(uploaded_file)
    canvas_w = 600
    aspect_ratio = base_image.height / base_image.width
    canvas_h = int(canvas_w * aspect_ratio)
    image_resized = base_image.resize((canvas_w, canvas_h), Image.Resampling.LANCZOS)

    col1, col2 = st.columns([2, 1])

    with col1:
        st.header("2. Click to Slice Design")
        st.info("💡 Instructions: Click the **Top-Left** corner, then the **Bottom-Right** corner of an image area to create a box.")
        
        # Display the image and track pixel click coordinates
        value = streamlit_image_coordinates(image_resized, key="canvas")
        
        if value is not None:
            current_click = (value["x"], value["y"])
            # Prevent registering duplicate clicks if streamlit reruns
            if not st.session_state.click_history or st.session_state.click_history[-1] != current_click:
                st.session_state.click_history.append(current_click)
                
                # If we have a pair of clicks, calculate a bounding box (x, y, width, height)
                if len(st.session_state.click_history) % 2 == 0:
                    p1 = st.session_state.click_history[-2]
                    p2 = st.session_state.click_history[-1]
                    
                    x_min, x_max = min(p1[0], p2[0]), max(p1[0], p2[0])
                    y_min, y_max = min(p1[1], p2[1]), max(p1[1], p2[1])
                    box_w = x_max - x_min
                    box_h = y_max - y_min
                    
                    box_name = f"row{len(st.session_state.boxes) + 1}_col1"
                    st.session_state.boxes.append({
                        "name": box_name,
                        "x": x_min, "y": y_min, "w": box_w, "h": box_h
                    })
                    st.rerun()

    with col2:
        st.header("3. Defined Layout Grid")
        if not st.session_state.boxes:
            st.warning("No slices created yet. Click on the image to generate boxes.")
        else:
            # Build the layout grid string dynamically to mimic what you used to paste manually
            layout_specification = f"EMAIL LAYOUT — {canvas_w}px × {canvas_h}px\n"
            layout_specification += "══════════════════════════════════════════════════════════════\n\n"
            layout_specification += "IMAGE FILES (crop from reference design):\n"
            
            for box in st.session_state.boxes:
                st.write(f"📂 **{box['name']}** — `crop({box['x']}, {box['y']}, {box['w']}, {box['h']})`")
                layout_specification += f"{box['name']}.png → crop(x={box['x']}, y={box['y']}, w={box['w']}, h={box['h']})\n"
            
            st.text_area("Generated Structural Layout Prompt Data:", layout_specification, height=150)

        # --- TRIGGER GENERATION PIPELINE ---
        if st.session_state.boxes and st.button("🚀 Generate Production Emailer", type="primary"):
            with st.spinner("Processing crops and generating bulletproof HTML..."):
                
                # A. Crop the images into an in-memory dictionary using Pillow
                cropped_images = {}
                for box in st.session_state.boxes:
                    cropped_img = image_resized.crop((box['x'], box['y'], box['x'] + box['w'], box['y'] + box['h']))
                    # Save bytes to memory buffer so we don't pollute local disk space
                    img_buffer = io.BytesIO()
                    cropped_img.save(img_buffer, format="PNG")
                    cropped_images[f"images/cropped/{box['name']}.png"] = img_buffer.getvalue()

                # B. Build System Prompt by reading SKILL.md logic combined with examples.md constraints
                system_prompt = f"""
                You are an expert email developer. You generate raw, production-ready, email-client-compatible HTML.
                
                CRITICAL INSTRUCTION: Every emailer MUST start from the working HTML skeleton in the reference blueprint below. 
                Do not generate scaffolding from scratch. Maintain the exact table wrappers, head resets, typography classes, 
                and media queries. Compute dynamic cell widths and heights based on the layout grid provided.
                
                STRICT REFERENCE BLUEPRINT:
                {examples_content}
                """

                user_prompt = f"""
                Generate the final index.html using the reference blueprint rules.
                
                Here is the layout specification grid based on the user's box crops:
                {layout_specification}
                
                Output ONLY valid raw HTML wrapped inside an HTML code block. No explanations, no markdown notes.
                """

                # C. API call to Claude
                response = client.messages.create(
                    model="claude-3-5-sonnet-20241022",
                    max_tokens=4000,
                    system=system_prompt,
                    messages=[{"role": "user", "content": user_prompt}]
                )
                
                # D. Parse HTML response text cleanly
                raw_content = response.content[0].text
                if "```html" in raw_content:
                    html_code = raw_content.split("```html")[1].split("```")[0].strip()
                elif "```" in raw_content:
                    html_code = raw_content.split("```")[1].split("```")[0].strip()
                else:
                    html_code = raw_content.strip()

                # E. Build the shippable zip archive dynamically in memory
                zip_buffer = io.BytesIO()
                with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
                    # Write the newly generated index.html
                    zip_file.writestr("index.html", html_code)
                    # Write the in-memory cropped image assets (excluding original reference)
                    for path, img_bytes in cropped_images.items():
                        zip_file.writestr(path, img_bytes)

                zip_buffer.seek(0)
                
                st.success("🎉 Emailer Built Successfully!")
                
                # F. Deliver Download Button to User
                st.download_button(
                    label="💾 Download email-template.zip",
                    data=zip_buffer,
                    file_name="email-template.zip",
                    mime="application/zip",
                    use_container_width=True
                )