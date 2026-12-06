import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

CLIENT_ROOT = r"C:\Projects\04_Clients & Business\Reach Agency\clients\kapilcollection"
WORKSPACE_ROOT = r"C:\Projects\04_Clients & Business\Reach Agency\clients\instagram-agent-skill\clients\kapil-collection"

C_CRIMSON = colors.HexColor("#8B0000")
C_GOLD = colors.HexColor("#C5A059")
C_GOLD_DEEP = colors.HexColor("#B45309")
C_CREAM = colors.HexColor("#FDF8F0")
C_DARK = colors.HexColor("#1E293B")
C_MUTED = colors.HexColor("#64748B")
C_BORDER = colors.HexColor("#E2E8F0")

REELS_NK = [
    # ----------------------------------------------------
    # 1. WORKWEEK CAPSULE
    # ----------------------------------------------------
    {
        "slug": "reel_readymade_workweek_capsule",
        "pdf_name": "Kapil_Collection_Reel_reel_readymade_workweek_capsule.pdf",
        "banner_sub": "KAPIL COLLECTION • ESTABLISHED 1985 (VIJAYAPURA)",
        "banner_right": "REACH AGENCY • NK KANNADA SHOOT SCRIPT",
        "title": "Shoot Guide: 5-Day Office Rotation (2 Trousers + 4 Shirts)",
        "pillar": "Readymade Formals & 4-Way Stretch Trousers",
        "duration": "28.0 Seconds (7 Beats)",
        "hook_score": "80.4 STRONG",
        "hook_formula": "#10 Inverted / #5 Time Collapse",
        "cta_keyword": "WORKWEAR",
        "props": [
            ("2 Core Trousers:", "1 Charcoal Grey formal trouser + 1 Deep Navy 4-way stretch trouser on wooden hangers."),
            ("4 Core Shirts:", "1 Crisp Ice Blue, 1 Structured White, 1 Subtle Sage Green, 1 Micro-Check formal shirt."),
            ("Shopkeeper Staging:", "Keep the 2 pants on the counter/rack and swap the 4 shirts rapidly just like showing combinations to a customer."),
            ("Stretch Demo:", "Pull the thigh/waistband of the 4-way stretch pant to show comfort for Bijapur bike commutes & 8-hour desk jobs.")
        ],
        "teleprompter": [
            ("1", "Roz office-ge yavdu haakond hogbeku anta tale kediskobedri — ee 2 pant, 4 shirt idre poora week set aagteti!", "Hold up 2 neutral formal pants • Direct, friendly shopkeeper tone"),
            ("2", "Namma kade thumba mandi 10-15 shirt tagontara, aadre matching pant irudilla.", "Shake head slightly • Point to mismatched/cluttered rack"),
            ("3", "Adakke modalu ee eradu base pant nodri — Charcoal Grey matte Dark Navy 4-way stretch!", "Show both pants side-by-side • Stretch waistband/thigh fabric"),
            ("4", "Bijapur nalli bike mele office-ge hogo mundhe aagli, 8 gante koothu kelsa madovrige aagli — full comfort irteti, wrinkle aagudilla.", "Punch-in 1.15x • Demonstrate stretch recovery"),
            ("5", "Ivaga idara jothe ee 4 shirt nodri: Monday Ice Blue, Tuesday Classic White, Wednesday Sage Green, Thursday Micro-Check!", "Quick snap cuts holding each shirt against the 2 pants"),
            ("6", "2 pant jothe 8 bere-bere formal combination aagteti — Friday-nu fresh look!", "Overhead/wide counter view showing all 6 pieces laid out neatly"),
            ("7", "Rate-u cholo aiteti, fitting-u perfect aiteti. Sharoff Bazaar, Kapil Collection-ge banni, try maadi nodri!", "Wide shot of showroom • Welcoming gesture • Address card")
        ],
        "beat_sheet": [
            ("0:00 - 0:03.5<br/><i>(3.5s)</i>", "Roz office-ge yavdu haakond hogbeku anta tale kediskobedri — ee 2 pant, 4 shirt idre poora week set aagteti!", "Wide (1.000x)<br/>Holding 2 formal trousers on hangers", "<b>5-DAY OFFICE ROTATION</b><br/>01_hook_workwear.png"),
            ("0:03.5 - 0:07.5<br/><i>(4.0s)</i>", "Namma kade thumba mandi 10-15 shirt tagontara, aadre matching pant irudilla.", "Medium Shot<br/>Showing Charcoal Grey & Deep Navy pants", "<b>2 CORE TROUSERS</b><br/><i>(Charcoal & Navy)</i>"),
            ("0:07.5 - 0:12.5<br/><i>(5.0s)</i>", "Bijapur nalli bike mele hogo mundhe aagli, 8 gante desk kelsa aagli — 4-way stretch full comfort!", "<b>Punch-In (1.150x)</b><br/>Pulling waistband & fabric stretch flex", "<b>4-WAY STRETCH COMFORT</b><br/>02_stretch_comfort.png"),
            ("0:12.5 - 0:18.5<br/><i>(6.0s)</i>", "Monday Ice Blue, Tuesday White, Wednesday Sage Green, Thursday Micro-Check!", "Rapid Whip-Pans<br/>Snap cuts pairing each shirt to pants", "<b>4 CURATED SHIRTS</b><br/>03_shirt_rotation.png"),
            ("0:18.5 - 0:22.5<br/><i>(4.0s)</i>", "2 pant jothe 8 bere-bere combination aagteti — Friday-nu fresh look!", "Overhead Counter View<br/>Clean flatlay of all 6 pieces", "<b>8 COMBINATIONS READY</b><br/><i>(Effortless Style)</i>"),
            ("0:22.5 - 0:25.5<br/><i>(3.0s)</i>", "Rate-u cholo aiteti, cotton-blend quality-nu bhal chennagaiteti.", "Macro Cutaway<br/>Collar fusing & clean trouser stitch", "<b>MALL QUALITY · LOCAL PRICE</b><br/><i>(Trusted Value)</i>"),
            ("0:25.5 - 0:28.0<br/><i>(2.5s)</i>", "Sharoff Bazaar, Kapil Collection-ge banni, try maadi nodri!", "Wide Shot (1.000x)<br/>Formalwear racks & address pin", "<b>VISIT SHAROFF BAZAAR</b><br/>04_cta_visit.png")
        ],
        "caption_raw": """Stop wearing random clothes to work every morning.
Build this complete 5-day formal office rotation with just 2 core trousers and 4 shirts. 👔💼

For working professionals in Vijayapura, morning outfit confusion is real. You don't need 15 random shirts; you need a cohesive capsule:
• 2 Core Trousers: Charcoal Grey & Deep Navy in 4-Way Stretch formal fabric (wrinkle-free for 8-hour desk jobs & two-wheeler commuting).
• 4 Foundation Shirts: Ice Blue, Crisp White, Sage Green, and Micro-Check.
• The Result: 8 distinct professional looks without repeating the same combination in a single week.

Ready-made in standard slim and regular fits at Kapil Collection.

Comment "WORKWEAR" or visit our ready-made formalwear counter in Sharoff Bazaar!

📍 Kapil Collection, B.S. Road, Sharoff Bazaar, Vijayapura – 586101
📞 9880333885 (A Legacy of Trust Since 1985)

#vijayapura #bijapur #kapilcollection #mensworkwear #officedressing #formalshirts #4waystretchpants #mensformalwear #kannadareels #sharoffbazaar #vijayapuracity""",
        "caption_html": """<b>Stop wearing random clothes to work every morning.</b><br/>
Build a 5-day formal office rotation with just 2 core trousers and 4 shirts. 👔💼<br/><br/>
• <b>2 Core Trousers:</b> Charcoal Grey & Deep Navy in 4-Way Stretch (wrinkle-free desk & bike commute comfort).<br/>
• <b>4 Foundation Shirts:</b> Ice Blue, Crisp White, Sage Green, and Micro-Check.<br/>
• <b>The Result:</b> 8 distinct combinations without repeating.<br/><br/>
<b>Comment WORKWEAR or visit our showroom in Sharoff Bazaar to assemble your capsule!</b><br/><br/>
📍 <b>Kapil Collection:</b> B.S. Road, Sharoff Bazaar, Vijayapura – 586101 | 📞 9880333885<br/>
<font color='#666666'>#vijayapura #bijapur #kapilcollection #mensworkwear #officedressing #formalshirts #kannadareels</font>"""
    },

    # ----------------------------------------------------
    # 2. COLLAR BUBBLE TEST
    # ----------------------------------------------------
    {
        "slug": "reel_shirting_collar_bubble_test",
        "pdf_name": "Kapil_Collection_Reel_reel_shirting_collar_bubble_test.pdf",
        "banner_sub": "KAPIL COLLECTION • ESTABLISHED 1985 (VIJAYAPURA)",
        "banner_right": "REACH AGENCY • NK KANNADA SHOOT SCRIPT",
        "title": "Shoot Guide: The Bubble Collar Test (Why Cheap Shirts Fail)",
        "pillar": "Shirting Quality & Readymade Formals (First Floor)",
        "duration": "27.0 Seconds (7 Beats)",
        "hook_score": "81.8 STRONG",
        "hook_formula": "#2 Negative Command / #8 The Diagnostic",
        "cta_keyword": "SHIRTS",
        "props": [
            ("Bad Shirt Prop:", "1 washed cheap shirt with a bubbled/curled collar (from low-grade glue fusing)."),
            ("Kapil Shirt Prop:", "1 crisp Kapil Collection ready-made formal shirt with micro-dot fused structured collar."),
            ("Tactile Action:", "Pinch and rub the bad collar so the camera sees the loose air bubble, then bend and snap back the Kapil shirt collar."),
            ("Bijapur Context:", "Mention Bijapur heat & regular washing — cheap poly/glue shirts fail in 2 washes, whereas pure cotton lasts.")
        ],
        "teleprompter": [
            ("1", "1500 rupayi kottu shirt tagond mele, eradu wash-ge collar ee thara bubble aadre hege aagteti?", "Hold cheap shirt with bubbled collar right up to camera • Honest, concerned shopkeeper look"),
            ("2", "Malls nalli offer nodi shirt tagontiri, aadre eradu wash aago ashtaralli collar elli mugud hogteti!", "Pinch & rub the bubbled collar • Punch-in 1.15x"),
            ("3", "Yake gottaitena? Olage cheap gum fusing haaki stitch maadirtara. Namma Bijapur bisilalli, wash madid mele adhu bittu hogteti.", "Show separating cloth layer on cheap collar"),
            ("4", "Ivaga Kapil Collection ready-made shirt nodri — micro-fused collar! Esthe fold maadidru, matte crisp aagi ninthkoteti.", "Snap cut to Kapil formal shirt • Bend collar and watch it snap back"),
            ("5", "Pure cotton matte pre-shrunk cloth idu — collar shrink aagudilla, colour-u hogudilla.", "Macro shot of dense cotton weave and neat collar stitching"),
            ("6", "Naavu 1985 inda customer-ge cholo quality kodabeku anta ide check maadi stock madtivi.", "Fan out 3 crisp formal shirts on First Floor rack"),
            ("7", "Sumne label nodi duddu waste maadbedri — Sharoff Bazaar, Kapil Collection-ge bandu quality check maadri!", "Wide showroom shot • Address card on screen")
        ],
        "beat_sheet": [
            ("0:00 - 0:03.0<br/><i>(3.0s)</i>", "1500 rupayi kottu shirt tagond mele, eradu wash-ge collar ee thara bubble aadre hege aagteti?", "Wide (1.000x)<br/>Showing flawed bubbled collar to lens", "<b>STOP BUBBLE COLLARS</b><br/>01_hook_bubble_collar.png"),
            ("0:03.0 - 0:07.5<br/><i>(4.5s)</i>", "Malls nalli offer nodi tagontiri, aadre eradu wash-ge collar mugud hogteti!", "<b>Punch-In (1.150x)</b><br/>Close-up of separating collar fabric", "<b>THE FAST-FASHION TRAP</b><br/><i>(Cheap Adhesive Fusing)</i>"),
            ("0:07.5 - 0:11.5<br/><i>(4.0s)</i>", "Yake gottaitena? Cheap gum fusing haaktara. Bijapur bisilalli wash madidre bittu hogteti.", "Macro Cutaway<br/>Finger rubbing flimsy collar layer", "<b>CHEAP FUSING GLUE</b><br/>02_fusing_comparison.png"),
            ("0:11.5 - 0:16.0<br/><i>(4.5s)</i>", "Ivaga Kapil Collection shirt nodri — micro-fused collar! Matte crisp aagi ninthkoteti.", "Snap Cut<br/>Kapil crisp collar flexing & snapping back", "<b>HIGH-DENSITY MICRO FUSED</b><br/>03_kapil_quality.png"),
            ("0:16.0 - 0:20.5<br/><i>(4.5s)</i>", "Pure cotton matte pre-shrunk cloth — collar shrink aagudilla, colour hogudilla.", "Macro B-Roll<br/>Dense cotton weave & edge stitching", "<b>PRE-SHRUNK PURE COTTON</b><br/><i>(Zero Crease Drop)</i>"),
            ("0:20.5 - 0:24.0<br/><i>(3.5s)</i>", "1985 inda customer-ge cholo quality kodabeku anta ide check maadi stock madtivi.", "Medium Pan<br/>First Floor formal shirt racks", "<b>READY-MADE FORMALS</b><br/><i>(Sharp Modern Fits)</i>"),
            ("0:24.0 - 0:27.0<br/><i>(3.0s)</i>", "Sharoff Bazaar, Kapil Collection-ge bandu quality check maadri!", "Wide Shot (1.000x)<br/>Store counter with address graphics", "<b>VISIT SHAROFF BAZAAR</b><br/>04_cta_visit.png")
        ],
        "caption_raw": """Stop buying ₹1,500 shirts where the collar bubbles after two washes.
Here is the textile truth about why fast-fashion mall shirts lose their shape so quickly.

When you buy cheap ready-made shirts, manufacturers cut costs on collar interlining:
1. Low-grade fusible adhesive melts and separates after 2 home washes or hot iron pressing.
2. The collar curls up, bubbles appear, and your entire formal look appears sloppy.
3. Cheap poly blends shrink unevenly around the collar band.

At Kapil Collection, our ready-made formalwear and unstitched shirting fabrics feature:
• High-density micro-dot interlining that stays crisp after 50+ washes.
• Pre-shrunk long-staple cotton and breathable linen blends suited for Vijayapura's climate.
• Structured cuffs and sharp European collar spreads designed for Indian necklines.

Don't overpay for mall brand labels that deteriorate in 90 days. Visit Kapil Collection and inspect the fabric quality yourself.

Comment "SHIRTS" or visit our showroom in Sharoff Bazaar!

📍 Kapil Collection, B.S. Road, Sharoff Bazaar, Vijayapura – 586101
📞 9880333885 (A Legacy of Trust Since 1985)

#vijayapura #bijapur #kapilcollection #mensformalshirts #collarfitting #cottonshirts #menswearindia #kannadareels #sharoffbazaar #formaldressing""",
        "caption_html": """<b>Stop buying ₹1,500 shirts where the collar bubbles after two washes.</b><br/>
Low-grade fusible adhesive separates after 2 washes, making your collar curl up and look sloppy.<br/><br/>
At Kapil Collection, explore ready-made formals built to last:<br/>
• <b>Micro-Dot Interlining:</b> Collars that stay razor-sharp wash after wash.<br/>
• <b>Pre-Shrunk Cottons:</b> Breathable for Vijayapura's climate with zero shrinkage.<br/>
• <b>Tailored Modern Fits:</b> Slim and regular cuts for daily office comfort.<br/><br/>
<b>Comment SHIRTS or visit our showroom in Sharoff Bazaar to test the quality!</b><br/><br/>
📍 <b>Kapil Collection:</b> B.S. Road, Sharoff Bazaar, Vijayapura – 586101 | 📞 9880333885<br/>
<font color='#666666'>#vijayapura #bijapur #kapilcollection #mensformalshirts #cottonshirts #kannadareels</font>"""
    },

    # ----------------------------------------------------
    # 3. WEDDING IN-LAW GIFTING COMBOS
    # ----------------------------------------------------
    {
        "slug": "reel_wedding_inlaw_gifting_combos",
        "pdf_name": "Kapil_Collection_reel_wedding_inlaw_gifting_combos.pdf",
        "banner_sub": "KAPIL COLLECTION • WEDDING SEASON PRODUCTION BRIEF",
        "banner_right": "REACH AGENCY • NK KANNADA SHOOT SCRIPT",
        "title": "Shoot Guide: Wedding In-Law & Relative Gifting Combo Packs",
        "pillar": "Festive & Wedding Bulk Gifting (Ground Floor)",
        "duration": "26.5 Seconds (6 Beats)",
        "hook_score": "84.4 STRONG",
        "hook_formula": "#2 Negative Command / #1 Cost Confession",
        "cta_keyword": "GIFTING",
        "props": [
            ("Embossed Gift Boxes:", "Stack of 5 to 10 Kapil Collection gold & red embossed pant-shirt combo packs on the counter."),
            ("Unboxing Movement:", "Open 1 Raymond and 1 Siyaram combo box smoothly to show crisp branded shirting & suiting fabric pieces."),
            ("Bijapur Wedding Context:", "Speak directly to families buying Aasan / lagna return gifts for maava-atthe, uncles, and relatives."),
            ("Mill Stamp Proof:", "Show the original Raymond/Siyaram selvedge/seal so families know relatives will respect the gift.")
        ],
        "teleprompter": [
            ("1", "Lagna-dalli bandhu-balagakke batte kodovru, ee Raymond matte Siyaram combo box nodade tagobedri!", "Tap on stacked gift boxes • Warm, trustworthy shopkeeper tone"),
            ("2", "Namma North Karnataka lagnadalli maava-atthe, kaka-mama andre batte maryade prashne irteti. Sumne local unbranded box kottre avaru haakolludilla.", "Punch-in 1.15x • Direct eye contact with family buyers"),
            ("3", "Adakke nodri ee Kapil Collection branded pant-shirt combo pack — Raymond matte Siyaram nalli ready aiteti.", "Open box smoothly • Reveal neatly folded matching shirting & suiting"),
            ("4", "Idara olage full 1.20 meter pant piece, 2.25 meter shirt piece — original mill stamp jothe irteti.", "Macro shot of selvedge edge & genuine brand seal"),
            ("5", "Yarige kodtiri avaru cholo holisikond years together haakontara — nimma maryade-nu uliteti.", "Hold open box towards camera • Genuine warm smile"),
            ("6", "Ondu box beka, 20-50 bulk lagna packs beka — Sharoff Bazaar, Kapil Collection-ge banni, ready stock aiteti!", "Wide shot of bulk box stacks • Address overlay on screen")
        ],
        "beat_sheet": [
            ("0:00 - 0:03.5<br/><i>(3.5s)</i>", "Lagna-dalli bandhu-balagakke batte kodovru, ee Raymond matte Siyaram combo box nodade tagobedri!", "Wide (1.000x)<br/>Standing beside stack of gift boxes", "<b>WEDDING RETURN GIFTS</b><br/>01_hook_gifting_boxes.png"),
            ("0:03.5 - 0:08.0<br/><i>(4.5s)</i>", "Namma North Karnataka lagnadalli maava-atthe-ge batte maryade prashne — local box kottre haakolludilla.", "<b>Punch-In (1.150x)</b><br/>Holding luxury embossed box to lens", "<b>AVOID UNBRANDED BOXES</b><br/><i>(Prestige & Family Respect)</i>"),
            ("0:08.0 - 0:13.5<br/><i>(5.5s)</i>", "Adakke nodri ee combo pack — Raymond matte Siyaram nalli ready aiteti.", "Top-Down Cutaway<br/>Smooth unboxing reveal of pant-shirt set", "<b>RAYMOND & SIYARAM COMBOS</b><br/>02_unboxing_combos.png"),
            ("0:13.5 - 0:18.5<br/><i>(5.0s)</i>", "Full 1.20m pant piece, 2.25m shirt piece — original mill stamp jothe irteti.", "Macro B-Roll<br/>Close-up on mill selvedge stamp & seal", "<b>GENUINE MILL SEAL</b><br/>03_mill_seal.png"),
            ("0:18.5 - 0:22.0<br/><i>(3.5s)</i>", "Avaru cholo holisikond years together haakontara — nimma maryade-nu uliteti.", "<b>Punch-In (1.150x)</b><br/>Highlighting long-lasting family utility", "<b>PRESTIGE THAT LASTS</b><br/><i>(Useful Gift)</i>"),
            ("0:22.0 - 0:26.5<br/><i>(4.5s)</i>", "Ondu box beka, 20-50 bulk packs beka — Sharoff Bazaar, Kapil Collection-ge banni!", "Wide Shot (1.000x)<br/>Bulk stacks & store address pin", "<b>VISIT SHAROFF BAZAAR</b><br/>04_cta_visit.png")
        ],
        "caption_raw": """Never buy wedding gifts for relatives before checking these Raymond & Siyaram combo boxes. 🎁🤵

During wedding season in Karnataka, gifting pant-shirt combo packs to uncles, in-laws, and close family members (Aasan & return gifts) is a matter of family prestige.

Don't buy flimsy, unbranded bazaar boxes that fade after one wash.
At Kapil Collection, our Wedding Combo Boxes feature:
• Genuine Mill Fabrics: Siyaram, Raymond, and CRM shirting and suiting combinations.
• Full Standard Cuts: 1.20m tailored suiting trouser piece + 2.25m high-density shirting fabric.
• Premium Presentation: Gold & red embossed gift packaging ready to present.
• Transparent Pricing: Competitive single-box rates and discounted bulk rates for 10 to 50+ boxes.

A gift your relatives will actually tailor, wear, and remember with pride.

Comment "GIFTING" for bulk pricing or visit our ground floor showroom in Sharoff Bazaar!

📍 Kapil Collection, B.S. Road, Sharoff Bazaar, Vijayapura – 586101
📞 9880333885 (A Legacy of Trust Since 1985)

#vijayapura #bijapur #kapilcollection #weddinggifting #pantshirtcombo #weddingreturngifts #raymondcombo #siyaram #kannadareels #sharoffbazaar #bijapurcity""",
        "caption_html": """<b>Never buy wedding gifts for relatives before checking these Raymond & Siyaram combo boxes. 🎁🤵</b><br/>
During wedding season, gifting in-laws and relatives is a matter of family prestige.<br/><br/>
• <b>Genuine Mill Packs:</b> Raymond, Siyaram, and CRM suiting-shirting combos.<br/>
• <b>Full Standard Cuts:</b> 1.20m trouser piece + 2.25m shirting fabric.<br/>
• <b>Bulk Ready:</b> In-stock for 10 to 50+ wedding boxes.<br/><br/>
<b>Comment GIFTING for bulk rates or visit our showroom in Sharoff Bazaar!</b><br/><br/>
📍 <b>Kapil Collection:</b> B.S. Road, Sharoff Bazaar, Vijayapura – 586101 | 📞 9880333885<br/>
<font color='#666666'>#vijayapura #bijapur #kapilcollection #weddinggifting #pantshirtcombo #kannadareels</font>"""
    },

    # ----------------------------------------------------
    # 4. WEDDING 3-FUNCTION SHIRTING
    # ----------------------------------------------------
    {
        "slug": "reel_wedding_3functions_shirting",
        "pdf_name": "Kapil_Collection_reel_wedding_3functions_shirting.pdf",
        "banner_sub": "KAPIL COLLECTION • WEDDING SEASON PRODUCTION BRIEF",
        "banner_right": "REACH AGENCY • NK KANNADA SHOOT SCRIPT",
        "title": "Shoot Guide: 3 Wedding Function Shirting Fabrics (Haldi to Reception)",
        "pillar": "Wedding Shirting & Linen Club Fabrics (Ground & First Floor)",
        "duration": "28.0 Seconds (7 Beats)",
        "hook_score": "78.8 STRONG",
        "hook_formula": "#2 Negative Command / #11 The Contrast",
        "cta_keyword": "WEDDING",
        "props": [
            ("3 Fabric Rolls:", "1 Mustard/Marigold Linen Club roll (Haldi), 1 Self-Stripe White Cotton roll (Muhurtham), 1 Royal Sapphire/Champagne weave roll (Reception)."),
            ("Tactile Action:", "Fan the 3 rolls out on the counter under warm shop light. Tilt slightly to show rich matte texture vs cheap shiny polyester."),
            ("Bijapur Context:", "Mention Bijapur wedding hall heat + stage flashlights where synthetic shiny shirts get sweaty and look odd in photos."),
            ("Visualizer:", "Keep a model styling card nearby if available so customers picture the stitched shirt.")
        ],
        "teleprompter": [
            ("1", "Lagna function-ge shiny polyester shirt holisobedri — ee 3 original texture nodri, look-eh change aagteti!", "Hold mustard linen & royal sapphire rolls • Confident local advisor tone"),
            ("2", "Namma Bijapur hall bisilalli matte stage lights mundhe polyester batte haakondre bhal sweat aagteti, photo-nu cholo barudilla.", "Punch-in 1.15x • Contrast cheap shiny cloth vs matte natural weave"),
            ("3", "Modalu Haldi-ge ee Mustard Linen Club fabric nodri — gaali cholo aadutte, natural rich look barutte!", "Fan out mustard linen roll • Macro shot on slub texture"),
            ("4", "Eradnedu Muhurtham-ge ee self-stripe pure cotton — traditional function-ge bhal dignified aagi kaanteti.", "Unroll optical white self-stripe cotton • Show woven stripe"),
            ("5", "Moornedu Reception athava Sangeet-ge ee Royal Sapphire designer weave — simple aadru royal class!", "Reveal textured sapphire/champagne roll • Drape over forearm"),
            ("6", "Raymond, Arvind, Linen Club 100% original mill rolls ella Kapil Collection nalli ready aiteti.", "Wide shot of fabric counter & 1985 board"),
            ("7", "Sharoff Bazaar, B.S. Road-ge banni — nimma lagna function fabric illi select maadri!", "Welcoming gesture • Store address & phone overlay")
        ],
        "beat_sheet": [
            ("0:00 - 0:03.5<br/><i>(3.5s)</i>", "Lagna function-ge shiny polyester shirt holisobedri — ee 3 original texture nodri!", "Wide (1.000x)<br/>Holding contrasting wedding fabric rolls", "<b>WEDDING SHIRTING GUIDE</b><br/>01_hook_wedding_fabrics.png"),
            ("0:03.5 - 0:07.5<br/><i>(4.0s)</i>", "Bijapur hall bisilalli matte stage lights mundhe polyester haakondre sweat aagteti, photo cholo barudilla.", "<b>Punch-In (1.150x)</b><br/>Shiny synthetic vs matte luxury weave", "<b>AVOID TACKY SYNTHETIC</b><br/><i>(Uncomfortable Sheen)</i>"),
            ("0:07.5 - 0:12.5<br/><i>(5.0s)</i>", "Modalu Haldi-ge ee Mustard Linen Club nodri — gaali aadutte, natural rich look!", "Macro Cutaway<br/>Mustard linen slub texture under light", "<b>HALDI: MUSTARD LINEN</b><br/>02_haldi_linen.png"),
            ("0:12.5 - 0:17.5<br/><i>(5.0s)</i>", "Muhurtham-ge self-stripe pure cotton — traditional function-ge bhal dignified!", "Macro Cutaway<br/>Self-stripe optical white cotton weave", "<b>MUHURTHAM: PURE COTTON</b><br/>03_muhurtham_cotton.png"),
            ("0:17.5 - 0:22.5<br/><i>(5.0s)</i>", "Reception-ge Royal Sapphire designer weave — simple aadru royal class!", "Medium Cutaway<br/>Draping sapphire roll over forearm", "<b>RECEPTION: SAPPHIRE WEAVE</b><br/><i>(Understated Class)</i>"),
            ("0:22.5 - 0:25.5<br/><i>(3.0s)</i>", "Raymond, Arvind, Linen Club 100% original mill rolls Kapil Collection nalli ready aiteti.", "Medium Pan<br/>Ground floor rolls & 1985 signage", "<b>100% ORIGINAL MILL FABRIC</b><br/><i>(Estd. 1985 Trust)</i>"),
            ("0:25.5 - 0:28.0<br/><i>(2.5s)</i>", "Sharoff Bazaar, B.S. Road-ge banni — nimma lagna fabric select maadri!", "Wide Shot (1.000x)<br/>Showroom view with address pin", "<b>VISIT SHAROFF BAZAAR</b><br/>04_cta_visit.png")
        ],
        "caption_raw": """Stop wearing cheap shiny fabrics to weddings.
Here are 3 rich, refined shirting textures every groom's brother and wedding guest should wear this season. 🤵✨

In Karnataka weddings, heavy flash photography and warm halls make synthetic shiny shirts look cheap and sweaty. 
Upgrade to natural textures from Kapil Collection:

1. HALDI & MEHENDI: Mustard / Marigold Textured Linen (Linen Club). Breathable, relaxed, and photographically rich.
2. MUHURTHAM & PUJA: Optical White Self-Stripe 100% Giza Cotton. Traditional, dignified, and crisp.
3. RECEPTION & SANGEET: Royal Sapphire or Champagne Designer-Weave Cotton. Understated luxury that pairs effortlessly with tailored dark suiting trousers.

A legacy of 100% genuine Raymond, Arvind, and Linen Club fabrics since 1985.

Comment "WEDDING" for meterage and styling details or visit our fabric counter in Sharoff Bazaar!

📍 Kapil Collection, B.S. Road, Sharoff Bazaar, Vijayapura – 586101
📞 9880333885 (A Legacy of Trust Since 1985)

#vijayapura #bijapur #kapilcollection #weddingshirting #linenclub #raymondfabrics #mensweddingwear #kannadareels #sharoffbazaar #karnatakaweddings""",
        "caption_html": """<b>Stop wearing cheap shiny fabrics to weddings.</b><br/>
Here are 3 refined shirting textures every wedding guest should wear. 🤵✨<br/><br/>
• <b>Haldi:</b> Mustard Textured Linen Club (Breathable & royal).<br/>
• <b>Muhurtham:</b> Self-Stripe Pure Giza Cotton (Dignified & crisp).<br/>
• <b>Reception:</b> Royal Sapphire Designer Weave (Understated luxury).<br/><br/>
<b>Comment WEDDING or visit our showroom in Sharoff Bazaar!</b><br/><br/>
📍 <b>Kapil Collection:</b> B.S. Road, Sharoff Bazaar, Vijayapura – 586101 | 📞 9880333885<br/>
<font color='#666666'>#vijayapura #bijapur #kapilcollection #weddingshirting #linenclub #kannadareels</font>"""
    }
]

