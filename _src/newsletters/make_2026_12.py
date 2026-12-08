# Builds the December 2026 Latine newsletter (general bookings, festive bookings, Christmas Day, New Year).
# Run:  python3 _src/newsletters/make_2026_12.py   ->  _src/newsletters/2026-12-december-bookings.html
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://latinemayfair.com/'
UTM = '?utm_source=newsletter&utm_medium=email&utm_campaign=december_bookings'
BOOK = 'https://www.opentable.co.uk/r/latine-mayfair-reservations-london?restref=474459&lang=en-GB'
BOOK_XMAS = BOOK + '&dateTime=2026-12-25T13%3A00&covers=2'
SERIF = "'Cormorant Garamond',Georgia,'Times New Roman',serif"
CAPS = "'Julius Sans One',Arial,Helvetica,sans-serif"
BODY = "Georgia,'Times New Roman',serif"

SUBJECT = 'Open on Christmas Day, and all through December'
PREVIEW = 'Festive menus, a private room for parties, tables on 25 December and two menus for New Year.'


def block(img, alt, eyebrow, title, price, lines, label, href, last=False):
    """One image + text row in the dark section. Stacks on phones."""
    pad = '38px 30px 58px 30px' if last else '38px 30px 0 30px'
    rows = '<br>'.join(lines)
    divider = '' if last else '''
  <tr>
    <td bgcolor="#1D2A24" style="background:#1D2A24;padding:38px 30px 0 30px;">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="border-top:1px solid #3A4A42;font-size:0;line-height:0;height:1px;">&nbsp;</td></tr></table>
    </td>
  </tr>'''
    return f'''
  <tr>
    <td align="center" bgcolor="#1D2A24" style="background:#1D2A24;padding:{pad};font-size:0;">
      <!--[if mso]><table role="presentation" width="540" cellpadding="0" cellspacing="0" border="0"><tr><td width="250" valign="top"><![endif]-->
      <div class="col" style="display:inline-block;width:100%;max-width:250px;vertical-align:top;">
        <a href="{href}"><img src="{img}" width="250" alt="{alt}" style="width:100%;height:auto;display:block;"></a>
      </div>
      <!--[if mso]></td><td width="290" valign="top"><![endif]-->
      <div class="col" style="display:inline-block;width:100%;max-width:290px;vertical-align:top;">
        <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">
          <tr>
            <td class="colpad" align="left" style="padding:2px 0 0 28px;text-align:left;">
              <div style="font-family:{CAPS};font-size:10px;line-height:16px;letter-spacing:3px;text-transform:uppercase;color:#D9C49A;">{eyebrow}</div>
              <div style="font-family:{SERIF};font-size:30px;line-height:34px;color:#F3EEE3;padding-top:8px;">{title}</div>
              <div style="font-family:{SERIF};font-style:italic;font-size:19px;line-height:24px;color:#D9C49A;padding-top:4px;">{price}</div>
              <div style="font-family:{BODY};font-size:14px;line-height:23px;color:#D5D0C4;padding-top:14px;">{rows}</div>
              <table role="presentation" class="btn-c" cellpadding="0" cellspacing="0" border="0" style="margin-top:20px;">
                <tr>
                  <td align="center" style="border:1px solid #B99B62;">
                    <a href="{href}" style="display:inline-block;padding:13px 22px;font-family:{CAPS};font-size:11px;line-height:14px;letter-spacing:2.5px;text-transform:uppercase;color:#D9C49A;text-decoration:none;">{label}</a>
                  </td>
                </tr>
              </table>
            </td>
          </tr>
        </table>
      </div>
      <!--[if mso]></td></tr></table><![endif]-->
    </td>
  </tr>{divider}'''


