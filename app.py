import nest_asyncio
nest_asyncio.apply()

import streamlit as st
from agent import agent

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Haveeli | Fine Dining",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==========================================
# 2. SESSION STATE
# ==========================================

defaults = {
    "messages": [],
    "message_history": [],
    "page": "Home",
    "quick_prompt": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


def navigate(page):
    st.session_state.page = page


def ask_ai(prompt):
    st.session_state.quick_prompt = prompt
    st.session_state.page = "AI Assistant"


# ==========================================
# 3. CUSTOM CSS
# ==========================================

st.html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=Playfair+Display:wght@400;500;600;700&display=swap');

:root {
    --gold: #C9A45C;
    --gold-light: #E8CE9A;
    --cream: #F5EFE4;
    --muted: #D0D0C5;
    --emerald: #102C25;
    --emerald-dark: #081B17;
    --line: rgba(201,164,92,0.30);
}

/* ==========================================
   GLOBAL BACKGROUND
========================================== */

.stApp {
    background:
        linear-gradient(
            110deg,
            rgba(5,20,16,0.91),
            rgba(10,39,31,0.84),
            rgba(5,20,16,0.91)
        ),
        url("https://images.unsplash.com/photo-1414235077428-338989a2e8c0?auto=format&fit=crop&w=2400&q=90");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
    background-repeat: no-repeat;

    color: var(--cream);
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

.block-container {
    max-width: 1420px;
    padding-top: 0.5rem;
    padding-bottom: 3rem;
}

/* ==========================================
   TYPOGRAPHY
========================================== */

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: var(--cream) !important;
    font-weight: 500 !important;
}

h1 {
    font-size: clamp(32px, 4vw, 48px) !important;
}

h2 {
    font-size: 31px !important;
}

h3 {
    font-size: 22px !important;
}

p, label, .stMarkdown {
    color: var(--muted);
}

hr {
    border-color: var(--line);
    margin-top: 30px;
    margin-bottom: 30px;
}

/* ==========================================
   NAVBAR
========================================== */

.navbar-line {
    height: 1px;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(201,164,92,0.65),
        transparent
    );
    margin: 8px 0 15px 0;
}

.nav-logo {
    display: flex;
    align-items: center;
    min-height: 54px;
    gap: 10px;
}

.logo-symbol {
    font-family: 'Playfair Display', serif;
    font-size: 37px;
    color: var(--gold-light);
    line-height: 1;
}

.logo-main {
    color: var(--gold-light);
    font-family: 'Playfair Display', serif;
    font-size: 19px;
    font-weight: 600;
    letter-spacing: 2px;
    line-height: 1.1;
}

.logo-sub {
    color: #E8DED0;
    font-size: 9px;
    letter-spacing: 4px;
    margin-top: 4px;
}

[class*="st-key-nav_"] .stButton > button {
    background: transparent !important;
    border: none !important;
    border-radius: 0 !important;
    box-shadow: none !important;
    color: #F4EBDD !important;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 1.2px;
    min-height: 49px;
    padding: 0 3px;
    transition: color 0.3s ease;
}

[class*="st-key-nav_"] .stButton > button:hover {
    color: var(--gold-light) !important;
    background: transparent !important;
}

[class*="st-key-nav_"] .stButton > button:focus:not(:active) {
    color: var(--gold-light) !important;
    box-shadow: none !important;
}

/* Assistant CTA */

.st-key-nav_assistant .stButton > button {
    background: linear-gradient(
        135deg,
        #E6C98E,
        #C29A50
    ) !important;
    color: #10251E !important;
    border: 1px solid #D7B775 !important;
    border-radius: 2px !important;
    min-height: 46px;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.7px;
    padding: 0 10px;
    box-shadow: 0 5px 18px rgba(201,164,92,0.18);
    transition: all 0.3s ease;
}

.st-key-nav_assistant .stButton > button:hover {
    background: #F3DDAE !important;
    color: #10251E !important;
    transform: translateY(-2px);
    box-shadow: 0 7px 24px rgba(201,164,92,0.35);
}

.navbar-caption {
    color: #AFA391;
    font-size: 8px;
    letter-spacing: 3px;
}

/* ==========================================
   GENERAL BUTTONS
========================================== */

