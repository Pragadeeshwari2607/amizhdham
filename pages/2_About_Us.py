import streamlit as st

st.set_page_config(
    page_title="About Us | Amizhdham",
    page_icon="🌾",
    layout="wide"
)

from urllib.parse import quote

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

st.divider()
if "cart" not in st.session_state:
    st.session_state.cart = []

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

# ABOUT AMIZHDHAM

st.markdown("""
<style>
.about-card {
    background: linear-gradient(135deg, #F1EBDD, #E8E1CF);
    padding: 55px 65px;
    border-radius: 22px;
    text-align: center;
    border: 1px solid #DED2B7;
    margin: 25px 0;
}
.about-label {
    color: #A17A38;
    font-size: 13px;
    letter-spacing: 5px;
    font-family: sans-serif;
    font-weight: 600;
}
.about-title {
    color: #315D3B;
    font-family: Georgia, serif;
    font-size: 43px;
    margin: 15px 0;
}
.about-subtitle {
    color: #8A7047;
    font-family: Georgia, serif;
    font-size: 19px;
    font-style: italic;
}
.about-heading {
    color: #315D3B;
    font-family: Georgia, serif;
    font-size: 30px;
    margin-top: 35px;
}
.about-text {
    color: #625D50;
    font-family: sans-serif;
    font-size: 17px;
    line-height: 2;
    max-width: 800px;
    margin: 20px auto;
}
.about-highlight {
    color: #9B7637;
    font-family: Georgia, serif;
    font-size: 20px;
    font-weight: bold;
    margin-top: 30px;
}
</style>

<div class="about-card">
    <div class="about-label">WELCOME TO AMIZHDHAM</div>
    <div class="about-title">Our Story</div>
    <div class="about-subtitle">Traditional goodness, naturally.</div>
    <div class="about-heading">A Little Story, A Lot of Love</div>
    <div class="about-text">
        Amizhdham is a homemade brand built with love,
        passion and personal care. Every product is
        personally prepared by us, inspired by traditional
        flavours and the goodness of millets.
        From selecting ingredients to preparing each product,
        we put our heart into bringing homemade goodness
        to your home.
    </div>
    <div class="about-highlight">
        Made at Home. Prepared with Care. Shared with Love.
    </div>
</div>
""", unsafe_allow_html=True)

# OUR HOMEMADE PROMISE

