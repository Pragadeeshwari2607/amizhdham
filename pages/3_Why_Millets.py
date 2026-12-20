
import streamlit as st
from urllib.parse import quote
st.set_page_config(
    page_title="Why Millets? | Amizhdham",
    page_icon="🌾",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #FAF9F4;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

h1, h2 {
    color: #35643D !important;
}
</style>
""", unsafe_allow_html=True)
# PREMIUM HEADER
st.markdown("<div style='height:20px;'></div>", unsafe_allow_html=True)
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
# WHY MILLETS HERO SECTION

st.html("""
<div style="
    background:linear-gradient(135deg,#F1EBDD,#E8DFC9);
    padding:55px 35px;
    border-radius:22px;
    text-align:center;
    margin-top:25px;
">

    <p style="color:#A17A38;font-size:13px;letter-spacing:5px;">
        DISCOVER THE GOODNESS
    </p>

    <h1 style="color:#315D3B;font-family:Georgia,serif;font-size:45px;">
        Why Millets?
    </h1>

    <p style="color:#765F43;font-family:Georgia,serif;font-size:20px;font-style:italic;">
        Small Grains. Timeless Goodness.
    </p>

    <p style="color:#625D50;font-size:17px;line-height:1.9;max-width:750px;margin:auto;">
        Millets are traditional grains that have been part
        of our food culture for generations. Naturally rich
        in nutrients and full of traditional goodness,
        they bring variety and nourishment to everyday meals.
    </p>

</div>
""")


# THE GOODNESS OF MILLETS

st.html("""
<div style="text-align:center; margin-top:65px; margin-bottom:30px;">
    <p style="color:#A17A38; letter-spacing:4px; font-size:13px; font-weight:bold;">
        NATURE'S LITTLE TREASURES
    </p>
    <h2 style="color:#315D3B; font-family:Georgia,serif; font-size:34px;">
        The Goodness of Millets
    </h2>
    <p style="color:#756B5C; font-size:16px;">
        Simple grains, meaningful goodness for everyday food.
    </p>
</div>
""")

benefit_cols = st.columns(4)

benefits = [
    ("🌾", "Fibre Rich", "Many millets provide dietary fibre as part of a balanced diet."),
    ("🌿", "Naturally Nourishing", "Millets offer nutrients that add variety to everyday meals."),
    ("🏡", "Traditional Grains", "A part of food traditions passed down through generations."),
    ("🍲", "Everyday Versatility", "Enjoy millets in porridge, dosa, upma and many more dishes.")
]

for col, benefit in zip(benefit_cols, benefits):
    with col:
        st.html(f"""
        <div style="
            background:#FFFFFF;
            padding:28px 18px;
            border-radius:18px;
            text-align:center;
            min-height:210px;
            border:1px solid #E8DFC9;
            box-shadow:0 5px 18px rgba(80,60,30,0.06);
        ">
            <div style="font-size:35px;">{benefit[0]}</div>
            <h3 style="color:#35643D; font-family:Georgia,serif; font-size:20px;">
                {benefit[1]}
            </h3>
            <p style="color:#756B5C; font-size:14px; line-height:1.7;">
                {benefit[2]}
            </p>
        </div>
        """)
        
# MEET OUR MILLETS

st.html("""
<div style="text-align:center; margin-top:70px; margin-bottom:35px;">
    <p style="color:#A17A38; letter-spacing:4px; font-size:13px; font-weight:bold;">
        ROOTED IN TRADITION
    </p>
    <h2 style="color:#315D3B; font-family:Georgia,serif; font-size:34px;">
        Meet Our Traditional Millets
    </h2>
    <p style="color:#756B5C; font-size:16px;">
        Discover the little grains behind our traditional food culture.
    </p>
</div>
""")


# MILLET CARDS

import base64

millets = [
    ("thinai.png", "Thinai", "Foxtail Millet"),
    ("karuppu_kavuni.png", "Karuppu Kavuni", "Black Rice"),
    ("ragi.png", "Ragi", "Finger Millet"),
    ("kambu.png", "Kambu", "Pearl Millet"),
    ("saamai.png", "Saamai", "Little Millet"),
    ("kuthiraivali.png", "Kuthiraivali", "Barnyard Millet")
]

for row in range(2):
    cols = st.columns(3)

    for col, millet in zip(cols, millets[row*3:(row+1)*3]):
        with col:
            with open(f"images/{millet[0]}", "rb") as file:
                image_data = base64.b64encode(file.read()).decode()

            st.html(f"""
            <div style="
                background:#FFFFFF;
                border:1px solid #E8DFC9;
                border-radius:18px;
                padding:14px;
                text-align:center;
                margin-bottom:20px;
            ">
                <img src="data:image/png;base64,{image_data}"
                     style="
                        width:100%;
                        height:190px;
                        object-fit:cover;
                        object-position:center;
                        border-radius:12px;
                        display:block;
                     ">

                <h3 style="
                    color:#35643D;
                    font-family:Georgia,serif;
                    margin:12px 0 3px;
                ">{millet[1]}</h3>

                <p style="
                    color:#A17A38;
                    font-size:14px;
                    margin:0;
                ">{millet[2]}</p>
            </div>
            """)


# WHY CHOOSE AMIZHDHAM

st.html("""
<div style="text-align:center; margin-top:70px; margin-bottom:35px;">
    <p style="color:#A17A38; letter-spacing:4px; font-size:13px; font-weight:bold;">
        THE AMIZHDHAM PROMISE
    </p>

    <h2 style="color:#315D3B; font-family:Georgia,serif; font-size:34px;">
        Why Choose Amizhdham?
    </h2>

    <p style="color:#756B5C; font-size:16px;">
        Traditional goodness, thoughtfully prepared with care.
    </p>
</div>
""")

promise_cols = st.columns(3)

promises = [
    ("🏡", "Homemade with Care", "Every product is personally prepared at home with attention and care."),
    ("🌾", "Traditional Ingredients", "Inspired by traditional grains and familiar flavours."),
    ("💚", "Made with Love", "Thoughtful preparation and care go into every product.")
]

for col, promise in zip(promise_cols, promises):
    with col:
        st.html(f"""
        <div style="
            background:#FFFFFF;
            border:1px solid #E8DFC9;
            border-radius:18px;
            padding:32px 20px;
            text-align:center;
            min-height:210px;
            box-shadow:0 5px 18px rgba(80,60,30,0.06);
        ">
            <div style="font-size:38px;">{promise[0]}</div>

            <h3 style="
                color:#35643D;
                font-family:Georgia,serif;
                font-size:21px;
            ">
                {promise[1]}
            </h3>

            <p style="
                color:#756B5C;
                font-size:14px;
                line-height:1.8;
            ">
                {promise[2]}
            </p>
        </div>
        """)


# FINAL CLOSING BANNER

st.html("""
<div style="
    background:linear-gradient(135deg,#702D43,#4B1D30);
    padding:50px 30px;
    border-radius:22px;
    text-align:center;
    margin-top:65px;
    margin-bottom:25px;
">

    <p style="
        color:#D9B978;
        font-size:13px;
        letter-spacing:4px;
        font-weight:bold;
    ">
        AMIZHDHAM
    </p>

    <h2 style="
        color:#F5E8D0;
        font-family:Georgia,serif;
        font-size:34px;
    ">
        Bring Home Traditional Goodness
    </h2>

    <p style="
        color:#F5E8D0;
        font-size:16px;
        line-height:1.8;
        max-width:650px;
        margin:auto;
    ">
        Discover the goodness of traditional grains
        and enjoy familiar flavours, thoughtfully prepared at home.
    </p>

</div>
""")

st.markdown("""
<style>
.explore-section {
    text-align: center;
    margin: 35px auto 45px auto;
}

.explore-label {
    color: #A1844A;
    font-family: Georgia, serif;
    font-size: 13px;
    letter-spacing: 3px;
    margin-bottom: 12px;
}

.explore-title {
    color: #234B32;
    font-family: Georgia, serif;
    font-size: 28px;
    margin-bottom: 22px;
}
</style>

<div class="explore-section">
    <div class="explore-label">DISCOVER AMIZHDHAM</div>
    <div class="explore-title">A Taste of Traditional Goodness</div>
</div>
""", unsafe_allow_html=True)

st.html("""
<div style="text-align:center; width:100%; margin:35px 0 45px 0;">
    <a href="/Our_Products" target="_self" class="premium-btn">
        <span>EXPLORE OUR FINEST</span>
        <span class="gold-circle">↗</span>
    </a>
</div>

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









