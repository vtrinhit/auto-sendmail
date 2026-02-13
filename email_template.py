"""
Email template module.
Renders the wedding invitation email as styled HTML.
"""

_SUBJECT = "✉️ Kính mời xác nhận tham dự & đăng ký xe đưa đón — Lễ cưới Trình & Hương (27/02)"

_HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Thư mời đám cưới</title>
</head>
<body style="margin:0;padding:0;background-color:#f0ebe3;font-family:'Segoe UI',Tahoma,Geneva,Verdana,sans-serif;">
<table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0">
<tr>
<td align="center" style="padding:30px 10px;">

<!-- Main card -->
<table role="presentation" width="600" cellspacing="0" cellpadding="0" border="0"
       style="background-color:#ffffff;border-radius:20px;overflow:hidden;box-shadow:0 8px 40px rgba(0,0,0,0.12);">

  <!-- Header banner -->
  <tr>
    <td style="background:linear-gradient(135deg,#1a2a3a 0%,#2c3e50 40%,#34495e 100%);padding:44px 40px 36px;text-align:center;">
      <p style="margin:0 0 8px;font-size:13px;color:#c9a84c;letter-spacing:6px;text-transform:uppercase;font-weight:600;">Wedding Invitation</p>
      <p style="margin:0 0 4px;font-size:22px;color:#c9a84c;">&#10022; &#10022; &#10022;</p>
      <h1 style="margin:0;font-size:36px;color:#ffffff;font-weight:300;letter-spacing:2px;">Tr&#236;nh &amp; H&#432;&#417;ng</h1>
      <p style="margin:14px 0 0;font-size:15px;color:#d4c5a0;letter-spacing:1px;">&#128197; Th&#7913; S&#225;u, 27/02/2026 &bull; 11 &#194;m l&#7883;ch</p>
    </td>
  </tr>

  <!-- Gold accent line -->
  <tr>
    <td style="background:linear-gradient(90deg,#c9a84c,#e8d48b,#c9a84c);height:3px;font-size:0;line-height:0;">&nbsp;</td>
  </tr>

  <!-- Body -->
  <tr>
    <td style="padding:36px 44px 32px;">

      <p style="margin:0 0 20px;font-size:17px;color:#2c3e50;line-height:1.7;">
        Xin ch&#224;o <strong style="color:#c9a84c;">{guest_name}</strong>,
      </p>

      <p style="margin:0 0 16px;font-size:15px;color:#4a4a4a;line-height:1.9;">
        Tr&#432;&#7899;c h&#7871;t, e/a xin ph&#233;p v&#224; c&#361;ng r&#7845;t ng&#7841;i khi &#273;&#225;m c&#432;&#7899;i l&#7841;i r&#417;i v&#224;o <strong>th&#7913; S&#225;u (27/02)</strong> &#8212;
        bi&#7871;t r&#7857;ng m&#7885;i ng&#432;&#7901;i s&#7869; ph&#7843;i s&#7855;p x&#7871;p xin ngh&#7881; ph&#233;p m&#7897;t ng&#224;y. E/a th&#7853;t s&#7921; xin l&#7895;i v&#236; s&#7921; b&#7845;t ti&#7879;n n&#224;y
        v&#224; r&#7845;t tr&#226;n tr&#7885;ng n&#7871;u m&#7885;i ng&#432;&#7901;i c&#243; th&#7875; thu x&#7871;p &#273;&#7871;n chung vui! &#128591;
      </p>

      <p style="margin:0 0 16px;font-size:15px;color:#4a4a4a;line-height:1.9;">
        V&#236; &#273;&#225;m c&#432;&#7899;i t&#7893; ch&#7913;c t&#7841;i <strong>qu&#234; e/a &#7903; Qu&#7843;ng Tr&#7883;</strong> (c&#225;ch &#272;&#224; N&#7861;ng kho&#7843;ng 3 ti&#7871;ng r&#432;&#7905;i),
        n&#234;n e/a c&#243; &#273;&#7863;t <strong>xe &#273;&#432;a &#273;&#243;n</strong> cho m&#7885;i ng&#432;&#7901;i c&#249;ng &#273;i.
        Tuy nhi&#234;n, <strong>e/a c&#7847;n ch&#7889;t s&#7889; l&#432;&#7907;ng ng&#432;&#7901;i &#273;i xe &#273;&#7875; &#273;&#7863;t xe cho ph&#249; h&#7907;p</strong>.
      </p>

      <!-- Decorative divider -->
      <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0">
      <tr><td style="padding:8px 0;text-align:center;font-size:14px;color:#c9a84c;letter-spacing:6px;">&#8212; &#10022; &#8212;</td></tr>
      </table>

      <!-- DEADLINE CALLOUT -->
      <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="margin:12px 0 20px;">
      <tr>
      <td style="background:linear-gradient(135deg,#1a2a3a,#2c3e50);border-radius:14px;padding:24px 28px;text-align:center;">
        <p style="margin:0 0 8px;font-size:14px;color:#d4c5a0;letter-spacing:2px;text-transform:uppercase;font-weight:600;">&#9200; Nh&#7901; m&#7885;i ng&#432;&#7901;i x&#225;c nh&#7853;n tr&#432;&#7899;c</p>
        <p style="margin:0;font-size:28px;color:#c9a84c;font-weight:800;letter-spacing:1px;">Th&#7913; Hai, 23/02/2026</p>
        <p style="margin:10px 0 0;font-size:14px;color:#a0b4c8;">&#273;&#7875; e/a k&#7883;p ch&#7889;t v&#224; &#273;&#7863;t xe &#128652;</p>
      </td>
      </tr>
      </table>

      <!-- Transport info box -->
      <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0" style="margin-bottom:20px;">
      <tr>
      <td style="background-color:#f8f6f1;border-left:4px solid #c9a84c;border-radius:0 12px 12px 0;padding:22px 26px;">
        <p style="margin:0 0 12px;font-size:15px;color:#2c3e50;font-weight:700;">&#128652; Th&#244;ng tin xe &#273;&#432;a &#273;&#243;n</p>
        <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0">
          <tr>
            <td style="padding:4px 0;font-size:14px;color:#4a4a4a;line-height:1.8;">
              &#128358; <strong>Kh&#7903;i h&#224;nh:</strong> 6:30 s&#225;ng &#8212; 27/02/2026
            </td>
          </tr>
          <tr>
            <td style="padding:4px 0;font-size:14px;color:#4a4a4a;line-height:1.8;">
              &#9200; <strong>Di chuy&#7875;n:</strong> ~3 ti&#7871;ng r&#432;&#7905;i
            </td>
          </tr>
          <tr>
            <td style="padding:4px 0;font-size:14px;color:#4a4a4a;line-height:1.8;">
              &#128205; <strong>&#272;i&#7875;m &#273;&#243;n d&#7921; ki&#7871;n:</strong>
            </td>
          </tr>
          <tr>
            <td style="padding:2px 0 0 24px;font-size:14px;color:#555;line-height:2;">
              &#8226; FPT Complex<br>
              &#8226; Tr&#234;n ph&#7889; g&#7847;n c&#7847;u S&#244;ng H&#224;n <em style="color:#888;">(ch&#432;a ch&#7889;t)</em><br>
              &#8226; Ho&#7863;c ch&#7895; kh&#225;c n&#7871;u m&#7885;i ng&#432;&#7901;i c&#7847;n &#273;&#7873; xu&#7845;t
            </td>
          </tr>
        </table>
      </td>
      </tr>
      </table>

      <p style="margin:0 0 8px;font-size:15px;color:#4a4a4a;line-height:1.9;">
        &#128073; <strong style="color:#2c3e50;">Nh&#7901; m&#7885;i ng&#432;&#7901;i v&#224;o link thi&#7879;p m&#7901;i b&#234;n d&#432;&#7899;i &#273;&#7875; x&#225;c nh&#7853;n c&#243; &#273;i xe chung hay kh&#244;ng nh&#233;!</strong>
        E/a c&#7847;n bi&#7871;t ch&#237;nh x&#225;c s&#7889; l&#432;&#7907;ng &#273;&#7875; &#273;&#7863;t xe cho ph&#249; h&#7907;p.
      </p>

      <!-- CTA Button -->
      <table role="presentation" width="100%" cellspacing="0" cellpadding="0" border="0">
      <tr>
      <td align="center" style="padding:18px 0 12px;">
        <a href="{invitation_link}" target="_blank"
           style="display:inline-block;padding:16px 48px;background:linear-gradient(135deg,#c9a84c,#b8942e);
                  color:#ffffff;text-decoration:none;font-size:16px;font-weight:700;border-radius:40px;
                  box-shadow:0 6px 20px rgba(201,168,76,0.4);letter-spacing:0.5px;">
          &#128652; X&#225;c Nh&#7853;n &#272;i Xe &amp; Xem Thi&#7879;p M&#7901;i
        </a>
      </td>
      </tr>
      </table>

      <p style="margin:6px 0 0;font-size:13px;color:#888;line-height:1.6;text-align:center;font-style:italic;">
        Ho&#7863;c m&#7885;i ng&#432;&#7901;i c&#243; th&#7875; reply l&#7841;i email n&#224;y &#273;&#7875; x&#225;c nh&#7853;n nh&#233;! &#128236;
      </p>

      <p style="margin:20px 0 0;font-size:15px;color:#4a4a4a;line-height:1.9;text-align:center;">
        S&#7921; hi&#7879;n di&#7879;n c&#7911;a m&#7885;i ng&#432;&#7901;i l&#224; ni&#7873;m vui l&#7899;n nh&#7845;t<br>&#273;&#7889;i v&#7899;i v&#7907; ch&#7891;ng e/a. C&#7843;m &#417;n m&#7885;i ng&#432;&#7901;i r&#7845;t nhi&#7873;u! &#128149;
      </p>

    </td>
  </tr>

  <!-- Footer -->
  <tr>
    <td style="background-color:#f8f6f1;padding:26px 40px;text-align:center;border-top:1px solid #e8e0d0;">
      <p style="margin:0 0 2px;font-size:13px;color:#888;letter-spacing:1px;">Tr&#226;n tr&#7885;ng,</p>
      <p style="margin:0;font-size:18px;color:#c9a84c;font-weight:700;letter-spacing:1px;">Tr&#236;nh &amp; H&#432;&#417;ng &#128141;</p>
    </td>
  </tr>

</table>
<!-- /Main card -->

</td>
</tr>
</table>
</body>
</html>
"""


def get_subject() -> str:
    """Return the email subject line."""
    return _SUBJECT


def render_email(guest_name: str, invitation_link: str) -> str:
    """
    Render the wedding invitation email HTML for a specific guest.

    Args:
        guest_name: Name of the guest (displayed in greeting).
        invitation_link: Personal invitation link for the guest.

    Returns:
        Fully rendered HTML string ready to send.
    """
    return _HTML_TEMPLATE.format(
        guest_name=guest_name,
        invitation_link=invitation_link,
    )
