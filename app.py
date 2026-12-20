import streamlit as st
from urllib.parse import quote
import base64
# Page settings
st.set_page_config(
    page_title="Amizhdham",
    page_icon="🌾",
    layout="wide"
)
# 🎨 PREMIUM UI STYLE

st.markdown(
    """
    <style>

section[data-testid="stSidebar"] {
    background: #F3F1E9;
}

section[data-testid="stSidebar"] h2 {
    color: #35643D !important;
    font-weight: 700;
}

section[data-testid="stSidebar"] hr {
    border-color: #D8D5C9;
}
    .stApp {
        background: #FAF9F4;
    }

    .block-container {
        max-width: 1100px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    h2 {
        color: #35643D !important;
        font-weight: 700 !important;
        letter-spacing: 0.3px;
    }

    h1 {
        color: #2F6B3F !important;
        font-weight: 700 !important;
    }

    div[data-baseweb="select"] > div {
        border-radius: 10px;
        border: 1px solid #D8D8CC;
        background: #FFFFFF;
    }

    .stButton > button {
        border-radius: 10px;
        border: 1px solid #35643D;
        font-weight: 600;
        min-height: 42px;
        padding: 0.4rem 1.2rem;
    }

    hr {
        margin-top: 2rem;
        margin-bottom: 2rem;
    }
/* Premium Cart Button */
div[data-testid="stPopover"] > button {
    background: #6B263D !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 10px 18px !important;
    font-weight: 600 !important;
    min-height: 45px !important;
}

    </style>
    """,
    unsafe_allow_html=True
)

# # =========================================================
# 🎨 PRODUCT SECTION + CARD STYLING
# =========================================================

st.markdown(
    """
    <style>

    /* Product image */
    .product-container img {
        display: block;
        margin-left: auto;
        margin-right: auto;
        border-radius: 15px;
    }

    /* Add to Cart button */
    .product-container div.stButton {
        display: flex;
        justify-content: center;
    }

    .product-container button {
        border-radius: 10px;
        font-weight: 600;
        padding: 0.55rem 1.2rem;
    }

    /* Product card */
    .product-card {
        max-width: 850px;
        margin: 20px auto;
        padding: 25px;
        background: #fffdf8;
        border-radius: 18px;
        border: 1px solid #eee8dc;
        box-shadow: 0 4px 18px rgba(0, 0, 0, 0.06);
    }

    </style>
    """,
    unsafe_allow_html=True
)

# PREMIUM HEADER
logo_col, menu_col, cart_col = st.columns([2, 5, 1])

with logo_col:
    st.image("images/logo.png", width=700)

with menu_col:
    st.markdown(
        """
        <div style="
            display:flex;
            justify-content:center;
            align-items:center;
            gap:22px;
            padding-top:25px;
            white-space:nowrap;
        ">
        """,
        unsafe_allow_html=True
    )

    nav_cols = st.columns(5)

    with nav_cols[0]:
        st.page_link("app.py", label="Home")

    with nav_cols[1]:
        st.page_link("pages/1_Our_Products.py", label="Our Products")

    with nav_cols[2]:
        st.page_link("pages/2_About_Us.py", label="About Us")

    with nav_cols[3]:
        st.page_link("pages/3_Why_Millets.py", label="Why Millets?")

    with nav_cols[4]:
        st.page_link("pages/4_Contact.py", label="Contact")
# Cart
if "cart" not in st.session_state:
    st.session_state.cart = []
def add_to_cart(name, pack, price):
    found = False

    for item in st.session_state.cart:
        if item["name"] == name and item["pack"] == pack:
            item["quantity"] = item.get("quantity", 1) + 1
            found = True
            break

    if not found:
        st.session_state.cart.append({
            "name": name,
            "pack": pack,
            "price": price,
            "quantity": 1
        })
   
# Cart Icon
cart_count = sum(
    item.get("quantity", 1)
    for item in st.session_state.cart
)

with cart_col:
    st.markdown("<div style='height:25px;'></div>", unsafe_allow_html=True)
    st.page_link(
        "pages/5_Cart.py",
        label=f"🛒 Cart ({cart_count})"
    )
