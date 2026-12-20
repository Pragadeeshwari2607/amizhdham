import streamlit as st
from urllib.parse import quote
st.set_page_config(
    page_title="Contact Us | Amizhdham",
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
        st.write("Contact")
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
    
# WHATSAPP CONTACT SECTION

st.html("""
<div style="
    background:#FFFFFF;
    border:1px solid #E8DFC9;
    border-radius:20px;
    padding:35px 25px;
    text-align:center;
    margin-top:30px;
">
    <div style="font-size:38px;">💬</div>

    <h2 style="
        color:#35643D;
        font-family:Georgia,serif;
        margin-bottom:10px;
    ">
        Connect With Us
    </h2>

    <p style="
        color:#756B5B;
        font-size:16px;
        line-height:1.8;
    ">
        Have questions about our products?
        Message us on WhatsApp. We'd love to hear from you!
    </p>

    <p style="
        color:#35643D;
        font-size:20px;
        font-weight:bold;
        margin-top:18px;
    ">
        +91 99448 66137
    </p>
</div>
""")

st.markdown(
    """
    <div style="text-align:center; margin-top:18px;">
        <a href="https://wa.me/919944866137?text=Vanakkam%20Amizhdham!%20I%20have%20a%20question."
           target="_blank"
           style="
               background:#35643D;
               color:white;
               padding:13px 30px;
               border-radius:30px;
               text-decoration:none;
               font-weight:bold;
               display:inline-block;
           ">
            <img src="https://upload.wikimedia.org/wikipedia/commons/6/6b/WhatsApp.svg"
     width="20"
     style="vertical-align:middle; margin-right:8px;">
    Chat With Us on WhatsApp
        </a>
    </div>
    """,
    unsafe_allow_html=True
)


# BUSINESS INFORMATION SECTION

st.html("""
<div style="text-align:center; margin-top:55px; margin-bottom:25px;">
    <p style="
        color:#A17A38;
        font-size:13px;
        letter-spacing:4px;
        font-weight:bold;
    ">
        A LITTLE ABOUT US
    </p>

    <h2 style="
        color:#35643D;
        font-family:Georgia,serif;
        font-size:32px;
    ">
        Business Information
    </h2>
</div>

<div style="
    display:grid;
    grid-template-columns:repeat(3,1fr);
    gap:18px;
">
    <div style="
        background:#FFFFFF;
        border:1px solid #E8DFC9;
        border-radius:18px;
        padding:25px 15px;
        text-align:center;
    ">
        <div style="font-size:32px;">🌾</div>
        <h3 style="color:#35643D;">Our Brand</h3>
        <p style="color:#756B5B;">Amizhdham</p>
    </div>

    <div style="
        background:#FFFFFF;
        border:1px solid #E8DFC9;
        border-radius:18px;
        padding:25px 15px;
        text-align:center;
    ">
        <div style="font-size:32px;">🛍️</div>
        <h3 style="color:#35643D;">What We Offer</h3>
        <p style="color:#756B5B;">Traditional Millet Foods</p>
    </div>

    <div style="
        background:#FFFFFF;
        border:1px solid #E8DFC9;
        border-radius:18px;
        padding:25px 15px;
        text-align:center;
    ">
        <div style="font-size:32px;">💬</div>
        <h3 style="color:#35643D;">Customer Support</h3>
        <p style="color:#756B5B;">WhatsApp Enquiries</p>
    </div>
</div>
""")


# CONTACT CLOSING BANNER

st.html("""
<div style="
    background:linear-gradient(135deg,#702D43,#4B1D30);
    padding:45px 25px;
    border-radius:22px;
    text-align:center;
    margin-top:55px;
">
    <p style="
        color:#D9BC82;
        font-size:13px;
        letter-spacing:4px;
        font-weight:bold;
    ">
        AMIZHDHAM
    </p>

    <h2 style="
        color:#FFF8E9;
        font-family:Georgia,serif;
        font-size:34px;
        margin:12px 0;
    ">
        Thank You for Choosing Amizhdham
    </h2>

    <p style="
        color:#F1E4D0;
        font-family:Georgia,serif;
        font-size:18px;
        font-style:italic;
    ">
        Traditional goodness, naturally.
    </p>

    <p style="
        color:#E8D9C5;
        font-size:15px;
        margin-top:18px;
    ">
        Every little grain carries a story of tradition and care.
    </p>
</div>
""")