.stButton > button {
    background: rgba(8,29,23,0.88);
    color: var(--gold-light) !important;
    border: 1px solid rgba(201,164,92,0.42);
    border-radius: 2px;
    min-height: 44px;
    font-family: 'DM Sans', sans-serif;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 1px;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    background: var(--gold);
    color: #10251E !important;
    border-color: var(--gold);
    transform: translateY(-2px);
}

.stButton > button[kind="primary"] {
    background: linear-gradient(
        135deg,
        #E6C98E,
        #C29A50
    );
    color: #10251E !important;
    border: 1px solid #D7B775;
    border-radius: 2px;
    font-weight: 700;
}

.stButton > button[kind="primary"]:hover {
    background: #F3DDAE;
    color: #10251E !important;
}

/* ==========================================
   HERO SECTION
========================================== */

.hero-section {
    position: relative;
    min-height: 550px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
    padding: 75px 25px;
    margin-top: 20px;
    margin-bottom: 30px;
    overflow: hidden;

    background:
        linear-gradient(
            rgba(5,25,19,0.48),
            rgba(5,25,19,0.68)
        );

    border: 1px solid rgba(201,164,92,0.40);
    box-shadow: 0 20px 65px rgba(0,0,0,0.30);
}

.hero-section:before {
    content: "";
    position: absolute;
    inset: 10px;
    border: 1px solid rgba(245,239,228,0.12);
    pointer-events: none;
}

.hero-eyebrow {
    color: var(--gold-light);
    font-size: 10px;
    font-weight: 600;
    letter-spacing: 6px;
    margin-bottom: 25px;
}

.hero-title {
    font-family: 'Playfair Display', serif;
    color: #FFF9ED;
    font-size: clamp(54px, 7vw, 91px);
    font-weight: 400;
    line-height: 1.08;
    text-shadow: 0 5px 30px rgba(0,0,0,0.7);
}

.hero-divider {
    width: 65px;
    height: 1px;
    background: var(--gold);
    margin: 28px auto;
}

.hero-description {
    color: #E7DED1;
    font-size: 14px;
    font-weight: 300;
    letter-spacing: 1.5px;
    line-height: 2;
    max-width: 620px;
    margin: auto;
}

.hero-bottom {
    color: var(--gold-light);
    font-size: 9px;
    letter-spacing: 4px;
    margin-top: 30px;
}

/* ==========================================
   SECTION HEADINGS
========================================== */

.section-heading {
    text-align: center;
    padding: 28px 0 12px;
}

.section-eyebrow {
    color: var(--gold);
    font-size: 9px;
    font-weight: 600;
    letter-spacing: 5px;
    text-align: center;
    margin-bottom: 12px;
}

.section-title {
    font-family: 'Playfair Display', serif;
    color: #F5EFE4;
    font-size: clamp(27px, 3vw, 37px);
    text-align: center;
    font-weight: 400;
}

.section-description {
    text-align: center;
    color: #D0D0C5;
    font-size: 13px;
    letter-spacing: 0.5px;
}

/* ==========================================
   CONTENT CARDS
========================================== */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(
        145deg,
        rgba(16,48,38,0.95),
        rgba(7,25,20,0.96)
    );
    border: 1px solid rgba(201,164,92,0.25);
    border-radius: 3px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.25);
    transition: border-color 0.3s ease;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: rgba(201,164,92,0.55);
}

/* ==========================================
   INPUTS
========================================== */

.stTextInput input,
.stTextArea textarea,
.stChatInput textarea {
    background: rgba(8,29,23,0.96) !important;
    color: var(--cream) !important;
    border: 1px solid rgba(201,164,92,0.38) !important;
    border-radius: 2px !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 1px var(--gold) !important;
}

.stSelectbox div[data-baseweb="select"] {
    background: rgba(8,29,23,0.96);
}

/* ==========================================
   CHAT
========================================== */

[data-testid="stChatMessage"] {
    background: rgba(8,29,23,0.95);
    border: 1px solid rgba(201,164,92,0.24);
    border-radius: 5px;
}

[data-testid="stChatInput"] {
    border-color: var(--gold) !important;
}

/* ==========================================
   FOOTER
========================================== */

.footer-line {
    height: 1px;
    background: linear-gradient(
        90deg,
        transparent,
        rgba(201,164,92,0.65),
        transparent
    );
    margin: 35px 0 30px;
}

.footer-brand {
    font-family: 'Playfair Display', serif;
    color: var(--gold-light);
    text-align: center;
    letter-spacing: 5px;
    font-size: 26px;
}

