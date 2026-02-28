"""
╔══════════════════════════════════════════════════════╗
║        ✨  S t y l e  D N A  ✨                  ║
║    Generative AI-Powered Fashion Recommendation      ║
║                                                      ║
║  Run:  streamlit run stylesDNA.py                   ║
╚══════════════════════════════════════════════════════╝
"""

import streamlit as st
from dataclasses import dataclass, field
from typing import List, Optional, Dict
from enum import Enum
import random

# ─────────────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────────────
st.set_page_config(
    page_title="StyleDNA — AI Fashion Advisor",
    page_icon="👗",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────
#  CSS STYLING
# ─────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;600;700&family=DM+Sans:wght@300;400;500;600&display=swap');

:root {
    --gold: #c9a96e; --gold-light: #e8cfa0;
    --rose: #d4a5a5; --sage: #8fab8f;
    --bg:   #0d0a0f; --card: rgba(255,255,255,0.04);
    --text: #ede8e3; --muted: #9a8f87;
    --border: rgba(201,169,110,0.2);
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--bg);
    color: var(--text);
}
.main > div { padding-top: 0 !important; }
#MainMenu, footer, header { visibility: hidden; }

/* Hero */
.hero {
    background: linear-gradient(135deg,#1a0e0a,#0f0d14,#0a120e);
    border-bottom: 1px solid var(--border);
    padding: 2.5rem 3rem 2rem;
    text-align: center;
}
.hero-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 3.4rem; font-weight: 700;
    background: linear-gradient(90deg,var(--gold-light),var(--rose),var(--sage),var(--gold));
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    margin: 0; line-height: 1.1;
}
.hero-sub {
    color: var(--muted); font-size: 0.95rem;
    letter-spacing: 0.18em; text-transform: uppercase; margin-top: 0.5rem;
}

/* Cards */
.card {
    background: var(--card); border: 1px solid var(--border);
    border-radius: 12px; padding: 1.4rem 1.6rem; margin-bottom: 1rem;
}
.card-gold { border-color: rgba(201,169,110,0.4); background: linear-gradient(135deg,rgba(201,169,110,0.07),rgba(201,169,110,0.02)); }
.card-rose { border-color: rgba(212,165,165,0.35); background: linear-gradient(135deg,rgba(212,165,165,0.06),transparent); }
.card-sage { border-color: rgba(143,171,143,0.35); background: linear-gradient(135deg,rgba(143,171,143,0.06),transparent); }

/* Section titles */
.sec-title {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.55rem; font-weight: 600; color: var(--gold-light);
    border-left: 3px solid var(--gold); padding-left: 0.75rem;
    margin: 0.5rem 0 0.2rem;
}
.sec-sub { color: var(--muted); font-size: 0.83rem; padding-left: 1rem; margin-bottom: 1rem; }

/* Tags */
.tag { display:inline-block; background:rgba(201,169,110,0.12); border:1px solid rgba(201,169,110,0.3); color:var(--gold-light); border-radius:20px; padding:3px 12px; font-size:0.78rem; margin:2px 3px; }
.tag-r { background:rgba(212,165,165,0.12); border-color:rgba(212,165,165,0.3); color:var(--rose); }
.tag-s { background:rgba(143,171,143,0.12); border-color:rgba(143,171,143,0.3); color:var(--sage); }

/* Outfit result */
.outfit-card {
    background: linear-gradient(145deg,rgba(201,169,110,0.07),rgba(212,165,165,0.04));
    border: 1px solid rgba(201,169,110,0.25); border-radius: 14px;
    padding: 1.5rem 1.8rem; margin-bottom: 1.2rem;
}
.outfit-name { font-family:'Cormorant Garamond',serif; font-size:1.4rem; font-weight:700; color:var(--gold-light); }

/* Tip card */
.tip-card {
    border-left: 3px solid var(--gold); padding: 0.8rem 1.2rem;
    margin: 0.6rem 0; background: rgba(201,169,110,0.04); border-radius: 0 8px 8px 0;
}
.tip-cat { font-size:0.72rem; letter-spacing:0.12em; text-transform:uppercase; color:var(--gold); font-weight:600; }
.tip-title { font-family:'Cormorant Garamond',serif; font-size:1.05rem; color:var(--text); font-weight:600; margin:2px 0; }
.tip-body { color:var(--muted); font-size:0.88rem; line-height:1.6; }

/* Trending */
.trend-card {
    border:1px solid rgba(212,165,165,0.25); border-radius:12px;
    padding:1.2rem 1.4rem; margin-bottom:1rem;
    background:linear-gradient(135deg,rgba(212,165,165,0.05),transparent);
}
.trend-title { font-family:'Cormorant Garamond',serif; font-size:1.2rem; font-weight:700; color:var(--rose); }
.trend-body  { color:var(--muted); font-size:0.88rem; line-height:1.6; margin:0.4rem 0; }

/* Privacy badges */
.priv-on  { background:rgba(143,171,143,0.12); border:1px solid rgba(143,171,143,0.4); color:var(--sage);  border-radius:8px; padding:6px 14px; font-size:0.8rem; text-align:center; margin-bottom:1rem; }
.priv-off { background:rgba(212,165,165,0.08); border:1px solid rgba(212,165,165,0.3); color:var(--rose);  border-radius:8px; padding:6px 14px; font-size:0.8rem; text-align:center; margin-bottom:1rem; }