def generate_pdf(reel_data, out_paths):
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('DocTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=18, leading=22, textColor=C_CRIMSON)
    subtitle_style = ParagraphStyle('DocSubtitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=10, leading=14, textColor=C_GOLD)
    meta_style = ParagraphStyle('MetaStyle', parent=styles['Normal'], fontName='Helvetica', fontSize=9, leading=13, textColor=C_MUTED)
    h2_style = ParagraphStyle('H2Style', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=12, leading=16, textColor=C_CRIMSON)
    teleprompter_style = ParagraphStyle('TeleprompterStyle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=11, leading=16, textColor=C_DARK)
    tele_pause_style = ParagraphStyle('TelePauseStyle', parent=styles['Normal'], fontName='Helvetica-Oblique', fontSize=8.5, leading=12, textColor=C_GOLD_DEEP)
    body_style = ParagraphStyle('BodyDark', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, leading=13, textColor=C_DARK)
    body_bold = ParagraphStyle('BodyBold', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=13, textColor=C_DARK)
    table_cell = ParagraphStyle('TableCell', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11, textColor=C_DARK)
    table_cell_bold = ParagraphStyle('TableCellBold', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8, leading=11, textColor=C_CRIMSON)
    table_header = ParagraphStyle('TableHeader', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, leading=12, textColor=colors.white)

    for out_path in out_paths:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        doc = SimpleDocTemplate(out_path, pagesize=A4, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
        story = []

        header_data = [
            [
                Paragraph(f"<b>{reel_data['banner_sub']}</b>", subtitle_style),
                Paragraph(f"<b>{reel_data['banner_right']}</b>", ParagraphStyle('RightGold', parent=subtitle_style, alignment=2))
            ],
            [
                Paragraph(reel_data["title"], title_style),
                Paragraph(f"<b>Pillar:</b> {reel_data['pillar']}<br/><b>Presenter:</b> Javeed (@thebijapur)", meta_style)
            ]
        ]
        t_header = Table(header_data, colWidths=[340, 180])
        t_header.setStyle(TableStyle([
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('BOTTOMPADDING', (0,0), (-1,-1), 2),
            ('TOPPADDING', (0,0), (-1,-1), 2),
            ('LEFTPADDING', (0,0), (-1,-1), 0),
            ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ]))
        story.append(t_header)
        story.append(Spacer(1, 8))
        story.append(HRFlowable(width="100%", thickness=1.5, color=C_CRIMSON, spaceBefore=2, spaceAfter=10))

        stats_data = [
            [
                Paragraph(f"<b>Target Duration</b><br/>{reel_data['duration']}", body_style),
                Paragraph(f"<b>Hook Score</b><br/><font color='#16A34A'><b>{reel_data['hook_score']}</b></font>", body_style),
                Paragraph(f"<b>Hook Formula</b><br/>{reel_data['hook_formula']}", body_style),
                Paragraph(f"<b>Conversion Ask</b><br/>Keyword: <b>{reel_data['cta_keyword']}</b>", body_style),
            ]
        ]
        t_stats = Table(stats_data, colWidths=[120, 120, 150, 130])
        t_stats.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), C_CREAM),
            ('BOX', (0,0), (-1,-1), 1, C_GOLD),
            ('INNERGRID', (0,0), (-1,-1), 0.5, C_GOLD),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ]))
        story.append(t_stats)
        story.append(Spacer(1, 10))

        story.append(Paragraph("Store Department Props & Presenter Staging", h2_style))
        story.append(Spacer(1, 4))
        coaching_rows = [[Paragraph(f"<b>{t}</b>", body_bold), Paragraph(d, body_style)] for t, d in reel_data["props"]]
        t_coaching = Table(coaching_rows, colWidths=[110, 410])
        t_coaching.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#FAFAFA")),
            ('BOX', (0,0), (-1,-1), 0.5, C_BORDER),
            ('INNERGRID', (0,0), (-1,-1), 0.5, C_BORDER),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('TOPPADDING', (0,0), (-1,-1), 4),
            ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
        ]))
        story.append(t_coaching)
        story.append(Spacer(1, 10))

        story.append(Paragraph("Teleprompter Script (Natural Vijayapura / North Karnataka Kannada)", h2_style))
        story.append(Spacer(1, 4))
        tele_lines = []
        for line_num, line_text, cue in reel_data["teleprompter"]:
            tele_lines.append(Paragraph(f"<b>{line_num}. {line_text}</b>", teleprompter_style))
            tele_lines.append(Paragraph(f"   <i>[{cue}]</i>", tele_pause_style))
            tele_lines.append(Spacer(1, 2))
        t_tele = Table([[tele_lines]], colWidths=[520])
        t_tele.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
            ('BOX', (0,0), (-1,-1), 1.5, C_CRIMSON),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING', (0,0), (-1,-1), 12),
            ('RIGHTPADDING', (0,0), (-1,-1), 12),
        ]))
        story.append(t_tele)
        story.append(PageBreak())

        story.append(Paragraph("Technical Production & Timeline Architecture (9:16 Vertical)", h2_style))
        story.append(Spacer(1, 4))
        beat_rows = [[
            Paragraph("Timecode", table_header),
            Paragraph("Spoken Dialogue (NK Kannada)", table_header),
            Paragraph("Visual & Camera Framing", table_header),
            Paragraph("On-Screen Text (Y: -280)", table_header)
        ]]
        for tc, spoken, visual, badge in reel_data["beat_sheet"]:
            beat_rows.append([Paragraph(tc, table_cell_bold), Paragraph(spoken, table_cell), Paragraph(visual, table_cell), Paragraph(badge, table_cell)])
        t_beats = Table(beat_rows, colWidths=[65, 175, 135, 145])
        t_beats.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,0), C_CRIMSON),
            ('GRID', (0,0), (-1,-1), 0.5, C_BORDER),
            ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
            ('TOPPADDING', (0,0), (-1,-1), 3),
            ('BOTTOMPADDING', (0,0), (-1,-1), 3),
            ('LEFTPADDING', (0,0), (-1,-1), 5),
            ('RIGHTPADDING', (0,0), (-1,-1), 5),
            ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor("#F9FAFB")]),
        ]))
        story.append(t_beats)
        story.append(Spacer(1, 10))

        story.append(Paragraph("Instagram Caption & Direct Footfall CTA", h2_style))
        story.append(Spacer(1, 4))
        t_caption = Table([[Paragraph(reel_data["caption_html"], body_style)]], colWidths=[520])
        t_caption.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), C_CREAM),
            ('BOX', (0,0), (-1,-1), 1, C_GOLD),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING', (0,0), (-1,-1), 10),
            ('RIGHTPADDING', (0,0), (-1,-1), 10),
        ]))
        story.append(t_caption)
        doc.build(story)
        print(f"Updated PDF: {out_path}")