# Header
st.markdown(
    """
    <p style="
        text-align:center;
        font-size:17px;
        color:#6B6B5E;
        margin-top:-10px;
        margin-bottom:5px;
        font-style:italic;
        letter-spacing:0.5px;
    ">
        Traditional goodness, naturally.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# 🌿 NATURE LUXURY HERO SECTION

left, right = st.columns([1.15, 1], gap="small", vertical_alignment="center")

with left:
    st.html(
        """
        <div style="padding:55px 10px 25px 10px;">
            <p style="
                color:#A17A38;
                letter-spacing:4px;
                font-size:13px;
                font-weight:bold;
            ">
                ROOTED IN TRADITION
            </p>

            <h1 style="
                color:#173F29;
                font-family:Georgia,serif;
                font-size:43px;
                line-height:1.25;
                ">
               🍯 Too Good to Stop<br>
                at One Bite.
            </h1>

            <p style="
    color:#6B705F;
    font-size:17px;
    line-height:1.8;
">
    Indulge in the richness of traditional flavours,
    the goodness of wholesome millets and the
    irresistible joy of something truly special.
</p>
        </div>
            """
)
    st.html("""
<a href="/Our_Products" target="_self" class="premium-btn">
    <span>EXPLORE OUR FINEST</span>
    <span class="gold-circle">↗</span>
</a>

<style>
.premium-btn {
    display: inline-flex;
    align-items: center;
    justify-content: space-between;
    gap: 24px;
    padding: 8px 10px 8px 24px;
    background: #173F29;
    color: #FAF9F4;
    text-decoration: none;
    border: 1px solid #A17A38;
    border-radius: 50px;
    font-family: Georgia, serif;
    font-size: 13px;
    letter-spacing: 2px;
    transition: all 0.3s ease;
}

.gold-circle {
    display: flex;
    align-items: center;
    justify-content: center;
    width: 36px;
    height: 36px;
    border-radius: 50%;
    background: #C5A15B;
    color: #173F29;
    font-size: 18px;
}

.premium-btn:hover {
    background: #A17A38;
    color: white;
    transform: translateY(-2px);
}

.premium-btn:hover .gold-circle {
    background: #FAF9F4;
}
</style>
""")
   

with right:
    st.image(
        "images/hero_millets.webp.png",
        use_container_width=True,
        width=700
    )

st.divider()

# 🌿 AMIZHDHAM BRAND EXPERIENCE

st.html("""
<div style="text-align:center; padding:40px 0 30px;">

    <p style="
        color:#A17A38;
        font-size:12px;
        letter-spacing:4px;
        font-weight:bold;
    ">
        THE AMIZHDHAM EXPERIENCE
    </p>

    <h2 style="
        color:#173F29;
        font-family:Georgia,serif;
        font-size:34px;
        font-weight:normal;
    ">
        A World of Wholesome Indulgence
    </h2>

</div>
""")

col1, col2, col3 = st.columns(3, gap="large")

with col1:
    st.html("""
    <div style="text-align:center; padding:35px 18px;">
        <p style="color:#A17A38; letter-spacing:3px; font-size:13px;">
            01 — INGREDIENTS
        </p>
        <h3 style="color:#173F29; font-family:Georgia,serif; font-size:28px; line-height:1.3;">
            The Finest Ingredients
        </h3>
        <p style="color:#6B705F; font-size:17px; line-height:1.8;">
            Goodness in Every Grain
        </p>
        <p style="color:#77796D; font-size:16px; line-height:1.8;">
            A thoughtful selection of wholesome grains and
            ingredients that make every creation special.
        </p>
    </div>
    """)

with col2:
    st.html("""
    <div style="text-align:center; padding:35px 18px;">
        <p style="color:#A17A38; letter-spacing:3px; font-size:13px;">
            02 — FLAVOUR
        </p>
        <h3 style="color:#173F29; font-family:Georgia,serif; font-size:28px; line-height:1.3;">
            Flavours to Remember
        </h3>
        <p style="color:#6B705F; font-size:17px; line-height:1.8;">
            A Delight in Every Bite
        </p>
        <p style="color:#77796D; font-size:16px; line-height:1.8;">
            From delightful ladoos to delicious mixes,
            discover flavours that make ordinary moments memorable.
        </p>
    </div>
    """)

with col3:
    st.html("""
    <div style="text-align:center; padding:35px 18px;">
        <p style="color:#A17A38; letter-spacing:3px; font-size:13px;">
            03 — MOMENTS
        </p>
        <h3 style="color:#173F29; font-family:Georgia,serif; font-size:28px; line-height:1.3;">
            Made for Every Moment
        </h3>
        <p style="color:#6B705F; font-size:17px; line-height:1.8;">
            Little Moments, Beautifully Made
        </p>
        <p style="color:#77796D; font-size:16px; line-height:1.8;">
            Thoughtfully created for everyday cravings,
            family moments and little celebrations.
        </p>
    </div>
    """)
    
st.divider()

# 🌿 AMIZHDHAM SIGNATURE COLLECTION

st.html("""
<div style="text-align:center; padding:50px 0 35px;">

    <p style="
        color:#A17A38;
        font-size:12px;
        letter-spacing:4px;
        font-weight:bold;
    ">
        THE SIGNATURE COLLECTION
    </p>

    <h2 style="
        color:#173F29;
        font-family:Georgia,serif;
        font-size:40px;
        font-weight:normal;
        line-height:1.3;
    ">
        The Art of Fine Indulgence
    </h2>

    <p style="
        color:#6B705F;
        font-size:17px;
        line-height:1.8;
        max-width:750px;
        margin:auto;
    ">
        An exquisite collection of traditional delights,
        thoughtfully made to turn every craving into
        something special.
    </p>

</div>
""")


# 🌿 SIGNATURE COLLECTION - CATEGORY CARDS


st.markdown("""
<style>
.st-key-signature_collection div[data-testid="stImage"] img {
    width: 100%;
    height: 260px;
    object-fit: cover;
    border-radius: 16px;
}

.signature-card {
    background: #FFFFFF;
    border: 1px solid #E8E1D2;
    border-radius: 16px;
    overflow: hidden;
    text-align: center;
    padding: 25px 15px;
    margin-bottom: 25px;
}

.signature-card h3 {
    color: #173F29;
    font-family: Georgia, serif;
    font-size: 23px;
    font-weight: normal;
    margin: 10px 8px;
}

.signature-card p {
    color: #6B705F;
    font-size: 14px;
    line-height: 1.7;
    min-height: 48px;
    margin: 0 15px 18px;
}

.signature-card a {
    color: #A17A38;
    text-decoration: none;
    font-size: 12px;
    letter-spacing: 2px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

with st.container(key="signature_collection"):

    # FIRST ROW
    col1, col2 = st.columns(2, gap="large")

    with col1:
        st.image("images/ladoo_collection.png", use_container_width=True)
        st.markdown("""
        <div class="signature-card">
            <h3>Traditional Ladoos</h3>
            <p>Timeless traditional sweets crafted with wholesome goodness.</p>
            <a href="/Our_Products" target="_self">DISCOVER MORE ↗</a>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.image("images/nutri_mix_collection.png", use_container_width=True)
        st.markdown("""
        <div class="signature-card">
            <h3>Wholesome Health Mixes</h3>
            <p>A delightful blend of traditional ingredients in every spoonful.</p>
            <a href="/Our_Products" target="_self">DISCOVER MORE ↗</a>
        </div>
        """, unsafe_allow_html=True)

    # SECOND ROW
    col3, col4 = st.columns(2, gap="large")

    with col3:
        st.image("images/halwa_collection.png", use_container_width=True)
        st.markdown("""
        <div class="signature-card">
            <h3>Traditional Halwas</h3>
            <p>Rich, delightful flavours made for moments of indulgence.</p>
            <a href="/Our_Products" target="_self">DISCOVER MORE ↗</a>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.image("images/anjeer_syrup_premium.png", use_container_width=True)
        st.markdown("""
        <div class="signature-card">
            <h3>Anjeer Delights</h3>
            <p>A luscious fig-inspired delight for your everyday cravings.</p>
            <a href="/Our_Products" target="_self">DISCOVER MORE ↗</a>
        </div>
        """, unsafe_allow_html=True)
        
  
# 🌿 AMIZHDHAM PREMIUM FOOTER

st.markdown("---")

st.html("""
<style>
.footer-heading {
    color: #A17A38;
    font-size: 12px;
    letter-spacing: 2px;
    font-weight: bold;
    margin-bottom: 15px;
}
.footer-text {
    color: #6B705F;
    font-size: 14px;
    line-height: 1.9;
}
.footer-bottom {
    text-align: center;
    color: #77796D;
    font-size: 12px;
    letter-spacing: 1px;
    border-top: 1px solid #D8C49A;
    margin-top: 20px;
    padding: 22px 0 5px;
}
</style>

<div style="text-align:center; padding:35px 0;">
    <p style="color:#A17A38; letter-spacing:4px; font-size:11px;">
        TRADITION IN EVERY BITE
    </p>
    <h2 style="font-family:Georgia,serif; color:#173F29;
               font-size:30px; font-weight:normal;">
        Amizhdham
    </h2>
    <p class="footer-text">Traditional goodness, naturally.</p>
</div>
""")

f1, f2, f3, f4 = st.columns(4, gap="large")

with f1:
    st.markdown("""
    <p class="footer-heading">OUR BRAND</p>
    <p class="footer-text">
        Bringing traditional flavours and wholesome goodness
        closer to your everyday moments.
    </p>
    """, unsafe_allow_html=True)

with f2:
    st.markdown("""
    <p class="footer-heading">EXPLORE</p>
    """, unsafe_allow_html=True)
    st.page_link("app.py", label="Home")
    st.page_link("pages/1_Our_Products.py", label="Our Products")
    st.page_link("pages/2_About_Us.py", label="About Us")
    st.page_link("pages/3_Why_Millets.py", label="Why Millets?")

with f3:
    st.markdown("""
    <p class="footer-heading">GET IN TOUCH</p>
    <p class="footer-text">
        Have a craving for something special?<br>
        We would love to hear from you.
    </p>
    """, unsafe_allow_html=True)

with f4:
    st.markdown("""
    <p class="footer-heading">OUR PROMISE</p>
    <p class="footer-text">
        Traditional inspiration.<br>
        Thoughtful creations.<br>
        Delightful moments.
    </p>
    """, unsafe_allow_html=True)

# CENTER WHATSAPP BUTTON
st.html("""
<div style="width:100%; display:flex; justify-content:center;
            padding:25px 0;">
    <a href="https://wa.me/919944866137" target="_blank"
       style="background:#173F29; color:#FAF9F4;
       padding:13px 35px; border:1px solid #A17A38;
       border-radius:40px; text-decoration:none;
       font-family:Georgia,serif; font-size:14px;
       letter-spacing:1px;">
       WhatsApp Us ↗
    </a>
</div>
""")

st.html("""
<div class="footer-bottom">
    © 2026 AMIZHDHAM · TRADITIONAL GOODNESS, NATURALLY.
</div>
""")
      




