"""Add Middle East (GCC) content to shipping.html and faq.html."""
import pathlib

ROOT = pathlib.Path(".")

SHIP_BLOCK = '''      <h2>Ports we quote to for GCC and nearby markets</h2>
      <p>Shipments leave from a South China port \u2014 Shenzhen, Nansha or Xiamen depending on the carrier. Transit times below are indicative and are confirmed with the carrier at booking.</p>
      <table class="spec">
        <tr><th>Jebel Ali, Dubai</th><td>UAE \u2014 approx. 18\u201322 days</td></tr>
        <tr><th>Dammam</th><td>Saudi Arabia \u2014 approx. 22\u201327 days</td></tr>
        <tr><th>Jeddah</th><td>Saudi Arabia \u2014 approx. 20\u201325 days</td></tr>
        <tr><th>Hamad</th><td>Qatar \u2014 approx. 21\u201326 days</td></tr>
        <tr><th>Shuwaikh</th><td>Kuwait \u2014 approx. 22\u201327 days</td></tr>
        <tr><th>Sohar</th><td>Oman \u2014 approx. 20\u201325 days</td></tr>
        <tr><th>Umm Qasr</th><td>Iraq \u2014 approx. 25\u201332 days</td></tr>
      </table>
      <p class="note">Transit times are indicative only and are confirmed with the carrier at booking.</p>

      <h2>Market documents for GCC buyers</h2>
      <ul>
        <li><strong>Saudi Arabia</strong> \u2014 SABER / SASO conformity: a product test report is needed before a certificate of conformity can be issued in the importer name. Send the model and HS code and we confirm in writing which test reports and technical files we can supply for that order.</li>
        <li><strong>UAE, Qatar, Kuwait, Oman</strong> \u2014 commercial invoice, packing list, bill of lading and certificate of origin are standard; any additional legalisation is arranged on request and priced in the quotation.</li>
        <li><strong>All GCC markets</strong> \u2014 tell us the formaldehyde class your customs or your customer asks for (E1 / E0) at quotation stage, not after production.</li>
      </ul>

      <h2>Export documents</h2>'''

FAQ_BLOCK = '''      <div class="qa">
        <h3>Do you support SASO / SABER for Saudi Arabia?</h3>
        <p>SABER registration needs a product test report before a certificate of conformity can be issued in the importer name. Tell us the model and destination; we confirm in writing which test reports and technical files we can supply for that order, and which steps stay with you as the importer.</p>
      </div>

      <div class="qa">
        <h3>Can you supply E1 or E0 board?</h3>
        <p>Panel grade is part of the specification rather than a fixed claim on this website. Tell us the formaldehyde class your market requires (E1 / E0, or CARB P2 for North America) and we confirm what the panel supplier can provide for that order, together with the test report that comes with it.</p>
      </div>

      <div class="qa">
        <h3>How do you pack for sea freight and hot, humid destinations?</h3>
        <p>Sea-freight packing is agreed per order: carton grade, corner protection, PE wrap and desiccant are set according to destination climate and transit time, and written into the packing specification before production starts.</p>
      </div>

      <div class="qa">
        <h3>Which ports do you ship to for Middle East buyers?</h3>
        <p>Jebel Ali, Dammam, Jeddah, Hamad, Shuwaikh, Sohar and Umm Qasr are the usual destinations for this range. Indicative transit times are listed on the <a href="shipping.html">shipping page</a>.</p>
      </div>

      <div class="note" style="margin-top:34px">'''


ship = ROOT / "shipping.html"
s = ship.read_text(encoding="utf-8")
if "Market documents for GCC buyers" not in s:
    old = "      <h2>Export documents</h2>"
    if old in s:
        ship.write_text(s.replace(old, SHIP_BLOCK, 1), encoding="utf-8")
        print("shipping: gcc block added")
    else:
        print("shipping: anchor missing")
else:
    print("shipping: already")

faq = ROOT / "faq.html"
f = faq.read_text(encoding="utf-8")
if "SASO / SABER" not in f:
    anchor = '<div class="note" style="margin-top:34px">'
    if anchor in f:
        faq.write_text(f.replace(anchor, FAQ_BLOCK.lstrip(), 1), encoding="utf-8")
        print("faq: gcc qa added")
    else:
        print("faq: anchor missing")
else:
    print("faq: already")
