import streamlit as st
from urllib.parse import quote

st.set_page_config(
    page_title="My Cart | Amizhdham",
    page_icon="🛒",
    layout="wide"
)

# ---------------- CART SETUP ----------------
if "cart" not in st.session_state:
    st.session_state.cart = []

# ---------------- PREMIUM DESIGN ----------------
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

/* HEADINGS */
h1, h2, h3 {
    color: #173F29 !important;
    font-family: Georgia, serif !important;
}

/* DIVIDERS */
hr {
    border-color: #E5DDCA !important;
}

/* CARDS */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #E5DDCA !important;
    border-radius: 18px !important;
    padding: 16px !important;
    box-shadow: 0 5px 18px rgba(23,63,41,0.05);
}

/* PRODUCT IMAGE */
div[data-testid="stImage"] img {
    border-radius: 14px;
    object-fit: contain;
}

/* CAPTIONS */
[data-testid="stCaptionContainer"] {
    color: #77736A !important;
}

/* BUTTONS */
.stButton > button {
    background: #FAF9F4 !important;
    color: #173F29 !important;
    border: 1px solid #C5A15B !important;
    border-radius: 25px !important;
    font-weight: 600 !important;
}

.stButton > button:hover {
    background: #173F29 !important;
    color: white !important;
}

/* WHATSAPP */
.stLinkButton > a {
    background: #173F29 !important;
    color: white !important;
    border: 1px solid #A17A38 !important;
    border-radius: 35px !important;
    padding: 13px 18px !important;
    font-family: Georgia, serif !important;
    font-weight: 600 !important;
}

.stLinkButton > a:hover {
    background: #A17A38 !important;
    color: white !important;
}

