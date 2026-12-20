import streamlit as st
from urllib.parse import quote
from PIL import Image
st.set_page_config(
    page_title="Our Products | Amizhdham",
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

.stButton > button {
    border-radius: 10px;
    border: 1px solid #35643D;
    font-weight: 600;
    min-height: 42px;
}

/* Premium Category Navigation */
div[role="radiogroup"] {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 10px;
}

div[role="radiogroup"] label {
    background: #FFFFFF;
    border: 1px solid #35643D;
    border-radius: 30px;
    padding: 8px 18px;
    color: #35643D;
    transition: all 0.2s ease;
}

div[role="radiogroup"] label:has(input:checked) {
    background: #35643D;
    color: #FFFFFF;
    border-color: #35643D;
}

div[role="radiogroup"] label p {
    font-weight: 600;
    font-size: 14px;
}

/* Premium Product Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #E5E0D2 !important;
    border-radius: 18px;
    padding: 18px;
    box-shadow: 0 5px 18px rgba(35, 60, 40, 0.06);
    box-sizing: border-box;
}

div[data-testid="stVerticalBlockBorderWrapper"] div[data-testid="stImage"] {
    width: 100% !important;
    height: 240px !important;
    min-height: 240px !important;
    display: flex !important;
    justify-content: center !important;
    align-items: center !important;
    text-align: center !important;
    overflow: hidden !important;
}

div[data-testid="stVerticalBlockBorderWrapper"] div[data-testid="stImage"] img {
    display: block !important;
    width: 260px !important;
    max-width: 100% !important;
    height: 220px !important;
    object-fit: contain !important;
    object-position: center !important;
    margin: 0 auto !important;
    border-radius: 14px;
}


/* Premium product headings */
.product-title {
    text-align: center;
    color: #234B32;
    font-family: Georgia, serif;
    font-size: 23px;
    font-weight: 600;
    margin-top: 12px;
}

.product-category {
    text-align: center;
    color: #A1844A;
    font-size: 13px;
    letter-spacing: 1px;
    margin-bottom: 15px;
}
</style>
""", unsafe_allow_html=True)
 
def prepare_product_image(image_path):
    img = Image.open(image_path).convert("RGBA")

    img.thumbnail((560, 460), Image.Resampling.LANCZOS)

    canvas = Image.new("RGBA", (600, 500), (255, 255, 255, 0))

    x = (600 - img.width) // 2
    y = (500 - img.height) // 2

    canvas.alpha_composite(img, (x, y))

    return canvas

if "cart" not in st.session_state:
    st.session_state.cart = []

def add_to_cart(name, pack, price, image=None):
    found = False

    for item in st.session_state.cart:
        if item["name"] == name and item["pack"] == pack:
            item["quantity"] = item.get("quantity", 1) + 1
            item["image"] = image
            found = True
            break

    if not found:
        st.session_state.cart.append({
            "name": name,
            "pack": pack,
            "price": price,
            "quantity": 1,
            "image": image
        })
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
st.divider()


# ---------------- ALL PRODUCTS & CATEGORIES ----------------

products = [

    # Ladoos
    {
        "key": "thinai",
        "name": "Thinai Ladoo",
        "category": "Ladoos",
        "image": "images/Thinai Ladoo.png",
        "packs": ["250 g — ₹180", "500 g — ₹350", "1 kg — ₹650"]
    },
    {
        "key": "karuppu",
        "name": "Karuppu Kavuni Ladoo",
        "category": "Ladoos",
        "image": "images/Karuppu Kavuni Ladoo.png",
        "packs": ["250 g — ₹180", "500 g — ₹350", "1 kg — ₹650"]
    },
    {
        "key": "ragi",
        "name": "Ragi Ladoo",
        "category": "Ladoos",
        "image": "images/Ragi Ladoo.png",
        "packs": ["250 g — ₹180", "500 g — ₹350", "1 kg — ₹650"]
    },
    {
        "key": "ellu",
        "name": "Ellu Ladoo",
        "category": "Ladoos",
        "image": "images/Ellu Ladoo.png",
        "packs": ["250 g — ₹180", "500 g — ₹350", "1 kg — ₹650"]
    },
    {
        "key": "kambu",
        "name": "Kambu Ladoo",
        "category": "Ladoos",
        "image": "images/Kambu Ladoo.png",
        "packs": ["250 g — ₹180", "500 g — ₹350", "1 kg — ₹650"]
    },
    {
        "key": "peanut",
        "name": "Peanut Ladoo",
        "category": "Ladoos",
        "image": "images/Peanut Ladoo.png",
        "packs": ["250 g — ₹180", "500 g — ₹350", "1 kg — ₹650"]
    },
    {
        "key": "ulundhu",
        "name": "Ulundhu Ladoo",
        "category": "Ladoos",
        "image": "images/Ulundhu Ladoo.png",
        "packs": ["250 g — ₹180", "500 g — ₹350", "1 kg — ₹650"]
    },

    # Nutri Mixes
    {
        "key": "abc",
        "name": "ABC Malt",
        "category": "Nutri Mixes",
        "image": "images/ABC Malt.png",
        "packs": ["100 g — ₹150", "250 g — ₹350", "500 g — ₹650"]
    },
    {
        "key": "rosemilk",
        "name": "Rosemilk Nutrimix",
        "category": "Nutri Mixes",
        "image": "images/Rosemilk Nutrimix.png",
        "packs": ["100 g — ₹150", "250 g — ₹350", "500 g — ₹650"]
    },
    {
        "key": "paruthi",
        "name": "Paruthi Paal Mix",
        "category": "Nutri Mixes",
        "image": "images/Paruthi Paal Mix.png",
        "packs": ["100 g — ₹150", "250 g — ₹350", "500 g — ₹650"]
    },
    {
        "key": "moringa",
        "name": "Moringa Mix",
        "category": "Nutri Mixes",
        "image": "images/Moringa Mix.png",
        "packs": ["100 g — ₹180", "250 g — ₹420", "500 g — ₹750"]
    },

    # Halwas
    {
        "key": "carrot",
        "name": "Carrot Halwa",
        "category": "Halwas",
        "image": "images/Carrot Halwa.png",
        "packs": ["250 g — ₹150", "500 g — ₹300", "1 kg — ₹599"]
    },
    {
        "key": "beetroot",
        "name": "Beetroot Halwa",
        "category": "Halwas",
        "image": "images/Beetroot Halwa.png",
        "packs": ["250 g — ₹150", "500 g — ₹290", "1 kg — ₹579"]
    },

    # Anjeer Delights
    {
        "key": "anjeer_bar",
        "name": "Anjeer Bar",
        "category": "Anjeer Delights",
        "image": "images/Anjeer Bar.png",
        "packs": ["100 g — ₹250", "250 g — ₹550", "500 g — ₹999"]
    },
    {
        "key": "anjeer_syrup",
        "name": "Anjeer Syrup",
        "category": "Anjeer Delights",
        "image": "images/Anjeer Syrup.png",
        "packs": ["250 ml — ₹180", "500 ml — ₹320", "1 L — ₹599"]
    }
]

# ---------------- CATEGORY NAVIGATION ----------------

st.markdown(
    "<h2 style='text-align:center;'>Explore Our Products</h2>",
    unsafe_allow_html=True
)

st.markdown("### Browse Categories")

selected_category = st.radio(
    "Categories",
    [
        "All Products",
        "Ladoos",
        "Nutri Mixes",
        "Halwas",
        "Anjeer Delights"
    ],
    horizontal=True,
    label_visibility="collapsed",
    key="category_filter"
)

st.divider()

# ---------------- FILTER PRODUCTS ----------------

if selected_category == "All Products":
    displayed_products = products
else:
    displayed_products = [
        product for product in products
        if product["category"] == selected_category
    ]

st.caption(f"Showing {len(displayed_products)} products")


# ---------------- PREMIUM PRODUCT CARDS ----------------

for row_start in range(0, len(displayed_products), 2):

    cols = st.columns(2, gap="large")

    for i, col in enumerate(cols):

        index = row_start + i

        if index >= len(displayed_products):
            break

        product = displayed_products[index]

        
        with col:
            with st.container(border=True):

                st.image(
    prepare_product_image(product["image"]),
    use_container_width=True
)

                st.markdown(
                    f"""
                    <div style="
                        text-align:center;
                        height:65px;
                        display:flex;
                        align-items:center;
                        justify-content:center;
                    ">
                        <h3 style="
                            color:#234B32;
                            font-family:Georgia,serif;
                            font-size:22px;
                            margin:5px 0;
                        ">{product['name']}</h3>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.markdown(
                    f"""
                    <p style="
                        text-align:center;
                        color:#A1844A;
                        font-size:13px;
                        letter-spacing:1px;
                        margin:0 0 15px 0;
                    ">{product['category']}</p>
                    """,
                    unsafe_allow_html=True
                )

                pack = st.selectbox(
                    "Choose Pack Size",
                    product["packs"],
                    key=f"pack_{product['key']}"
                )

                price = int(pack.split("₹")[1])
                pack_size = pack.split(" — ")[0]

                st.markdown(
                    f"""
                    <div style="
                        text-align:center;
                        background:#F7F5EC;
                        border:1px solid #E8E1CE;
                        border-radius:12px;
                        padding:10px;
                        margin:12px 0;
                    ">
                        <div style="
                            color:#A1844A;
                            font-size:11px;
                            letter-spacing:2px;
                            font-weight:600;
                        ">PRICE</div>
                        <div style="
                            color:#234B32;
                            font-family:Arial,sans-serif;
                            font-size:26px;
                            font-weight:700;
                            margin-top:3px;
                        ">₹ {price:,}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                if st.button(
                    "Add to Cart  🛒",
                    key=f"add_{product['key']}",
                    use_container_width=True
                ):

                    add_to_cart(
                        product["name"],
                        pack_size,
                        price,
                        product["image"]
                    )

                    st.success(
                        f"{product['name']} added to cart!"
                    )

                    st.rerun()


st.divider()