.footer-text {
    color: #BEB3A2;
    text-align: center;
    letter-spacing: 3px;
    font-size: 9px;
    margin-top: 10px;
}

/* ==========================================
   MOBILE
========================================== */

@media (max-width: 768px) {

    .logo-symbol {
        font-size: 26px;
    }

    .logo-main {
        font-size: 14px;
        letter-spacing: 1px;
    }

    .logo-sub {
        font-size: 8px;
        letter-spacing: 2px;
    }

    [class*="st-key-nav_"] .stButton > button {
        font-size: 8px;
        letter-spacing: 0;
        padding: 0 1px;
    }

    .st-key-nav_assistant .stButton > button {
        font-size: 8px;
        padding: 0 4px;
    }

    .hero-section {
        min-height: 400px;
        padding: 40px 15px;
    }

    .hero-title {
        font-size: 48px;
    }

    .hero-eyebrow {
        font-size: 8px;
        letter-spacing: 3px;
    }

    .hero-description {
        font-size: 12px;
    }

    .stApp {
        background-attachment: scroll;
    }
}

</style>
""")


# ==========================================
# 4. RESTAURANT MENU
# ==========================================

MENU = {
    "Starters": [
        ("Chicken Corn Soup", "S1", 450),
        ("Vegetable Spring Rolls (6)", "S2", 550),
        ("Dahi Baray", "S3", 400),
        ("Fish Fingers", "S4", 950)
    ],

    "Main Course": [
        ("Chicken Karahi (Half)", "M1", 1400),
        ("Mutton Karahi (Half)", "M2", 2600),
        ("Chicken Biryani (Single)", "M3", 550),
        ("Daal Makhani", "M4", 700),
        ("Grilled Chicken", "M5", 1250),
        ("Beef Burger", "M6", 900),
        ("Vegetable Alfredo", "M7", 1100)
    ],

    "BBQ": [
        ("Chicken Tikka", "B1", 500),
        ("Beef Seekh Kebab", "B2", 900),
        ("Malai Boti", "B3", 950)
    ],

    "Breads": [
        ("Roti", "R1", 40),
        ("Garlic Naan", "R2", 180)
    ],

    "Desserts": [
        ("Gulab Jamun", "D1", 350),
        ("Kheer", "D2", 300),
        ("Brownie", "D3", 500)
    ],

    "Drinks": [
        ("Mint Margarita", "K1", 350),
        ("Lassi", "K2", 300),
        ("Soft Drink", "K3", 150),
        ("Water", "K4", 80)
    ]
}


# ==========================================
# 5. NAVIGATION BAR
# ==========================================

st.html('<div class="navbar-line"></div>')

left_nav, center_nav, right_nav = st.columns(
    [2.5, 5.2, 2.5],
    gap="small"
)

with left_nav:

    st.html("""
    <div class="nav-logo">
        <div class="logo-symbol">✦</div>
        <div>
            <div class="logo-main">HAVEELI</div>
            <div class="logo-sub">RESTAURANT</div>
        </div>
    </div>
    """)

with center_nav:

    nav1, nav2, nav3, nav4 = st.columns(
        [1, 1, 1.5, 1]
    )

    with nav1:
        if st.button("HOME", key="nav_home",
                     use_container_width=True):
            navigate("Home")
            st.rerun()

    with nav2:
        if st.button("MENU", key="nav_menu",
                     use_container_width=True):
            navigate("Menu")
            st.rerun()

    with nav3:
        if st.button("RESERVATIONS", key="nav_reservations",
                     use_container_width=True):
            navigate("Reservations")
            st.rerun()

    with nav4:
        if st.button("ABOUT", key="nav_about",
                     use_container_width=True):
            navigate("About & Contact")
            st.rerun()

with right_nav:

    if st.button(
        "OUR PERSONAL ASSISTANT →",
        key="nav_assistant",
        type="primary",
        use_container_width=True
    ):
        navigate("AI Assistant")
        st.rerun()

st.html('<div class="navbar-line"></div>')


# ==========================================
# 6. HOME PAGE
# ==========================================

if st.session_state.page == "Home":

    st.html("""
    <div class="hero-section">

        <div class="hero-eyebrow">
            WELCOME TO HAVEELI
        </div>

        <div class="hero-title">
            Where Taste<br>Meets Art
        </div>

        <div class="hero-divider"></div>

        <div class="hero-description">
            Crafted cuisine. Thoughtful ambience.
            Unforgettable evenings.
        </div>

        <div class="hero-bottom">
            AUTHENTIC FLAVOURS · EXCEPTIONAL EXPERIENCE
        </div>

    </div>
    """)

    home_col1, home_col2 = st.columns(2)

    with home_col1:
        if st.button(
            "OUR PERSONAL ASSISTANT",
            type="primary",
            use_container_width=True
        ):
            navigate("AI Assistant")
            st.rerun()

    with home_col2:
        if st.button(
            "EXPLORE OUR MENU",
            use_container_width=True
        ):
            navigate("Menu")
            st.rerun()

    st.html("""
    <div class="section-heading">
        <div class="section-eyebrow">THE HAVEELI EXPERIENCE</div>
        <div class="section-title">
            A Dining Experience to Remember
        </div>
        <div class="section-description">
            Where every detail is thoughtfully prepared.
        </div>
    </div>
    """)

    c1, c2, c3 = st.columns(3)

    with c1:
        with st.container(border=True):
            st.subheader("✦ Delicious Cuisine")
            st.write(
                "Enjoy flavourful dishes prepared with care "
                "and quality ingredients."
            )

    with c2:
        with st.container(border=True):
            st.subheader("♨ Premium Dining")
            st.write(
                "A welcoming atmosphere for family dinners "
                "and special occasions."
            )

    with c3:
        with st.container(border=True):
            st.subheader("✦ Personal Assistance")
            st.write(
                "Our AI assistant helps you explore the menu, "
                "place orders and make reservations."
            )

    st.html("""
    <div class="section-heading">
        <div class="section-eyebrow">FROM OUR KITCHEN</div>
        <div class="section-title">Our Specialties</div>
        <div class="section-description">
            Discover the flavours our guests love.
        </div>
    </div>
    """)

    featured = [
        ("Chicken Karahi (Half)", "M1", 1400),
        ("Chicken Biryani (Single)", "M3", 550),
        ("Malai Boti", "B3", 950)
    ]

    cols = st.columns(3)

    for col, item in zip(cols, featured):

        name, item_id, price = item

        with col:
            with st.container(border=True):

                st.subheader(name)
                st.write("Freshly prepared with care.")
                st.markdown(f"### Rs. {price:,}")

                if st.button(
                    "ORDER THIS DISH",
                    key=f"home_order_{item_id}",
                    use_container_width=True
                ):
                    ask_ai(
                        f"I want to order {name}. "
                        f"The menu item ID is {item_id}."
                    )
                    st.rerun()


# ==========================================
# 7. MENU PAGE
# ==========================================

elif st.session_state.page == "Menu":

    st.html("""
    <div class="section-heading">
        <div class="section-eyebrow">A TASTE OF EXCELLENCE</div>
        <div class="section-title">Our Delicious Menu</div>
        <div class="section-description">
            Explore our carefully prepared selection of dishes.
        </div>
    </div>
    """)

    category = st.selectbox(
        "Select Food Category",
        list(MENU.keys())
    )

    st.divider()

    for name, item_id, price in MENU[category]:

        col1, col2 = st.columns([4, 1])

        with col1:
            with st.container(border=True):

                st.subheader(name)
                st.caption(
                    f"Menu ID: {item_id} | Freshly prepared"
                )
                st.markdown(f"### Rs. {price:,}")

        with col2:

            st.write("")
            st.write("")

            if st.button(
                "Order Now",
                key=f"order_{item_id}",
                use_container_width=True
            ):
                ask_ai(
                    f"I want to order {name}. "
                    f"The menu item ID is {item_id}."
                )
                st.rerun()

    st.info(
        "Minimum delivery order: Rs. 800 before delivery charges."
    )


# ==========================================
# 8. AI ASSISTANT PAGE
# ==========================================

elif st.session_state.page == "AI Assistant":

    st.html("""
    <div class="section-heading">
        <div class="section-eyebrow">HERE TO HELP</div>
        <div class="section-title">Your Personal Assistant</div>
        <div class="section-description">
            Your dining experience, made effortless.
        </div>
    </div>
    """)

    with st.container(border=True):

        st.subheader("✦ Haveeli AI Assistant")

        st.write(
            "Ask about our menu, place an order, "
            "book a table or submit a complaint."
        )

        st.success("Your AI assistant is ready!")

    st.markdown("### How can I help you today?")

    q1, q2, q3 = st.columns(3)

    if q1.button("View Menu", use_container_width=True):
        st.session_state.quick_prompt = (
            "Please show me the restaurant menu."
        )

    if q2.button("Place Order", use_container_width=True):
        st.session_state.quick_prompt = (
            "I want to place a food delivery order."
        )

    if q3.button("Reservation", use_container_width=True):
        st.session_state.quick_prompt = (
            "I want to make a table reservation."
        )

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    user_prompt = st.chat_input(
        "Type your message here..."
    )

    prompt = st.session_state.quick_prompt or user_prompt

    if prompt:

        st.session_state.quick_prompt = None

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner(
                "Haveeli AI is preparing your response..."
            ):

                try:

                    result = agent.run_sync(
                        prompt,
                        message_history=st.session_state.message_history
                    )

                    response = result.output

                    st.session_state.message_history = (
                        result.all_messages()
                    )

                except Exception as e:

                    response = (
                        "Sorry, something went wrong. "
                        "Please try again.\n\n"
                        f"Technical details: {str(e)}"
                    )

            st.markdown(response)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        st.rerun()

    st.divider()

    if st.button("Clear Conversation"):

        st.session_state.messages = []
        st.session_state.message_history = []
        st.session_state.quick_prompt = None

        st.rerun()


# ==========================================
# 9. RESERVATIONS PAGE
# ==========================================

elif st.session_state.page == "Reservations":

    st.html("""
    <div class="section-heading">
        <div class="section-eyebrow">MAKE IT MEMORABLE</div>
        <div class="section-title">Reserve Your Table</div>
        <div class="section-description">
            A special table for your special moments.
        </div>
    </div>
    """)

    with st.container(border=True):

        st.subheader("Table Reservations")

        st.write(
            "Planning a family dinner, a special celebration "
            "or a casual meal?"
        )

        st.write(
            "Our AI assistant can help you check availability "
            "and make your reservation."
        )

        st.info(
            "Reservations are available for parties of up to 10 guests."
        )

    if st.button(
        "BOOK YOUR TABLE WITH AI",
        type="primary",
        use_container_width=True
    ):

        ask_ai(
            "I want to make a table reservation. "
            "Please ask me for the required details."
        )

        st.rerun()


# ==========================================
# 10. ABOUT AND CONTACT PAGE
# ==========================================

elif st.session_state.page == "About & Contact":

    st.html("""
    <div class="section-heading">
        <div class="section-eyebrow">OUR STORY</div>
        <div class="section-title">About Haveeli</div>
        <div class="section-description">
            Good Food · Good Mood · Always
        </div>
    </div>
    """)

    with st.container(border=True):

        st.header("Our Story")

        st.write(
            "Welcome to Haveeli, where delicious "
            "flavours meet warm hospitality."
        )

        st.write(
            "We aim to make every visit special with a welcoming "
            "dining atmosphere and a variety of freshly prepared dishes."
        )

    c1, c2 = st.columns(2)

    with c1:
        with st.container(border=True):

            st.subheader("Location")
            st.write("Block 4, Clifton, Karachi, Pakistan")

            st.subheader("Dining Options")
            st.write("Dine-in · Reservations · Home Delivery")

    with c2:
        with st.container(border=True):

            st.subheader("Opening Hours")

            st.write("Saturday – Thursday: 12 PM – 11 PM")
            st.write("Friday: 2 PM – 11 PM")

            st.subheader("Last Delivery Order")
            st.write("10:15 PM")

    st.divider()

    st.header("Need Assistance?")

    st.write(
        "Our AI assistant can help with food orders, "
        "menu information, reservations and complaints."
    )

    if st.button(
        "CHAT WITH HAVEELI AI",
        type="primary",
        use_container_width=True
    ):

        ask_ai(
            "Hello! Tell me about Haveeli."
        )

        st.rerun()


# ==========================================
# 11. FOOTER
# ==========================================

st.html('<div class="footer-line"></div>')

st.markdown(
    """
    <div class="footer-brand">
        ✦ HAVEELI ✦
    </div>

    <div class="footer-text">
        GOOD FOOD · GOOD MOOD · ALWAYS
    </div>

    <div style="
        text-align:center;
        color:#AFA99B;
        font-size:10px;
        margin-top:20px;
        letter-spacing:1px;
    ">
        © Haveeli Restaurant | Karachi, Pakistan
    </div>
    """,
    unsafe_allow_html=True
)