/* SUMMARY TEXT */
.summary-total {
    display: flex;
    justify-content: space-between;
    color: #173F29;
    font-family: Georgia, serif;
    font-size: 21px;
    font-weight: bold;
    padding: 12px 0;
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



# ---------------- CART HEADING ----------------
st.html("""
<div style="
    text-align:center;
    padding:8px 0 18px 0;
">
<h1 style="
    color:#173F29;
    font-family:Georgia,serif;
    font-size:38px;
    margin:0 0 6px 0;
">
🛒 Your Shopping Cart
</h1>

<p style="
    color:#76583A;
    font-family:Georgia,serif;
    font-size:18px;
    font-style:italic;
    margin:0;
">
Goodness you love, now in your cart!
</p>

<p style="
    color:#C5A15B;
    font-size:19px;
    margin:5px 0 0 0;
">
━━━━━━ ❧ ━━━━━━
</p>
</div>
""")


# ---------------- EMPTY CART ----------------
if not st.session_state.cart:

    st.html("""
    <div style="
        background:#FFFFFF;
        border:1px solid #E5DDCA;
        border-radius:20px;
        padding:35px 20px;
        text-align:center;
        box-shadow:0 5px 18px rgba(23,63,41,0.05);
        margin:5px 0 18px 0;
    ">
        <div style="font-size:46px;">🛍️</div>
        <h2 style="
            color:#173F29;
            font-family:Georgia,serif;
            font-size:26px;
            margin:10px 0;
        ">
            Your cart is waiting for something special!
        </h2>
        <p style="
            color:#77736A;
            font-size:15px;
            margin:0;
        ">
            Explore our traditional favourites and add something wholesome.
        </p>
    </div>
    """)

    left, center, right = st.columns([2, 1, 2])

    with center:
        st.page_link(
            "pages/1_Our_Products.py",
            label="← Continue Shopping"
        )
    

# ---------------- CART ITEMS ----------------
else:

    left_col, right_col = st.columns(
        [2.2, 1],
        gap="large"
    )

    with left_col:

        st.subheader("Shopping Bag")
        st.caption(f"{cart_count} item(s) in your shopping bag")

        for index, item in enumerate(st.session_state.cart):

            quantity = item.get("quantity", 1)
            subtotal = item["price"] * quantity

            with st.container(border=True):

                image_col, details_col = st.columns(
                    [1, 3],
                    gap="medium"
                )

                with image_col:
                    if item.get("image"):
                        st.image(item["image"], width=150)
                    else:
                        st.write("🌾")

                with details_col:

                    st.markdown(f"### {item['name']}")
                    st.caption(f"Pack Size: {item['pack']}")
                    st.markdown(
                        f"""
                        <p style="
                            color:#173F29;
                            font-family:Arial,sans-serif;
                            font-size:24px;
                            font-weight:700;
                            margin:8px 0;
                        ">
                            ₹{item['price']}
                        </p>
                        """,
                        unsafe_allow_html=True
                    )

                    minus_col, count_col, plus_col, remove_col = st.columns(
                        [0.7, 0.8, 0.7, 1.8]
                    )

                    with minus_col:
                        if st.button("−", key=f"minus_{index}"):
                            item["quantity"] = max(1, quantity - 1)
                            st.rerun()

                    with count_col:
                        st.markdown(
                            f"<p style='text-align:center;padding-top:7px;color:#173F29;font-weight:bold;'>{quantity}</p>",
                            unsafe_allow_html=True
                        )

                    with plus_col:
                        if st.button("+", key=f"plus_{index}"):
                            item["quantity"] = quantity + 1
                            st.rerun()

                    with remove_col:
                        if st.button("🗑️ Remove", key=f"remove_{index}"):
                            st.session_state.cart.pop(index)
                            st.rerun()

                    st.markdown(
                        f"""
                        <p style="
                            color:#173F29;
                            font-family: Georgia, serif;
                            font-size:26px;
                            font-weight: bold;
                            letter-spacing: 0.5px;
                            margin-top:10px;">
                            Item Total: ₹{subtotal}
                        </p>
                        """,
                        unsafe_allow_html=True
                    )


    # ---------------- ORDER SUMMARY ----------------
    with right_col:

        st.subheader("Order Summary")

        total_items = sum(
            item.get("quantity", 1)
            for item in st.session_state.cart
        )

        total = sum(
            item["price"] * item.get("quantity", 1)
            for item in st.session_state.cart
        )

        with st.container(border=True):

            st.html("""
            <div style="
                background:#173F29;
                color:white;
                font-family:Georgia,serif;
                font-size:23px;
                font-weight:bold;
                text-align:center;
                padding:13px;
                border-radius:12px;
                margin-bottom:15px;
            ">
                🌿 Order Summary
            </div>
            """)

            st.write(f"Total Items: {total_items}")
            st.divider()

            st.markdown(
                f"""
                <div style="
                    display:flex;
                    justify-content:space-between;
                    align-items:center;
                    margin:12px 0;
                    font-family:Arial,sans-serif;
                    color:#234B32;
                    font-size:17px;
                    font-weight:600;
                ">
                    <span>Subtotal</span>
                    <span>₹{total:,}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.write("Delivery Charges: Confirmed after order")
            st.divider()

            st.html(f"""
            <div class="summary-total">
                <span>Total Amount</span>
                <span>₹{total}</span>
            </div>

            <div style="
                background:#F0F0DE;
                border-radius:12px;
                padding:13px;
                text-align:center;
                color:#173F29;
                font-family:Georgia,serif;
                margin:8px 0 15px 0;
            ">
                🌿 100% Natural. Always. ♡
            </div>
            """)

            order_lines = [
                "Hello Amizhdham! I would like to place an order:",
                ""
            ]

            for item in st.session_state.cart:
                qty = item.get("quantity", 1)
                order_lines.append(
                    f"{item['name']} - {item['pack']} x {qty} = ₹{item['price'] * qty}"
                )

            order_lines.extend([
                "",
                f"Total: ₹{total}",
                "",
                "Please confirm my order."
            ])

            message = quote("\n".join(order_lines))

            whatsapp_url = (
                "https://wa.me/919944866137?text=" + message
            )

            st.link_button(
                "💬 Order on WhatsApp",
                whatsapp_url,
                use_container_width=True
            )

        st.write("")

        st.page_link(
            "pages/1_Our_Products.py",
            label="← Continue Shopping"
        )


# ---------------- BRAND FOOTER ----------------
st.divider()

st.html("""
<div style="
    display:flex;
    justify-content:space-around;
    align-items:center;
    flex-wrap:wrap;
    gap:16px;
    background:#FBF7EC;
    border:1px solid #E5DDCA;
    border-radius:18px;
    padding:18px 12px;
    color:#173F29;
    font-family:Georgia,serif;
    text-align:center;
">
    <div>🌿 Pure & Natural<br>Millets</div>
    <div>🛡️ Trusted Quality</div>
    <div>🚚 Fast & Reliable<br>Delivery</div>
    <div>♡ Traditional Goodness,<br>Naturally</div>
</div>
""")
