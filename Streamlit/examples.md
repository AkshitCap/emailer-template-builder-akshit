# Email HTML Example

This is the original working example HTML that previously lived in `SKILL.md`. Preserve this structure unless a specific email design requires a change.

```html
<!DOCTYPE html><html><head>
	<title></title>
	<style type="text/css">
*{box-sizing: border-box;font-family: sans-serif !important; font-family: sans-serif;}
body{       margin: 0;        padding: 0;    }     img.banner{       width: 100%;   } p{font-size: 18px;direction: rtl;} .txtfont2{font-size: 13px;}.txtfont1{font-size: 10px;}
         @media only screen and (min-width: 326px) and (max-width: 638px) { img.banner{width: 100%;      }
         .abc{height: 300px !important;} .text{font-size: 14px !important;} }     
         @media only screen and (max-width: 323px){      table[class=outerlayer]{width: 317px !important;}        td[class=txtfont2] {font-size: 8px!important;line-height: 12px!important;}       img.banner{          width: 100%;      } td[class=tdlen1]     {     height:2px!important;}  p{font-size: 18px;direction: rtl;}  }
         @media only screen and (max-width: 767px;){
         	.text{
         		font-size: 14px !important;
         	}
         }
	</style>
</head>
<body style="cursor: auto;">

<!-- preheader text starts here -->
<div style="display: none;font-family:Arial,Helvetica,Verdana,sans-serif; font-size: 9px;text-align: center;">{{preheader_text}}</div>
<!-- preheader text ends here -->



<table align="center" border="0" cellpadding="0" cellspacing="0" class="outerlayer" style="font-family:'Patron'; width:600px">
	<tbody>

		<!-- View in Browser code starts here -->
		<tr>
			<td>
				<table align="center" border="0" cellpadding="0" cellspacing="0" style="margin:0 auto">
					<tbody>
						<tr>
							<td align="center" height="30" style="font-size:11px; font-family:Verdana, Geneva, sans-serif;color:gray;">If you have difficulties viewing this mail, click <a href="http://eu.intouch.capillarytech.com/business_controller/campaigns/emails/links/view.php?utrack={{user_id_b64}}&amp;mtrack={{outbox_id_b64}}" target="_blank">here</a></td>
						</tr>
					</tbody>
				</table>
			</td>
		</tr>
		<!-- View in Browser code ends here -->



		<!-- Single image in a row code starts here -->
		<tr>
			<td align="center"><img alt="" class="banner" src="images/cropped/.png" style="border:none; display:block" width="600"></td>
		</tr>
		<!-- Single image in a row code ends here -->



		<!-- Multi image in single row code starts here --> 
		<tr>
			<td>
				<table cellpadding="0" cellspacing="0" border="0" style="margin:0 auto; width:100%">
					<tbody>
						<tr>
							<td>
								<img src="images/cropped/.png" style="width: 100%;max-width: 600px;border: 0px;display: block;">
								
							</td>
							<td> 
								<img src="images/cropped/.png" style="width: 100%;max-width: 600px;border: 0px;display: block;">
								
							</td>
							<td> 
								<img src="images/cropped/.png" style="width: 100%;max-width: 600px;border: 0px;display: block;">
								
							</td>
						</tr>
					</tbody>
				</table>
			</td>
		</tr>
		<!-- Multi image in single row code ends here --> 



		<!-- single line text code starts here --> 
		<tr>
			<td style="padding: 5px 20px 20px 20px;">
				<table border="0" cellpadding="0" cellspacing="0" style="width:100%; margin:0 auto;">
					<tbody>
					<tr>
						<td style="font-size:16px;font-family: arial,helvetica,sans-serif; font-weight: bold;color: #fff; border-radius: 7px; background-color:#b41e3c;line-height: 100%; padding: 7px 0px 7px 10px;">Lucky Draw Coupon Code: {{coupoun_code}}</td>
					</tr>
					</tbody>
				</table>
			</td>
		</tr>
		<!-- single line text code ends here --> 



		<!-- Multi image and text in single row code starts here -->
		<tr>
			<td>
				<table cellpadding="0" cellspacing="0" border="0" style="margin:0 auto; width:100%">
					<tbody>
						<tr>
							<td width="370" height="47" style="width:370px;height:47px; vertical-align:top;">
								<img src="images/cropped/row2_col1.png"
									style="width: 100%;max-width: 600px;border: 0px;display: block;">

							</td>
							<td width="141" height="47" style="width:141px;height:47px;vertical-align:top;">
								<table cellpadding="0" cellspacing="0" border="0" style="margin:0 auto; width:100%">
									<tbody>
										<tr>
											<td width="141" height="47" style="font-size: 15px;font-family: arial, helvetica, sans-serif;
										text-align: center;width:141px;height:47px;">Custom</td>
										</tr>
									</tbody>
								</table>
							</td>
							<td width="89" height="47" style="width:89px;height:47px; vertical-align:top;">
								<img src="images/cropped/row2_col3.png"
									style="width: 100%;max-width: 600px;border: 0px;display: block;">

							</td>
						</tr>
					</tbody>
				</table>
			</td>
		</tr>
		<!-- Multi image and text in single row code ends here -->



		<!-- Multi image and text in one container(different row and columns) code starts here-->
		<tr>
			<td style="background-color: #000;">
				<table cellpadding="0" cellspacing="0" border="0" style="margin:0 auto; width:100%">
					<tbody>
						<tr>
							<td width="337" style="width:337px; vertical-align:top;">
								<img src="images/cropped/.png" style="width: 100%;max-width: 600px;border: 0px;display: block;">
								
							</td>
							<td width="263" style="width:263px; vertical-align:top; background-color:#000000;">
								<table cellpadding="0" cellspacing="0" border="0" style="margin:0 auto; width:100%">
									<tbody>
										<tr>
											<td width="85" style="width:85px;">
												<img src="images/cropped/.png" style="width: 100%;max-width: 600px;border: 0px;display: block;">
											</td>
											<td width="178" style="width:178px;">
												<img src="images/cropped/.png" style="width: 100%;max-width: 600px;border: 0px;display: block;">
											</td>
										</tr>
										<tr>
											<td colspan="2" style="font-size: 9px;font-family: arial, helvetica, sans-serif;color: #bababa;background-color: #000000;line-height: 160%;padding: 6px 0px 2px 0px;">Turner Morrison Building, Bank Street, NGN Vidya Road, Horniman Circle, Fort, Mumbai - 400001</td>
										</tr>
										<tr>
											<td colspan="2" style="font-size: 9px;
											font-family: arial, helvetica, sans-serif;
											color: #bababa;
											background-color: #000000;
											line-height: 160%;
											padding: 2px 0px 0px 0px;">Concierge Contact - <a href="tel:+919422399900" style="color:#bababa; text-decoration:underline;">+91 9422399900</a><br>*Terms &amp; Conditions apply</td>
										</tr>
									</tbody>
								</table>
							</td>
						</tr>
					</tbody>
				</table>
			</td>
		</tr>
		<!-- Multi image and text in one container(different row and columns) code ends here-->



		<!-- Unsubscribe code starts here --> 
		<tr>
        	<td>
        		<table align="center" border="0" cellpadding="0" cellspacing="0" style="margin:0 auto; max-width:600px; width:100%">
        			<tbody>
        				<tr>
        					<td align="center" colspan="5" style="font-family:Verdana, Geneva, sans-serif; font-size:11px; color:gray; padding:7px 0 5px 0;">To remove your email address from our mailing list , please click on {{unsubscribe}}</td>
        				</tr>
        			</tbody>
        		</table>
        	</td>
        </tr>
		<!-- Unsubscribe code ends here --> 
	</tbody>
</table>


</body></html>
```