/* Streamlit overrides */
.stTabs [data-baseweb="tab-list"]  { background:rgba(255,255,255,0.02); border-bottom:1px solid var(--border); }
.stTabs [data-baseweb="tab"]       { font-family:'DM Sans',sans-serif; font-size:0.9rem; color:var(--muted) !important; padding:0.75rem 1.4rem; background:transparent !important; }
.stTabs [aria-selected="true"]     { color:var(--gold-light) !important; border-bottom:2px solid var(--gold) !important; }
.stSelectbox > div > div, .stTextInput > div > div > input, .stTextArea > div > div > textarea, .stMultiSelect > div > div {
    background:rgba(255,255,255,0.04) !important; border:1px solid var(--border) !important;
    border-radius:8px !important; color:var(--text) !important;
}
.stButton > button {
    background:linear-gradient(135deg,var(--gold),#a87d45) !important;
    color:#0d0a0f !important; border:none !important; border-radius:8px !important;
    font-family:'DM Sans',sans-serif !important; font-weight:600 !important;
    letter-spacing:0.04em !important; padding:0.6rem 2rem !important;
}
.stButton > button:hover { transform:translateY(-1px) !important; box-shadow:0 6px 20px rgba(201,169,110,0.35) !important; }
section[data-testid="stSidebar"] { background:#0a080c !important; border-right:1px solid var(--border) !important; }
section[data-testid="stSidebar"] * { color:var(--text) !important; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────
#  ENUMS
# ─────────────────────────────────────────────────────
class SkinTone(Enum):
    FAIR="Fair"; LIGHT="Light"; MEDIUM="Medium"
    OLIVE="Olive"; TAN="Tan"; DARK="Dark"; DEEP="Deep"

class BodyType(Enum):
    HOURGLASS="Hourglass"; PEAR="Pear"; APPLE="Apple"
    RECTANGLE="Rectangle"; INVERTED="Inverted Triangle"
    PETITE="Petite"; PLUS="Plus Size"

class Occasion(Enum):
    COLLEGE="College / Campus"; WORK="Work / Office"
    PARTY="Party / Nightout"; TRIP="Trip / Travel"
    TRADITIONAL="Traditional / Festival"; WEDDING="Wedding / Formal"
    CASUAL="Casual / Everyday"; GYM="Gym / Active"

class StyleVibe(Enum):
    TRADITIONAL="Traditional"; MODERN="Modern"
    INDO_WESTERN="Indo-Western"; MINIMALIST="Minimalist"
    MAXIMALIST="Maximalist"; BOHO="Boho"
    STREETWEAR="Streetwear"; AESTHETIC="Aesthetic"

class Season(Enum):
    SUMMER="Summer"; WINTER="Winter"
    MONSOON="Monsoon"; SPRING="Spring / Autumn"

class ClothingType(Enum):
    TOP="Top"; BOTTOM="Bottom"; DRESS="Dress / Kurta"
    OUTERWEAR="Outerwear"; FOOTWEAR="Footwear"
    ACCESSORY="Accessory"; TRADITIONAL="Traditional Wear"

class Gender(Enum):
    FEMALE="Female"; MALE="Male"; NON_BINARY="Non-Binary"

# ─────────────────────────────────────────────────────
#  DATA MODELS
# ─────────────────────────────────────────────────────
@dataclass
class WardrobeItem:
    item_id: str; name: str; clothing_type: ClothingType
    colors: List[str]; occasions: List[str]; seasons: List[str]
    price: Optional[int] = None; is_adaptive: bool = False

# ─────────────────────────────────────────────────────
#  COLOR + BODY ENGINE DATA
# ─────────────────────────────────────────────────────
SKIN_DATA = {
    SkinTone.FAIR:   {"best":["soft pastels","powder blue","blush pink","lavender","mint green","ivory","peach"],"avoid":["neon yellow","washed-out beige"],"metals":["Silver","Rose Gold"],"makeup":"Cool-toned foundation · Rosy blush · Berry lips"},
    SkinTone.LIGHT:  {"best":["dusty rose","sky blue","sage green","warm beige","coral","lilac","champagne"],"avoid":["very pale yellows","neon colors"],"metals":["Silver","Gold","Rose Gold"],"makeup":"Neutral foundation · Peach blush · Nude or coral lips"},
    SkinTone.MEDIUM: {"best":["warm terracotta","olive green","burnt orange","camel","rust","deep teal","cobalt"],"avoid":["very pale pastels","dull browns near skin"],"metals":["Gold","Bronze","Copper"],"makeup":"Warm foundation · Bronze blush · Terracotta lips"},
    SkinTone.OLIVE:  {"best":["earthy tones","warm browns","rust","golden yellow","coral","jewel tones"],"avoid":["cool grey","icy pastels"],"metals":["Gold","Copper","Bronze"],"makeup":"Warm golden foundation · Bronzer · Terracotta lips"},
    SkinTone.TAN:    {"best":["fuchsia","coral","turquoise","royal blue","golden yellow","lime green"],"avoid":["skin-tone neutrals","very dark browns"],"metals":["Gold","Copper"],"makeup":"Warm-neutral foundation · Coral blush · Bold lips"},
    SkinTone.DARK:   {"best":["emerald","sapphire","ruby red","bright white","electric yellow","fuchsia","orange"],"avoid":["muted earth tones alone"],"metals":["Gold","Copper","Yellow Gold"],"makeup":"Deep foundation · Warm blush · Bold red or berry lips"},
    SkinTone.DEEP:   {"best":["deep purple","electric blue","crisp white","bold red","fuchsia","bright coral","jade"],"avoid":["dull muted tones"],"metals":["Gold","Yellow Gold","Rose Gold"],"makeup":"Rich deep foundation · Bright blush · Bold lips"},
}

BODY_DATA = {
    BodyType.HOURGLASS: {"goal":"Highlight your natural waist","best":["wrap dresses","belted outfits","fitted tops","high-waist bottoms"],"avoid":["boxy oversized tops","drop-waist dresses"],"tops":["V-neck","Wrap top","Fitted blouse"],"bottoms":["High-waist jeans","Pencil skirt","A-line skirt"],"dress":["Wrap dress","Bodycon","Fit-and-flare"],"adaptive":"Wrap styles and elastic waistbands work great"},
    BodyType.PEAR:      {"goal":"Balance hips with statement upper body","best":["A-line skirts","dark bottoms","statement tops","off-shoulder"],"avoid":["tight pants","light-colored bottoms"],"tops":["Off-shoulder","Boat neck","Puff sleeves"],"bottoms":["A-line skirt","Bootcut pants","Dark straight-leg"],"dress":["A-line dress","Empire waist","Fit-and-flare"],"adaptive":"Elastic waistbands with A-line skirts"},
    BodyType.APPLE:     {"goal":"Define waist, elongate torso","best":["empire waist","wrap style","V-neck","flowy fabrics"],"avoid":["tight waistbands","horizontal stripes at midsection"],"tops":["V-neck","Wrap top","Longline tops"],"bottoms":["Straight-leg","Bootcut","A-line skirt"],"dress":["Empire waist","Wrap dress","Shift dress"],"adaptive":"Drawstring and elastic waist options"},
    BodyType.RECTANGLE: {"goal":"Create curves and add dimension","best":["ruffles","peplum","layers","belted looks"],"avoid":["shapeless sacks","minimal lines with no detail"],"tops":["Peplum","Ruffled","Off-shoulder"],"bottoms":["Wide-leg pants","Pleated skirt","Flared jeans"],"dress":["Fit-and-flare","Wrap dress","Tiered dress"],"adaptive":"Layering vests and cardigans adds shape"},
    BodyType.INVERTED:  {"goal":"Balance broad shoulders","best":["wide-leg pants","A-line skirts","V-neck"],"avoid":["boat neck","puff sleeves","shoulder embellishments"],"tops":["V-neck","Scoop neck","Halter neck"],"bottoms":["Wide-leg pants","Flared skirt","Palazzo"],"dress":["A-line dress","Fit-and-flare with full skirt"],"adaptive":"Magnetic front-closure tops"},
    BodyType.PETITE:    {"goal":"Elongate the frame","best":["vertical stripes","monochrome","cropped tops","high-waist"],"avoid":["oversized clothing","heavy layers"],"tops":["Cropped top","Fitted blouse","V-neck"],"bottoms":["High-waist jeans","Mini skirt","Crop pants"],"dress":["Mini dress","Monochrome","Wrap dress (midi)"],"adaptive":"Adjustable hems, lightweight pieces"},
    BodyType.PLUS:      {"goal":"Celebrate curves — comfort + confidence","best":["empire waist","wrap style","stretchy fabrics","flowy pieces"],"avoid":["overly tight","stiff fabrics"],"tops":["Wrap top","V-neck","Empire top","Flowy tunic"],"bottoms":["Straight-leg","Wide-leg palazzo","A-line"],"dress":["Wrap dress","Shift dress","Empire waist","Maxi"],"adaptive":"Stretch fabrics, front-open designs, easy closures"},
}

HAIR_TIPS = {
    StyleVibe.TRADITIONAL:"Low bun with gajra, or loose braids with flowers",
    StyleVibe.INDO_WESTERN:"Soft waves or half-up half-down with accessories",
    StyleVibe.MODERN:"Sleek straight hair or a high ponytail",
    StyleVibe.BOHO:"Loose beach waves or messy bun with face-framing pieces",
    StyleVibe.MINIMALIST:"Clean bun or straight blowout",
    StyleVibe.MAXIMALIST:"Voluminous curls or an elaborate updo",
    StyleVibe.STREETWEAR:"Space buns, slick back, or a stylish cap",
    StyleVibe.AESTHETIC:"Soft curtain bangs or a ribbon-tied low pony",
}

SHOPPING_STORES = {
    "budget": {"Meesho":"https://www.meesho.com","Flipkart Fashion":"https://www.flipkart.com/clothing-and-accessories","Amazon Fashion":"https://www.amazon.in/fashion"},
    "mid":    {"Myntra":"https://www.myntra.com","Ajio":"https://www.ajio.com","Westside":"https://www.westside.com","W for Woman":"https://www.wforwoman.com"},
    "premium":{"Nykaa Fashion":"https://www.nykaafashion.com","Fabindia":"https://www.fabindia.com","Manyavar":"https://www.manyavar.com"},
}

# ─────────────────────────────────────────────────────
#  OUTFIT CATALOG
# ─────────────────────────────────────────────────────
CATALOG = [
    # COLLEGE
    {"name":"Campus Casual Chic","occ":Occasion.COLLEGE,"season":Season.SUMMER,"vibe":StyleVibe.MODERN,"gender":["Female","Non-Binary"],"pieces":["White graphic tee","High-waist mom jeans","White sneakers","Canvas tote"],"colors":["white","blue","neutral"],"styles":["high-waist","casual fitted"],"desc":"Effortlessly cool for lectures and hangouts.","budget":(800,2500)},
    {"name":"Boho Campus Look","occ":Occasion.COLLEGE,"season":Season.SPRING,"vibe":StyleVibe.BOHO,"gender":["Female","Non-Binary"],"pieces":["Floral wrap top","Flared denim","Strappy sandals","Layered necklaces"],"colors":["floral","blue","tan"],"styles":["wrap top","flared"],"desc":"Free-spirited and feminine — stand out on campus.","budget":(1200,3500)},
    {"name":"Street-Smart College","occ":Occasion.COLLEGE,"season":Season.SUMMER,"vibe":StyleVibe.STREETWEAR,"gender":["Male"],"pieces":["Oversized graphic tee","Cargo pants","Chunky sneakers","Cap"],"colors":["black","grey","olive"],"styles":["oversized","cargo"],"desc":"Y2K meets Gen-Z — big on campus right now.","budget":(1000,3000)},
    {"name":"Clean College Look","occ":Occasion.COLLEGE,"season":Season.SUMMER,"vibe":StyleVibe.MINIMALIST,"gender":["Male"],"pieces":["Plain polo shirt","Slim chinos","White leather sneakers","Watch"],"colors":["navy","beige","white"],"styles":["slim fit","minimalist"],"desc":"Sharp yet relaxed — always works for class.","budget":(1000,2800)},
    # WORK
    {"name":"Power Office Look","occ":Occasion.WORK,"season":Season.SPRING,"vibe":StyleVibe.MODERN,"gender":["Female","Non-Binary"],"pieces":["Tailored blazer","Straight-leg trousers","White shirt","Block heels"],"colors":["navy","white","black"],"styles":["tailored","straight-leg"],"desc":"Polished and professional — command every room.","budget":(2500,8000)},
    {"name":"Corporate Co-ord Set","occ":Occasion.WORK,"season":Season.SPRING,"vibe":StyleVibe.MODERN,"gender":["Female","Non-Binary"],"pieces":["Bold co-ord suit","Pointed-toe heels","Structured tote","Sleek watch"],"colors":["cobalt blue","forest green","burgundy"],"styles":["tailored","co-ord"],"desc":"Power dressing redefined — bold and sleek.","budget":(3000,10000)},
    {"name":"Business Casual","occ":Occasion.WORK,"season":Season.SPRING,"vibe":StyleVibe.MODERN,"gender":["Male"],"pieces":["Oxford shirt","Well-fitted chinos","Derby shoes","Leather belt"],"colors":["light blue","khaki","brown"],"styles":["fitted","business casual"],"desc":"Smart without being stiff — meetings and beyond.","budget":(2000,6000)},
    # PARTY
    {"name":"Night Out Glam","occ":Occasion.PARTY,"season":Season.SUMMER,"vibe":StyleVibe.MAXIMALIST,"gender":["Female","Non-Binary"],"pieces":["Sequin mini dress","Strappy heels","Clutch bag","Statement earrings"],"colors":["gold","silver","black"],"styles":["fitted","mini"],"desc":"Shine brightest on the dance floor.","budget":(1800,6000)},
    {"name":"Party Night Look","occ":Occasion.PARTY,"season":Season.SUMMER,"vibe":StyleVibe.STREETWEAR,"gender":["Male"],"pieces":["Black satin shirt","Tailored black pants","Chelsea boots","Silver chain"],"colors":["black","silver"],"styles":["tailored","sleek"],"desc":"Effortlessly cool after dark.","budget":(2000,7000)},
    # TRADITIONAL
    {"name":"Festive Kurta Set","occ":Occasion.TRADITIONAL,"season":Season.SPRING,"vibe":StyleVibe.TRADITIONAL,"gender":["Female","Non-Binary"],"pieces":["Embroidered kurta","Palazzo pants","Kolhapuri sandals","Jhumka earrings"],"colors":["emerald","gold","rust"],"styles":["traditional","A-line"],"desc":"Celebrate every festival in graceful style.","budget":(1500,5000)},
    {"name":"Indo-Western Fusion","occ":Occasion.TRADITIONAL,"season":Season.SPRING,"vibe":StyleVibe.INDO_WESTERN,"gender":["Female","Non-Binary"],"pieces":["Bandhani co-ord set","White sneakers","Oxidized ring stack"],"colors":["maroon","white","gold"],"styles":["co-ord","fusion"],"desc":"Traditional meets trendy — festive brunch perfect.","budget":(2000,6000)},
    {"name":"Kurta Pyjama","occ":Occasion.TRADITIONAL,"season":Season.SUMMER,"vibe":StyleVibe.TRADITIONAL,"gender":["Male"],"pieces":["Straight-cut kurta","White pyjama","Mojari shoes","Pocket square"],"colors":["ivory","white","gold"],"styles":["straight-cut","traditional"],"desc":"Classic, timeless, and undeniably elegant.","budget":(1000,4000)},
    # TRIP
    {"name":"Wanderlust Traveller","occ":Occasion.TRIP,"season":Season.SUMMER,"vibe":StyleVibe.BOHO,"gender":["Female","Male","Non-Binary"],"pieces":["Linen co-ord set","Wide-leg pants","Espadrilles","Crossbody bag"],"colors":["beige","olive","tan"],"styles":["relaxed","wide-leg","flowy"],"desc":"Stylish and practical for every journey.","budget":(1200,4000)},
    # WEDDING
    {"name":"Wedding Guest Lehenga","occ":Occasion.WEDDING,"season":Season.SPRING,"vibe":StyleVibe.TRADITIONAL,"gender":["Female"],"pieces":["Embellished lehenga choli","Dupatta","Heeled sandals","Maang tikka"],"colors":["pink","gold","red"],"styles":["A-line","traditional"],"desc":"Dazzle at every wedding function.","budget":(5000,20000)},
    {"name":"Wedding Sherwani","occ":Occasion.WEDDING,"season":Season.SPRING,"vibe":StyleVibe.TRADITIONAL,"gender":["Male"],"pieces":["Embroidered sherwani","Churidar","Mojari shoes","Brooch"],"colors":["beige","cream","gold"],"styles":["traditional","formal"],"desc":"Royal, regal, and impeccably dressed.","budget":(6000,25000)},
    # CASUAL
    {"name":"Weekend Brunch Look","occ":Occasion.CASUAL,"season":Season.SUMMER,"vibe":StyleVibe.AESTHETIC,"gender":["Female","Non-Binary"],"pieces":["Floral midi skirt","White crop blouse","Mules","Straw bag"],"colors":["white","floral","beige"],"styles":["A-line","crop top","midi"],"desc":"Soft, sunny, and effortlessly chic.","budget":(1000,3500)},
    # GYM
    {"name":"Active Athleisure","occ":Occasion.GYM,"season":Season.SUMMER,"vibe":StyleVibe.STREETWEAR,"gender":["Female","Male","Non-Binary"],"pieces":["Sports bra / Compression tee","Yoga pants / Shorts","Running shoes","Cap"],"colors":["black","neon","grey"],"styles":["fitted","athletic"],"desc":"Perform and look great doing it.","budget":(800,3500)},
]

# ─────────────────────────────────────────────────────
#  STYLING TIPS
# ─────────────────────────────────────────────────────
TIPS = [
    {"cat":"Color","title":"Monochrome Magic","body":"Head-to-toe one color instantly elongates and looks chic. Pick from your best palette for maximum impact.","skin":["all"],"body":["all"]},
    {"cat":"Color","title":"Color Blocking","body":"Pair two bold contrasting colors in distinct blocks — e.g. cobalt blue + burnt orange. Keep patterns minimal.","skin":["Medium","Olive","Tan","Dark","Deep"],"body":["all"]},
    {"cat":"Color","title":"Pastels for Fair Skin","body":"Lavender, blush, and mint complement fair skin beautifully. Swap stark white for cream or ivory.","skin":["Fair","Light"],"body":["all"]},
    {"cat":"Color","title":"Jewel Tones for Deep Skin","body":"Emerald, sapphire, ruby, and gold look absolutely stunning on dark/deep skin. Embrace bold, saturated colors!","skin":["Dark","Deep"],"body":["all"]},
    {"cat":"Color","title":"Warm Tones for Medium/Tan","body":"Terracotta, rust, burnt orange, and camel glow on medium and tan skin tones. Pair with gold accessories.","skin":["Medium","Olive","Tan"],"body":["all"]},
    {"cat":"Body Type","title":"Empire Waist for Apple","body":"Empire-waist tops/dresses cinch just under the bust and flow away from the midsection — super flattering.","skin":["all"],"body":["Apple"]},
    {"cat":"Body Type","title":"Statement Tops for Pear","body":"Draw attention upward with embellished, colorful tops. Keep bottoms dark and simple to balance proportions.","skin":["all"],"body":["Pear"]},
    {"cat":"Body Type","title":"Always Belt It — Hourglass","body":"Define your waist always! Wrap tops, belted dresses, and fitted silhouettes highlight your natural curves.","skin":["all"],"body":["Hourglass"]},
    {"cat":"Body Type","title":"Vertical Lines for Petite","body":"Vertical stripes, monochrome, and high-waist with tucked-in tops all create an illusion of height.","skin":["all"],"body":["Petite"]},
    {"cat":"Body Type","title":"Stretch Fabrics for Plus Size","body":"Jersey, modal, and ponte fabrics are flattering and comfortable — they move with you and drape beautifully.","skin":["all"],"body":["Plus Size"]},
    {"cat":"Occasion","title":"College Smart Casual Rule","body":"Comfortable for long hours, put-together for presentations. High-waist jeans + tucked-in top = always works.","skin":["all"],"body":["all"]},
    {"cat":"Occasion","title":"The Blazer Hack (Office)","body":"3 blazers — black, navy, beige — elevate ANY outfit including jeans and a tee. Most versatile wardrobe piece ever.","skin":["all"],"body":["all"]},
    {"cat":"Occasion","title":"Day-to-Night Party Trick","body":"Swap flats for heels, add statement earrings, switch tote for clutch. Same outfit — totally different vibe.","skin":["all"],"body":["all"]},
    {"cat":"Occasion","title":"Traditional Fusion Tip","body":"Pair a traditional kurta with jeans and white sneakers for an instant Indo-Western look at casual festivals.","skin":["all"],"body":["all"]},
    {"cat":"Occasion","title":"Travel Packing Formula","body":"3 tops + 2 bottoms + 1 dress + 2 shoes = 10+ outfits. Stick to a 3-color palette so everything mixes.","skin":["all"],"body":["all"]},
    {"cat":"Makeup","title":"Find Your Undertone","body":"Cool undertones (pink wrists) → pink/rosy foundation. Warm undertones (golden wrists) → peachy/golden base. Neutral → most shades work!","skin":["all"],"body":["all"]},
    {"cat":"Makeup","title":"Blush by Face Shape","body":"Round face → diagonal toward temples. Long face → horizontal across cheeks. Heart-shaped → below cheekbones.","skin":["all"],"body":["all"]},
    {"cat":"Budget","title":"The 80/20 Wardrobe Rule","body":"80% budget on basics (jeans, white tee, black dress, blazer) and 20% on trendy statement pieces. Basics have infinite ROI.","skin":["all"],"body":["all"]},
    {"cat":"Budget","title":"Thrift & Upcycle","body":"Meesho, OLX Fashion, and thrift stores have hidden gems. A ₹200 thrift piece tailored = custom and unique!","skin":["all"],"body":["all"]},
    {"cat":"Adaptive","title":"Magnetic Closures","body":"Look for clothing with magnetic buttons instead of traditional ones — many brands now offer adaptive collections.","skin":["all"],"body":["all"]},
    {"cat":"Adaptive","title":"Seated Silhouettes","body":"A-line and flared skirts sit beautifully when seated. Side-zip pants are easier than front buttons.","skin":["all"],"body":["all"]},
]

TRENDING = [
    {"title":"Coquette Aesthetic","vibe":"Aesthetic","season":"Summer","desc":"Soft bows, lace trims, ballet flats, and pastel mini skirts. Very feminine and delicate — all over Instagram.","pieces":["Bow headband","Lace-trimmed top","Pink mini skirt","Ballet flats"],"palette":["blush pink","ivory","baby blue","soft lilac"],"inspo":"Global trend — Miu Miu inspired"},
    {"title":"Street Style Oversized","vibe":"Streetwear","season":"Summer","desc":"Oversized hoodies, cargo pants, chunky sneakers — Y2K meets Gen-Z. Big in Indian college campuses.","pieces":["Oversized graphic hoodie","Cargo pants","Chunky sneakers","Crossbody bag"],"palette":["black","grey","off-white","army green"],"inspo":"Komal Pandey, Kritika Khurana"},
    {"title":"Modern Saree Drape","vibe":"Indo-Western","season":"Spring","desc":"Traditional saree draped in a modern way — pre-stitched, belted, or with a crop blouse and sneakers.","pieces":["Pastel georgette saree","Embellished crop blouse","Statement belt","Heels or sneakers"],"palette":["powder blue","mint","gold","ivory"],"inspo":"Masoom Minawala, Dolly Singh"},
    {"title":"Corporate Slay","vibe":"Modern","season":"Spring","desc":"Power dressing — co-ord suits in bold colors, minimal accessories, and unstoppable confidence.","pieces":["Bold color co-ord suit","Pointed-toe heels","Sleek watch","Structured tote"],"palette":["cobalt blue","forest green","burgundy","camel"],"inspo":"Global workwear trend 2025"},
    {"title":"Festival Boho Kurta","vibe":"Boho","season":"Spring","desc":"Handblock-printed kurta, mirror-work dupatta, kolhapuri sandals — earthy and artistic for Indian festivals.","pieces":["Block-print long kurta","Mirror-work dupatta","Kolhapuri sandals","Oxidized jewelry"],"palette":["indigo","rust","mustard","ivory"],"inspo":"Masoom Minawala, Srishti Dixit"},
    {"title":"Athleisure Elevated","vibe":"Streetwear","season":"Summer","desc":"Sports bra with a blazer thrown over, wide-leg joggers, chunky trainers — gym-to-street seamlessly.","pieces":["Sports bra","Oversized blazer","Wide-leg joggers","Chunky trainers"],"palette":["black","neon green","white"],"inspo":"Global Gen-Z trend"},
]

# ─────────────────────────────────────────────────────
#  SCORING FUNCTIONS
# ─────────────────────────────────────────────────────
def score_color(colors, skin: SkinTone) -> float:
    d = SKIN_DATA.get(skin, {})
    best  = [c.lower() for c in d.get("best", [])]
    avoid = [c.lower() for c in d.get("avoid", [])]
    score = 0.5
    for c in [x.lower() for x in colors]:
        if any(b in c or c in b for b in best):  score += 0.15
        if any(a in c or c in a for a in avoid): score -= 0.20
    return round(max(0.0, min(1.0, score)), 2)

def score_fit(styles, body: BodyType) -> float:
    d = BODY_DATA.get(body, {})
    best  = [s.lower() for s in d.get("best", [])]
    avoid = [s.lower() for s in d.get("avoid", [])]
    score = 0.5
    for s in [x.lower() for x in styles]:
        if any(b in s or s in b for b in best):  score += 0.15
        if any(a in s or s in a for a in avoid): score -= 0.20
    return round(max(0.0, min(1.0, score)), 2)

def budget_score(b_min, b_max, u_min, u_max) -> float:
    if b_max <= u_max and b_min >= u_min: return 1.0
    if b_min <= u_max:
        overlap = min(b_max, u_max) - max(b_min, u_min)
        return max(0.0, overlap / max(b_max - b_min, 1))
    return 0.0

def vibe_score(vibe, selected_vibes) -> float:
    if not selected_vibes: return 0.5
    return 1.0 if vibe in selected_vibes else 0.0

def seasons_compat(outfit_s: Season, user_s: Season) -> bool:
    compat = {
        Season.SUMMER:[Season.SUMMER,Season.SPRING],
        Season.WINTER:[Season.WINTER],
        Season.MONSOON:[Season.MONSOON,Season.SUMMER],
        Season.SPRING:[Season.SPRING,Season.SUMMER],
    }
    return user_s in compat.get(outfit_s, [outfit_s])

def get_shops(budget_max: int) -> Dict:
    if budget_max <= 1500:   return SHOPPING_STORES["budget"]
    elif budget_max <= 5000: return SHOPPING_STORES["mid"]
    else:                    return SHOPPING_STORES["premium"]

def recommend(gender, skin, body, occasion, season, vibes, budget_min, budget_max, adaptive, top_n=3):
    scored = []
    for t in CATALOG:
        if t["occ"] != occasion: continue
        if not seasons_compat(t["season"], season): continue
        if gender not in t.get("gender", [gender]): continue
        cs = score_color(t["colors"], skin)
        fs = score_fit(t["styles"], body)
        vs = vibe_score(t["vibe"], vibes)
        bs = budget_score(t["budget"][0], t["budget"][1], budget_min, budget_max)
        total = round(0.30*cs + 0.30*fs + 0.20*vs + 0.20*bs, 3)
        scored.append((total, t))
    scored.sort(key=lambda x: x[0], reverse=True)
    return scored[:top_n]

def get_tips_for_user(skin_val, body_val, category=None, limit=5):
    results = []
    for tip in TIPS:
        if category and tip["cat"].lower() != category.lower(): continue
        skin_match = "all" in tip["skin"] or skin_val in tip["skin"]
        body_match = "all" in tip["body"] or body_val in tip["body"]
        if skin_match or body_match:
            results.append(tip)
    return results[:limit]

# ─────────────────────────────────────────────────────
#  SESSION STATE — Wardrobe
# ─────────────────────────────────────────────────────
if "wardrobe" not in st.session_state:
    st.session_state.wardrobe: List[WardrobeItem] = []

# ─────────────────────────────────────────────────────
#  HERO HEADER
# ─────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-title">✦ StyleDNA</div>
  <div class="hero-sub">Generative AI — Powered Fashion Recommendation System</div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────
#  SIDEBAR — User Profile
# ─────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### 👤 Your Style Profile")

    privacy = st.toggle("🔒 Privacy Mode (No Data Stored)", value=True)
    if privacy:
        st.markdown('<div class="priv-on">🔒 Privacy ON — session only, no storage</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="priv-off">⚠️ Privacy OFF — data may be saved</div>', unsafe_allow_html=True)

    st.divider()
    st.markdown("#### 🧬 Physical Attributes")
    gender    = st.selectbox("Gender", [g.value for g in Gender])
    skin_sel  = st.selectbox("Skin Tone", [s.value for s in SkinTone])
    body_sel  = st.selectbox("Body Type", [b.value for b in BodyType])

    st.divider()
    st.markdown("#### 🎯 Style Preferences")
    occ_sel   = st.selectbox("Primary Occasion", [o.value for o in Occasion])
    vibe_sel  = st.multiselect("Style Vibe(s)", [v.value for v in StyleVibe], default=["Modern"])
    season_sel= st.selectbox("Season", [s.value for s in Season])

    st.divider()
    st.markdown("#### 💰 Budget (₹)")
    budget_max = st.slider("Max Budget", 500, 25000, 3500, step=250)
    budget_min = st.slider("Min Budget", 0, budget_max, 500, step=250)

    st.divider()
    st.markdown("#### ♿ Inclusive Fashion")
    adaptive  = st.checkbox("Adaptive / Inclusive Fashion needs")
    influencer= st.text_input("Style Inspiration (optional)", placeholder="e.g. Komal Pandey")

# ─────────────────────────────────────────────────────
#  Resolve Enums from Selections
# ─────────────────────────────────────────────────────
skin_enum  = next(s for s in SkinTone if s.value == skin_sel)
body_enum  = next(b for b in BodyType if b.value == body_sel)
occ_enum   = next(o for o in Occasion if o.value == occ_sel)
season_enum= next(s for s in Season   if s.value == season_sel)
vibe_enums = [v for v in StyleVibe if v.value in vibe_sel]

skin_data  = SKIN_DATA[skin_enum]
body_data  = BODY_DATA[body_enum]

# ─────────────────────────────────────────────────────
#  TABS
# ─────────────────────────────────────────────────────
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "👗 Recommendations",
    "🎨 Style Profile",
    "💡 Styling Tips",
    "🔥 Trending Looks",
    "🗂️ Wardrobe Manager",
])

# ══════════════════════════════════════════
#  TAB 1 — RECOMMENDATIONS
# ══════════════════════════════════════════
with tab1:
    st.markdown('<div class="sec-title">Outfit Recommendations</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">Personalised to your skin tone, body type, occasion, budget & vibe</div>', unsafe_allow_html=True)

    col_a, col_b = st.columns([3, 1])
    with col_a:
        extra_desc = st.text_area("Tell StyleDNA more (optional)",
            placeholder="e.g. I need a college farewell look, something elegant but not too formal...",
            height=80)
    with col_b:
        st.markdown("**Your tags:**")
        st.markdown(f'<span class="tag">👤 {body_sel}</span>', unsafe_allow_html=True)
        st.markdown(f'<span class="tag">🎨 {skin_sel}</span>', unsafe_allow_html=True)
        st.markdown(f'<span class="tag">💰 ₹{budget_min}–₹{budget_max}</span>', unsafe_allow_html=True)
        if adaptive:
            st.markdown('<span class="tag-s tag">♿ Adaptive</span>', unsafe_allow_html=True)
        if influencer:
            st.markdown(f'<span class="tag-r tag">⭐ {influencer}</span>', unsafe_allow_html=True)

    inc_makeup  = st.checkbox("Include Makeup & Hair Tips 💄")
    inc_acc     = st.checkbox("Include Accessory Suggestions 👜")
    inc_shopping= st.checkbox("Include Shopping Links 🛍️")

    if st.button("✦ Generate My Style Recommendations", use_container_width=True):
        results = recommend(gender, skin_enum, body_enum, occ_enum, season_enum,
                            vibe_enums, budget_min, budget_max, adaptive, top_n=3)

        if not results:
            st.warning("No exact matches found — showing top picks from similar occasions!")
            results = recommend(gender, skin_enum, body_enum, Occasion.CASUAL,
                                season_enum, vibe_enums, budget_min, budget_max, adaptive, top_n=3)

        if results:
            st.markdown(f"### ✨ Top {len(results)} Looks For You")
            for score, t in results:
                pct = int(score * 100)
                score_color_cls = "score-high" if pct >= 70 else ("score-mid" if pct >= 50 else "score-low")
                metals = skin_data.get("metals", ["Gold"])
                accessories = [
                    f"{metals[0]} jewelry — best metal tone for your skin",
                    f"A {t['colors'][0] if t['colors'] else 'neutral'}-toned bag to complete the look",
                    "Minimalist watch or statement necklace depending on neckline",
                ]
                if adaptive:
                    accessories.append("♿ Look for magnetic closures and elastic waistbands for ease")
                if influencer:
                    accessories.append(f"Draw inspiration from {influencer}'s signature accessory choices")

                shops = get_shops(budget_max)
                hair  = HAIR_TIPS.get(t["vibe"], "Style to complement your outfit vibe")

                st.markdown(f"""
                <div class="outfit-card">
                  <div class="outfit-name">👗 {t['name']}</div>
                  <div class="score-label">Match Score: <span class="{score_color_cls}"><b>{pct}%</b></span></div>
                  <div style="margin:6px 0 14px;">
                    <span class="tag">{t['occ'].value}</span>
                    <span class="tag">{t['season'].value}</span>
                    <span class="tag">{t['vibe'].value}</span>
                    <span class="tag">₹{t['budget'][0]:,} – ₹{t['budget'][1]:,}</span>
                  </div>
                  <p style="color:#9a8f87;font-size:0.9rem;margin-bottom:1rem;">{t['desc']}</p>
                  <b style="color:#c9a96e;font-size:0.85rem;">🧥 OUTFIT PIECES</b><br/>
                  {''.join(f'<span class="tag" style="margin-top:5px;">• {p}</span>' for p in t['pieces'])}
                  <br/><br/>
                  <b style="color:#c9a96e;font-size:0.85rem;">🎨 COLOR PALETTE</b><br/>
                  {''.join(f'<span class="tag-r tag">{c}</span>' for c in t['colors'])}
                </div>
                """, unsafe_allow_html=True)

                if inc_makeup:
                    st.markdown(f"""
                    <div class="tip-card">
                      <div class="tip-cat">💄 Makeup & Hair</div>
                      <div class="tip-body"><b>Makeup:</b> {skin_data.get('makeup','Natural makeup')}</div>
                      <div class="tip-body"><b>Hair:</b> {hair}</div>
                    </div>""", unsafe_allow_html=True)

                if inc_acc:
                    st.markdown(f"""
                    <div class="tip-card">
                      <div class="tip-cat">👜 Accessories</div>
                      {"".join(f'<div class="tip-body">• {a}</div>' for a in accessories)}
                    </div>""", unsafe_allow_html=True)

                if inc_shopping:
                    links_html = "".join(f'<a href="{url}" target="_blank" class="shop-link">🔗 {name}</a>' for name, url in shops.items())
                    st.markdown(f"""
                    <div class="tip-card">
                      <div class="tip-cat">🛍️ Shop This Look</div>
                      <div style="margin-top:8px;">{links_html}</div>
                    </div>""", unsafe_allow_html=True)

                if adaptive:
                    st.markdown(f"""
                    <div class="tip-card" style="border-left-color:#8fab8f;">
                      <div class="tip-cat" style="color:#8fab8f;">♿ Adaptive Fashion Tip</div>
                      <div class="tip-body">{body_data.get('adaptive','Choose comfortable, easy-to-wear fabrics.')}</div>
                    </div>""", unsafe_allow_html=True)

                st.markdown('<div style="margin:0.5rem 0; border-top:1px solid rgba(201,169,110,0.1);"></div>', unsafe_allow_html=True)

            if privacy:
                st.info("🔒 Privacy Mode is ON — no data has been saved.")
        else:
            st.error("No outfits found. Try adjusting your filters.")

# ══════════════════════════════════════════
#  TAB 2 — STYLE PROFILE
# ══════════════════════════════════════════
with tab2:
    st.markdown('<div class="sec-title">Your Color & Body Guide</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">Personalised based on your skin tone and body type</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown(f"""
        <div class="card card-gold">
          <div class="tip-cat">🎨 Skin Tone — {skin_sel}</div>
          <br/>
          <div class="tip-body"><b style="color:#e8cfa0;">✅ Best Colors</b><br/>
          {''.join(f'<span class="tag" style="margin-top:4px;">{c}</span>' for c in skin_data.get('best',[])[:6])}</div>
          <br/>
          <div class="tip-body"><b style="color:#d4a5a5;">❌ Avoid</b><br/>
          {''.join(f'<span class="tag-r tag" style="margin-top:4px;">{c}</span>' for c in skin_data.get('avoid',[]))}</div>
          <br/>
          <div class="tip-body"><b style="color:#e8cfa0;">💎 Best Metal Tones</b><br/>
          {''.join(f'<span class="tag-s tag">{m}</span>' for m in skin_data.get('metals',[]))}</div>
          <br/>
          <div class="tip-body"><b style="color:#e8cfa0;">💄 Makeup Guide</b><br/>
          <span style="color:#9a8f87;">{skin_data.get('makeup','')}</span></div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="card card-rose">
          <div class="tip-cat">👗 Body Type — {body_sel}</div>
          <br/>
          <div class="tip-body"><b style="color:#e8cfa0;">🎯 Goal</b><br/>
          <span style="color:#ede8e3;">{body_data.get('goal','')}</span></div>
          <br/>
          <div class="tip-body"><b style="color:#8fab8f;">✅ Best Fits</b><br/>
          {''.join(f'<span class="tag-s tag" style="margin-top:4px;">{s}</span>' for s in body_data.get('best',[]))}</div>
          <br/>
          <div class="tip-body"><b style="color:#d4a5a5;">❌ Avoid</b><br/>
          {''.join(f'<span class="tag-r tag" style="margin-top:4px;">{s}</span>' for s in body_data.get('avoid',[]))}</div>
          <br/>
          <div class="tip-body"><b style="color:#e8cfa0;">👕 Best Tops</b>: {', '.join(body_data.get('tops',[]))}</div>
          <div class="tip-body"><b style="color:#e8cfa0;">👖 Best Bottoms</b>: {', '.join(body_data.get('bottoms',[]))}</div>
          <div class="tip-body"><b style="color:#e8cfa0;">👗 Best Dresses</b>: {', '.join(body_data.get('dress',[]))}</div>
        </div>
        """, unsafe_allow_html=True)

    if adaptive:
        st.markdown(f"""
        <div class="card card-sage">
          <div class="tip-cat" style="color:#8fab8f;">♿ Adaptive Fashion Guide</div>
          <div class="tip-body" style="margin-top:8px;">{body_data.get('adaptive','Choose comfortable, accessible clothing.')}</div>
        </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════
#  TAB 3 — STYLING TIPS
# ══════════════════════════════════════════
with tab3:
    st.markdown('<div class="sec-title">Personalised Styling Tips</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">Curated based on your profile — practical, expert advice</div>', unsafe_allow_html=True)

    all_cats = sorted(set(t["cat"] for t in TIPS))
    sel_cat  = st.selectbox("Filter by Category", ["All"] + all_cats)

    cat_filter = None if sel_cat == "All" else sel_cat
    tips_shown = get_tips_for_user(skin_sel, body_sel, category=cat_filter, limit=10)

    if tips_shown:
        for tip in tips_shown:
            st.markdown(f"""
            <div class="tip-card">
              <div class="tip-cat">{tip['cat']}</div>
              <div class="tip-title">{tip['title']}</div>
              <div class="tip-body">{tip['body']}</div>
            </div>""", unsafe_allow_html=True)
    else:
        st.info("No tips found for this combination. Try 'All' category.")

# ══════════════════════════════════════════
#  TAB 4 — TRENDING LOOKS
# ══════════════════════════════════════════
with tab4:
    st.markdown('<div class="sec-title">Trending Looks Right Now</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">Influencer-inspired and runway-to-real-life styles for 2025</div>', unsafe_allow_html=True)

    filter_vibe = st.selectbox("Filter by Vibe", ["All"] + list(set(t["vibe"] for t in TRENDING)))
    shown = [t for t in TRENDING if filter_vibe == "All" or t["vibe"] == filter_vibe]

    for look in shown:
        palette_html = "".join(f'<span class="tag">{c}</span>' for c in look["palette"])
        pieces_html  = "".join(f'<span class="tag-s tag">• {p}</span>' for p in look["pieces"])
        st.markdown(f"""
        <div class="trend-card">
          <div class="trend-title">🔥 {look['title']}</div>
          <div style="margin:4px 0;">
            <span class="tag-r tag">{look['vibe']}</span>
            <span class="tag">{look['season']}</span>
          </div>
          <div class="trend-body">{look['desc']}</div>
          <div class="trend-body"><b style="color:#e8cfa0;">Key Pieces:</b><br/>{pieces_html}</div>
          <div class="trend-body" style="margin-top:6px;"><b style="color:#e8cfa0;">Color Palette:</b><br/>{palette_html}</div>
          <div class="trend-body" style="margin-top:6px;"><b style="color:#e8cfa0;">✦ Inspo:</b> {look['inspo']}</div>
        </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════
#  TAB 5 — WARDROBE MANAGER
# ══════════════════════════════════════════
with tab5:
    st.markdown('<div class="sec-title">Smart Wardrobe Manager</div>', unsafe_allow_html=True)
    st.markdown('<div class="sec-sub">Log your clothes — StyleSense will create outfits from what you own</div>', unsafe_allow_html=True)

    col_left, col_right = st.columns([1, 1])

    with col_left:
        st.markdown("#### ➕ Add Item")
        item_name  = st.text_input("Item Name", placeholder="e.g. White Floral Crop Top")
        item_type  = st.selectbox("Type", [c.value for c in ClothingType])
        item_color = st.text_input("Colors", placeholder="e.g. white, floral")
        item_occ   = st.multiselect("Suitable For", [o.value for o in Occasion])
        item_season= st.multiselect("Season(s)", [s.value for s in Season])
        item_price = st.number_input("Price Paid (₹)", min_value=0, value=0, step=100)
        item_adap  = st.checkbox("Is Adaptive Item")

        if st.button("Add to Wardrobe ➕"):
            if item_name.strip():
                ct = next(c for c in ClothingType if c.value == item_type)
                new_item = WardrobeItem(
                    item_id=str(id(item_name) % 10000),
                    name=item_name.strip(),
                    clothing_type=ct,
                    colors=[c.strip() for c in item_color.split(",") if c.strip()],
                    occasions=item_occ,
                    seasons=item_season,
                    price=item_price if item_price > 0 else None,
                    is_adaptive=item_adap,
                )
                st.session_state.wardrobe.append(new_item)
                st.success(f"✅ Added '{item_name}' to wardrobe!")
            else:
                st.warning("Please enter an item name.")

    with col_right:
        st.markdown(f"#### 🗂️ My Wardrobe ({len(st.session_state.wardrobe)} items)")

        if st.session_state.wardrobe:
            total_spent = sum(i.price for i in st.session_state.wardrobe if i.price)
            colors_all  = [c for i in st.session_state.wardrobe for c in i.colors]
            top_colors  = list(dict.fromkeys(colors_all))[:4]

            st.markdown(f"""
            <div class="card card-sage" style="padding:0.8rem 1rem;margin-bottom:0.8rem;">
              <span class="tag-s tag">💰 Total Spent: ₹{total_spent:,}</span>
              <span class="tag-s tag">🧺 Items: {len(st.session_state.wardrobe)}</span><br/>
              <span style="color:#9a8f87;font-size:0.8rem;">Top colors: {', '.join(top_colors)}</span>
            </div>""", unsafe_allow_html=True)

            to_remove = None
            for i, item in enumerate(st.session_state.wardrobe):
                price_str = f"₹{item.price:,}" if item.price else "—"
                adap_str  = " ♿" if item.is_adaptive else ""
                with st.expander(f"{item.name} ({item.clothing_type.value}){adap_str}"):
                    st.write(f"**Colors:** {', '.join(item.colors) if item.colors else '—'}")
                    st.write(f"**Occasions:** {', '.join(item.occasions) if item.occasions else '—'}")
                    st.write(f"**Seasons:** {', '.join(item.seasons) if item.seasons else '—'}")
                    st.write(f"**Price Paid:** {price_str}")
                    if st.button(f"🗑️ Remove", key=f"del_{i}"):
                        to_remove = i

            if to_remove is not None:
                st.session_state.wardrobe.pop(to_remove)
                st.rerun()

            if st.button("🧹 Clear All Wardrobe"):
                st.session_state.wardrobe = []
                st.success("Wardrobe cleared.")
                st.rerun()
        else:
            st.info("👈 Add items from the left panel to start building your wardrobe!")

    # Outfit suggestions from wardrobe
    if st.session_state.wardrobe:
        st.divider()
        st.markdown("#### 🪡 Outfit Ideas from Your Wardrobe")

        if st.button("✦ Suggest Outfits from My Wardrobe", use_container_width=True):
            items = st.session_state.wardrobe
            tops     = [i for i in items if i.clothing_type in (ClothingType.TOP,)]
            bottoms  = [i for i in items if i.clothing_type == ClothingType.BOTTOM]
            dresses  = [i for i in items if i.clothing_type == ClothingType.DRESS]
            footwear = [i for i in items if i.clothing_type == ClothingType.FOOTWEAR]
            accs     = [i for i in items if i.clothing_type == ClothingType.ACCESSORY]

            combos = []
            if tops and bottoms:
                top = random.choice(tops); bot = random.choice(bottoms)
                foot_str = f" + {random.choice(footwear).name}" if footwear else ""
                acc_str  = f" + {random.choice(accs).name}"    if accs     else ""
                combos.append({
                    "title": f"{top.name} + {bot.name}{foot_str}{acc_str}",
                    "tip":   f"A great {occ_sel} combo! Pair the {top.name} with {bot.name}.",
                    "add":   f"Add {skin_data.get('metals',['gold'])[0]} accessories to complete."
                })
            if dresses:
                d = random.choice(dresses)
                foot_str = f" + {random.choice(footwear).name}" if footwear else ""
                combos.append({
                    "title": f"{d.name}{foot_str}",
                    "tip":   f"Your {d.name} is perfect as a standalone outfit.",
                    "add":   "Keep accessories minimal to let the outfit speak."
                })
            if tops:
                t = random.choice(tops)
                combos.append({
                    "title": f"{t.name} — Creative Restyle",
                    "tip":   f"Style your {t.name} in a new way this season.",
                    "add":   f"Consider buying a {occ_sel}-appropriate bottom within ₹{budget_max:,}."
                })

            if combos:
                for i, combo in enumerate(combos, 1):
                    st.markdown(f"""
                    <div class="card card-gold">
                      <div class="tip-cat">Outfit Combo #{i}</div>
                      <div class="tip-title">{combo['title']}</div>
                      <div class="tip-body">💡 {combo['tip']}</div>
                      <div class="tip-body">➕ {combo['add']}</div>
                    </div>""", unsafe_allow_html=True)
            else:
                st.info("Add more items (tops, bottoms, footwear) to get outfit combinations!")

# ─────────────────────────────────────────────────────
#  FOOTER
# ─────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;padding:2rem 0 1rem;border-top:1px solid rgba(201,169,110,0.15);margin-top:2rem;">
  <span style="color:#9a8f87;font-size:0.8rem;letter-spacing:0.1em;">
    ✦ StyleDNA — Generative AI Fashion Recommendation System ✦<br/>
    Built for Future · Smarter Fashion · Discover Your Perfect Style
  </span>
</div>
""", unsafe_allow_html=True)