HTML = f'''<!DOCTYPE html>
<html lang="en" xmlns="http://www.w3.org/1999/xhtml" xmlns:v="urn:schemas-microsoft-com:vml" xmlns:o="urn:schemas-microsoft-com:office:office">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>{SUBJECT}</title>
<!--[if mso]><xml><o:OfficeDocumentSettings><o:PixelsPerInch>96</o:PixelsPerInch></o:OfficeDocumentSettings></xml><![endif]-->
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Julius+Sans+One&display=swap" rel="stylesheet">
<style>
  body {{ margin:0; padding:0; background:#EAE4D4; -webkit-text-size-adjust:100%; -ms-text-size-adjust:100%; }}
  table {{ border-collapse:collapse; mso-table-lspace:0; mso-table-rspace:0; }}
  img {{ border:0; display:block; outline:none; text-decoration:none; height:auto; -ms-interpolation-mode:bicubic; }}
  a {{ color:#A9573A; }}
  @media only screen and (max-width:620px) {{
    .wrap {{ width:100% !important; }}
    .px {{ padding-left:26px !important; padding-right:26px !important; }}
    .h1 {{ font-size:38px !important; line-height:42px !important; }}
    .h2 {{ font-size:32px !important; line-height:36px !important; }}
    .col {{ max-width:100% !important; }}
    .colpad {{ padding:22px 0 0 0 !important; text-align:center !important; }}
    .colpad td {{ text-align:center !important; }}
    .btn-c {{ margin:20px auto 0 auto !important; }}
    .stat {{ font-size:26px !important; }}
  }}
</style>
</head>
<body style="margin:0;padding:0;background:#EAE4D4;">

<!-- Preview text shown beside the subject line in the inbox -->
<div style="display:none;max-height:0;overflow:hidden;mso-hide:all;font-size:1px;line-height:1px;color:#EAE4D4;">{PREVIEW}{'&#847;&zwnj;&nbsp;' * 14}</div>

<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="background:#EAE4D4;">
<tr><td align="center" style="padding:0;">

<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" border="0" style="width:600px;max-width:600px;background:#F3EEE3;">

  <!-- ============ HEADER ============ -->
  <tr>
    <td align="center" bgcolor="#1D2A24" style="background:#1D2A24;padding:34px 30px 30px 30px;">
      <a href="{SITE}{UTM}" style="text-decoration:none;color:#F3EEE3;font-family:{SERIF};font-size:30px;line-height:34px;letter-spacing:12px;font-weight:400;">LATINE</a>
      <div style="font-family:{CAPS};font-size:10px;line-height:16px;letter-spacing:3px;text-transform:uppercase;color:#D9C49A;padding-top:10px;">Lancashire Court &nbsp;&middot;&nbsp; Mayfair</div>
    </td>
  </tr>

  <!-- ============ HERO IMAGE ============ -->
  <tr>
    <td style="padding:0;font-size:0;line-height:0;">
      <a href="{BOOK}"><img src="{SITE}email/2026-12/ribeye.jpg" width="600" alt="Chargrilled ribeye on the bone, carved at a candlelit table at Latine Mayfair" style="width:100%;max-width:600px;height:auto;display:block;"></a>
    </td>
  </tr>

  <!-- ============ GENERAL BOOKINGS ============ -->
  <tr>
    <td class="px" align="center" style="padding:50px 54px 14px 54px;">
      <div style="font-family:{CAPS};font-size:11px;line-height:18px;letter-spacing:3px;text-transform:uppercase;color:#A9573A;">December in Mayfair</div>
      <h1 class="h1" style="margin:16px 0 0 0;font-family:{SERIF};font-weight:400;font-size:46px;line-height:50px;color:#1F1B17;">The table<br><em style="font-style:italic;color:#A9573A;">is set</em></h1>
    </td>
  </tr>
  <tr>
    <td class="px" align="center" style="padding:14px 54px 0 54px;font-family:{BODY};font-size:16px;line-height:27px;color:#3A342D;">
      <p style="margin:0 0 16px 0;">Long lunches, candlelit dinners, and La Candela upstairs when the evening carries on. French technique and Latin fire, across three floors of Lancashire Court.</p>
      <p style="margin:0;">Crudo from the marble bar, ribeye from the grill with chimichurri B&eacute;arnaise, and a cellar worth lingering over.</p>
    </td>
  </tr>

  <!-- everyday offers -->
  <tr>
    <td class="px" align="center" style="padding:26px 54px 6px 54px;">
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="border-top:1px solid #D8CDB6;border-bottom:1px solid #D8CDB6;">
        <tr>
          <td width="50%" align="center" valign="top" style="padding:20px 8px;">
            <div style="font-family:{CAPS};font-size:10px;line-height:16px;letter-spacing:2px;text-transform:uppercase;color:#7A6F60;">Set lunch &middot; Mon to Fri</div>
            <div class="stat" style="font-family:{SERIF};font-size:30px;line-height:36px;color:#1F1B17;padding-top:6px;">&pound;29 <span style="font-size:18px;font-style:italic;color:#7A6F60;">or</span> &pound;38</div>
            <div style="font-family:{BODY};font-size:13px;line-height:20px;color:#5A5146;padding-top:2px;">Two or three courses, 12 to 3pm</div>
          </td>
          <td width="50%" align="center" valign="top" style="padding:20px 8px;border-left:1px solid #D8CDB6;">
            <div style="font-family:{CAPS};font-size:10px;line-height:16px;letter-spacing:2px;text-transform:uppercase;color:#7A6F60;">Champagne &amp; oysters</div>
            <div class="stat" style="font-family:{SERIF};font-size:30px;line-height:36px;color:#1F1B17;padding-top:6px;">&pound;60</div>
            <div style="font-family:{BODY};font-size:13px;line-height:20px;color:#5A5146;padding-top:2px;">A bottle and a dozen. Thu &amp; Fri 5 to 7pm, Sat 2 to 5pm</div>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  <tr>
    <td align="center" style="padding:30px 30px 56px 30px;">
      <table role="presentation" cellpadding="0" cellspacing="0" border="0">
        <tr>
          <td align="center" bgcolor="#A9573A" style="background:#A9573A;">
            <a href="{BOOK}" style="display:inline-block;padding:17px 38px;font-family:{CAPS};font-size:12px;line-height:14px;letter-spacing:3px;text-transform:uppercase;color:#F3EEE3;text-decoration:none;">Book a table</a>
          </td>
        </tr>
      </table>
    </td>
  </tr>

  <!-- ============ FESTIVE (dark) ============ -->
  <tr>
    <td class="px" align="center" bgcolor="#1D2A24" style="background:#1D2A24;padding:54px 54px 0 54px;">
      <div style="font-family:{CAPS};font-size:11px;line-height:18px;letter-spacing:3px;text-transform:uppercase;color:#D9C49A;">The festive season</div>
      <h2 class="h2" style="margin:16px 0 0 0;font-family:{SERIF};font-weight:400;font-size:40px;line-height:44px;color:#F3EEE3;">Three ways to<br><em style="font-style:italic;color:#D9C49A;">celebrate</em></h2>
    </td>
  </tr>
{block(SITE + 'email/2026-11/beef-fillet.jpg', 'Chargrilled beef fillet at Latine Mayfair', 'Festive dining', 'Menu Gran Latine', '&pound;120 per person',
       ['Foie gras tostada, roasted pineapple, Sauternes', 'Chargrilled beef fillet, caf&eacute; de Lima sauce', 'Tarte tatin au plantain, coffee caramel', 'For parties, El Cielo seats 20 at one long table'],
       'Plan a festive table', SITE + 'christmas/' + UTM)}
{block(SITE + 'email/2026-12/chandelier.jpg', 'A candle chandelier at Latine Mayfair', 'Friday 25 December', 'Open on Christmas Day', 'Christmas in Mayfair',
       ['Spend Christmas Day with us in Lancashire Court.', 'Book online, or call <a href="tel:+442038873126" style="color:#D9C49A;text-decoration:none;white-space:nowrap;">020 3887 3126</a>.'],
       'Book Christmas Day', BOOK_XMAS)}
{block(SITE + 'email/2026-11/tuna-tiradito.jpg', 'Tuna tiradito with coconut cream at Latine Mayfair', 'New Year', 'Two festive menus', '&pound;75 and &pound;120 per person',
       ['Tuna tiradito, coconut cream, jalape&ntilde;o oil', 'Steak tartare, crisp potato pav&eacute;', 'Grilled octopus, Puy lentils, olive sauce', 'Add six oysters to either menu for &pound;26'],
       'See the New Year menus', SITE + 'new-year/' + UTM, last=True)}

  <!-- ============ CLOSE ============ -->
  <tr>
    <td class="px" align="center" style="padding:54px 54px 0 54px;">
      <div style="font-family:{CAPS};font-size:11px;line-height:18px;letter-spacing:3px;text-transform:uppercase;color:#A9573A;">Reservations</div>
      <h2 class="h2" style="margin:14px 0 0 0;font-family:{SERIF};font-weight:400;font-size:36px;line-height:40px;color:#1F1B17;">Book your <em style="font-style:italic;color:#A9573A;">table</em></h2>
      <p style="margin:16px 0 0 0;font-family:{BODY};font-size:16px;line-height:27px;color:#3A342D;">Tables of up to eight can be booked online. For larger groups and private parties, call <a href="tel:+442038873126" style="color:#A9573A;text-decoration:none;white-space:nowrap;">020 3887 3126</a> or email <a href="mailto:contact@latinemayfair.com" style="color:#A9573A;text-decoration:none;">contact@latinemayfair.com</a>.</p>
    </td>
  </tr>
  <tr>
    <td align="center" style="padding:28px 30px 0 30px;">
      <table role="presentation" cellpadding="0" cellspacing="0" border="0">
        <tr>
          <td align="center" bgcolor="#1D2A24" style="background:#1D2A24;">
            <a href="{BOOK}" style="display:inline-block;padding:17px 38px;font-family:{CAPS};font-size:12px;line-height:14px;letter-spacing:3px;text-transform:uppercase;color:#F3EEE3;text-decoration:none;">Book a table</a>
          </td>
        </tr>
      </table>
    </td>
  </tr>
  <tr>
    <td class="px" align="center" style="padding:34px 54px 56px 54px;font-family:{SERIF};font-style:italic;font-size:21px;line-height:28px;color:#1F1B17;">
      See you in Lancashire Court,<br>The Latine team
    </td>
  </tr>

  <!-- ============ FOOTER ============ -->
  <tr>
    <td align="center" bgcolor="#1D2A24" style="background:#1D2A24;padding:40px 30px 40px 30px;">
      <div style="font-family:{SERIF};font-size:20px;line-height:24px;letter-spacing:8px;color:#F3EEE3;">LATINE</div>
      <div style="font-family:{BODY};font-size:13px;line-height:22px;color:#B9B4A8;padding-top:14px;">10&ndash;11 Lancashire Court, Mayfair, London W1S 1EY<br><a href="tel:+442038873126" style="color:#B9B4A8;text-decoration:none;">020 3887 3126</a> &nbsp;&middot;&nbsp; Monday to Saturday, 12pm to midnight</div>
      <div style="font-family:{CAPS};font-size:10px;line-height:18px;letter-spacing:2.5px;text-transform:uppercase;padding-top:18px;">
        <a href="{SITE}{UTM}" style="color:#D9C49A;text-decoration:none;">Website</a>
        <span style="color:#5C6B63;">&nbsp;&nbsp;|&nbsp;&nbsp;</span>
        <a href="https://www.instagram.com/latinemayfair" style="color:#D9C49A;text-decoration:none;">Instagram</a>
      </div>
      <!-- UNSUBSCRIBE: replace the link below with your email platform's unsubscribe tag (Mailchimp: *|UNSUB|*). Many platforms add their own footer automatically, in which case delete this line. -->
      <div style="font-family:{BODY};font-size:12px;line-height:20px;color:#8E968F;padding-top:20px;">You are receiving this because you joined the Latine list. <a href="#unsubscribe" style="color:#8E968F;text-decoration:underline;">Unsubscribe</a></div>
    </td>
  </tr>

</table>

</td></tr>
</table>
</body>
</html>
'''

out = os.path.join(HERE, '2026-12-december-bookings.html')
open(out, 'w', encoding='utf-8').write(HTML)
print('wrote', out, len(HTML), 'bytes')