def main():
    for item in REELS_NK:
        slug = item["slug"]
        folder_client = os.path.join(CLIENT_ROOT, "videoEditing", "reels", slug)
        folder_ws = os.path.join(WORKSPACE_ROOT, "reels", slug)
        os.makedirs(folder_client, exist_ok=True)
        os.makedirs(folder_ws, exist_ok=True)

        script_md = f"""# {item['title']}

**Store:** Kapil Collection, Vijayapura (Estd. 1985)  
**Location:** B.S. Road, Sharoff Bazaar, Vijayapura – 586101  
**Category Focus:** {item['pillar']}  
**Presenter:** Javeed (@thebijapur)  
**Target Duration:** {item['duration']} | **Hook Score:** {item['hook_score']}  
**CTA Keyword:** `{item['cta_keyword']}`  

---

## 1. Teleprompter / Spoken Script (Natural North Karnataka Kannada)

> **Delivery Tip:** Speak like a real Bijapur shopkeeper talking to a customer across the counter — warm, direct, natural Vijayapura Kannada.

```text
"""
        for line_num, line_text, cue in item["teleprompter"]:
            script_md += f"{line_num}. {line_text}\n   [{cue}]\n\n"
        script_md += """```

---

## 2. Timed Beat Sheet & Camera Cuts

| Timecode | Beat Type | Spoken Words (NK Kannada) | Visual & Camera Action | On-Screen Badge (Y: -280) |
| :--- | :--- | :--- | :--- | :--- |
"""
        for tc, spoken, visual, badge in item["beat_sheet"]:
            badge_clean = badge.replace("<br/>", " • ").replace("<b>", "").replace("</b>", "").replace("<i>", "").replace("</i>", "")
            script_md += f"| **{tc.replace('<br/><i>', ' ').replace('</i>', '')}** | Spoken | *\"{spoken}\"* | {visual.replace('<br/>', ' • ')} | `{badge_clean}` |\n"

        script_md += """
---

## 3. DaVinci Resolve Track Architecture (9:16 Vertical)

- **Track V3 (Badges):** Transparent 1080x1920 PNG badges in `headline_badges/`. Position Y = `-280`.
- **Track V2 (B-Roll):** Macro cutaways of fabric weave, collar fusing, mill stamp, and trouser stretch. Dynamic Zoom Ease-In.
- **Track V1 (Hero Dialogue):** Alternate Zoom between `1.000` (wide) and `1.150` (punch-in) on dialogue cuts.
- **Track A1 (Dialogue Voice):** Voice Isolation `75%`. Target active speech volume `-10 dBFS`.
- **Track A2 (Music):** Ducked ambient groove at `-25 dB`.
- **Track A3 (SFX):** `pop_ui_soft.wav` on badge arrivals, `whoosh_transition.wav` on outfit cutaways.
"""
        for folder in [folder_client, folder_ws]:
            with open(os.path.join(folder, "SCRIPT.md"), "w", encoding="utf-8") as f:
                f.write(script_md)
            with open(os.path.join(folder, "CAPTION.txt"), "w", encoding="utf-8") as f:
                f.write(item["caption_raw"])

        pdf_name = item["pdf_name"]
        out_paths = [
            os.path.join(folder_client, pdf_name),
            os.path.join(folder_ws, pdf_name),
            os.path.join(CLIENT_ROOT, pdf_name),
            os.path.join(WORKSPACE_ROOT, pdf_name)
        ]
        generate_pdf(item, out_paths)

if __name__ == "__main__":
    main()