st.markdown(
    """
    <div style="text-align:center; padding:35px 10px 20px;">
        <div style="color:#A17A38; font-size:13px; letter-spacing:4px;">
            WHAT MAKES US SPECIAL
        </div>
        <h2 style="font-family:Georgia,serif; font-size:34px; color:#315D3B;">
            Our Homemade Promise
        </h2>
        <p style="color:#777; font-size:16px;">
            Every little detail matters to us.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style="background:#F1EBDD; padding:28px 15px;
    border-radius:18px; text-align:center; min-height:190px;">
        <div style="font-size:35px;">🌾</div>
        <h3 style="color:#315D3B;">Quality Ingredients</h3>
        <p style="color:#625D50; line-height:1.7;">
        Carefully selected ingredients for our products.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background:#F1EBDD; padding:28px 15px;
    border-radius:18px; text-align:center; min-height:190px;">
        <div style="font-size:35px;">🏡</div>
        <h3 style="color:#315D3B;">Homemade with Care</h3>
        <p style="color:#625D50; line-height:1.7;">
        Personally prepared at home with love and attention.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="background:#F1EBDD; padding:28px 15px;
    border-radius:18px; text-align:center; min-height:190px;">
        <div style="font-size:35px;">❤️</div>
        <h3 style="color:#315D3B;">Made with Love</h3>
        <p style="color:#625D50; line-height:1.7;">
        Every product reflects our passion for traditional food.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
# OUR PRODUCT CATEGORIES

st.markdown(
    """
    <div style="text-align:center; padding:45px 10px 25px;">
        <div style="color:#A17A38; font-size:13px; letter-spacing:4px;">
            A TASTE OF TRADITION
        </div>
        <h2 style="font-family:Georgia,serif; font-size:34px; color:#315D3B;">
            Explore Our Collections
        </h2>
        <p style="color:#777; font-size:16px;">
            Discover homemade goodness in every bite.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style="background:#F1EBDD; padding:30px;
    border-radius:18px; text-align:center; margin-bottom:20px;">
        <div style="font-size:42px;">🍡</div>
        <h3 style="color:#315D3B;">Traditional Millet Ladoos</h3>
        <p style="color:#625D50;">Delicious traditional sweets made with the goodness of millets.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="background:#F1EBDD; padding:30px;
    border-radius:18px; text-align:center; margin-bottom:20px;">
        <div style="font-size:42px;">🥣</div>
        <h3 style="color:#315D3B;">Nutritious Health Mixes</h3>
        <p style="color:#625D50;">Traditional mixes crafted for everyday nourishment.</p>
    </div>
    """, unsafe_allow_html=True)

col3, col4 = st.columns(2)

with col3:
    st.markdown("""
    <div style="background:#F1EBDD; padding:30px;
    border-radius:18px; text-align:center; margin-bottom:20px;">
        <div style="font-size:42px;">🍮</div>
        <h3 style="color:#315D3B;">Homemade Halwas</h3>
        <p style="color:#625D50;">Traditional sweetness prepared with care.</p>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div style="background:#F1EBDD; padding:30px;
    border-radius:18px; text-align:center; margin-bottom:20px;">
        <div style="font-size:42px;">🌰</div>
        <h3 style="color:#315D3B;">Anjeer Specials</h3>
        <p style="color:#625D50;">A delightful collection of anjeer treats.</p>
    </div>
    """, unsafe_allow_html=True)

# OUR BRAND PHILOSOPHY

st.markdown(
    """
    <div style="text-align:center; padding:45px 10px 25px;">
        <div style="color:#A17A38; font-size:13px; letter-spacing:4px;">
            WHAT WE BELIEVE
        </div>
        <h2 style="font-family:Georgia,serif; font-size:34px; color:#315D3B;">
            Our Brand Philosophy
        </h2>
        <p style="color:#777; font-size:16px;">
            Rooted in tradition. Made with passion.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style="text-align:center; padding:25px 12px;">
        <div style="font-size:36px;">🌿</div>
        <h3 style="color:#315D3B;">Traditional Roots</h3>
        <p style="color:#625D50; line-height:1.8;">
        Celebrating the goodness of traditional foods and flavours.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="text-align:center; padding:25px 12px;">
        <div style="font-size:36px;">🏡</div>
        <h3 style="color:#315D3B;">Homemade Goodness</h3>
        <p style="color:#625D50; line-height:1.8;">
        Personally prepared at home with attention and care.
        </p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="text-align:center; padding:25px 12px;">
        <div style="font-size:36px;">✨</div>
        <h3 style="color:#315D3B;">Quality & Care</h3>
        <p style="color:#625D50; line-height:1.8;">
        Giving importance to every ingredient and every preparation.
        </p>
    </div>
    """, unsafe_allow_html=True)

# CLOSING BANNER

st.markdown(
    """
    <div style="
        background:linear-gradient(135deg,#702D43,#4B1D30);
        padding:45px 20px;
        border-radius:20px;
        text-align:center;
        margin-top:30px;
    ">
        <p style="color:#E7D4A7; letter-spacing:4px; font-size:12px;">
            AMIZHDHAM
        </p>
        <div style="
    color:#F5E8D0 !important;
    font-family:Georgia,serif;
    font-size:32px;
    font-weight:bold;
    line-height:1.5;
">
    Bringing Traditional Goodness<br>
    to Every Home
</div>
        <p style="color:#F1EBDD; font-style:italic;">
            Traditional goodness, naturally.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)
