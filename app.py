import streamlit as st
from calculator import calculate_gold_price

st.set_page_config(
    page_title="GoldBuy",
    page_icon="🪙",
    layout="centered"
)

if "page" not in st.session_state:
    st.session_state["page"] = "welcome"

if "result" not in st.session_state:
    st.session_state["result"] = None


st.markdown("""
<style>

.stApp {
    background:
        linear-gradient(rgba(0,0,0,0.75), rgba(0,0,0,0.75)),
        url("assets/welcome.jpg");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

.block-container {
    max-width: 850px;
    padding-top: 40px;
    padding-bottom: 50px;
}

.title {
    text-align: center;
    color: #F4C542;
    font-size: 58px;
    font-weight: 700;
}

.subtitle {
    text-align: center;
    color: #EEEEEE;
    font-size: 22px;
}

.description {
    text-align: center;
    color: #CCCCCC;
    font-size: 17px;
    margin-bottom: 45px;
}

.welcome {
    text-align: center;
    color: #F4C542;
    font-size: 30px;
    font-weight: 600;
}

.question {
    text-align: center;
    color: #DDDDDD;
    font-size: 18px;
    margin-bottom: 30px;
}

.page-title {
    text-align: center;
    color: #F4C542;
    font-size: 40px;
    font-weight: 700;
}

.page-subtitle {
    text-align: center;
    color: #DDDDDD;
    font-size: 17px;
    margin-bottom: 30px;
}

.section-title {
    color: #F4C542;
    font-size: 22px;
    font-weight: 600;
    margin-top: 15px;
    margin-bottom: 15px;
}

div.stButton > button {
    width: 100%;
    height: 55px;
    border-radius: 12px;
    border: 1px solid #F4C542;
    background-color: rgba(20,20,25,0.92);
    color: #F4C542;
    font-size: 17px;
    font-weight: 600;
}

div.stButton > button:hover {
    background-color: #F4C542;
    color: #111111;
}

div[data-testid="stMetric"] {
    background-color: rgba(20,20,25,0.85);
    border: 1px solid rgba(244,197,66,0.35);
    border-radius: 12px;
    padding: 15px;
}

div[data-testid="stMetricLabel"] {
    color: #DDDDDD !important;
}

div[data-testid="stMetricValue"] {
    color: #F4C542 !important;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# WELCOME PAGE
# ==========================================================

if st.session_state["page"] == "welcome":

    st.markdown(
        '<div style="text-align:center;font-size:70px;">🪙</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="title">GoldBuy</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Smart Gold Jewellery Price Calculator</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="description">Understand your jewellery price before you buy.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="welcome">👋 Welcome to GoldBuy</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="question">Calculate your jewellery price easily and clearly.</div>',
        unsafe_allow_html=True
    )

    if st.button(
        "🧮 Start Gold Price Calculation",
        use_container_width=True,
        key="start_calculation"
    ):
        st.session_state["page"] = "calculation"
        st.session_state["result"] = None
        st.rerun()


# ==========================================================
# CALCULATION PAGE
# ==========================================================

elif st.session_state["page"] == "calculation":

    st.markdown("""
<style>
.stApp {
    background:
        linear-gradient(rgba(0,0,0,0.78), rgba(0,0,0,0.78)),
        url("assets/calculation.jpg");
    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}
</style>
""", unsafe_allow_html=True)

    st.markdown(
        '<div class="page-title">🧮 Gold Price Calculator</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-subtitle">Enter your gold jewellery details below.</div>',
        unsafe_allow_html=True
    )


    # ======================================================
    # GOLD DETAILS
    # ======================================================

    st.markdown(
        '<div class="section-title">💎 Gold Details</div>',
        unsafe_allow_html=True
    )

    purity = st.selectbox(
        "Gold Purity",
        ["24K", "22K", "20K", "18K", "14K"],
        key="gold_purity"
    )

    gold_rate = st.number_input(
        "Gold Rate (₹ per gram)",
        min_value=0.0,
        value=13500.0,
        step=100.0,
        key="gold_rate"
    )

    weight = st.number_input(
        "Gold Weight (grams)",
        min_value=0.01,
        value=8.0,
        step=0.10,
        key="gold_weight"
    )


    st.divider()


    # ======================================================
    # JEWELLERY CHARGES
    # ======================================================

    st.markdown(
        '<div class="section-title">🔨 Jewellery Charges</div>',
        unsafe_allow_html=True
    )

    making_percentage = st.number_input(
        "Making Charges (%)",
        min_value=0.0,
        value=10.0,
        step=0.5,
        key="making_percentage"
    )

    wastage_percentage = st.number_input(
        "Wastage / VA (%)",
        min_value=0.0,
        value=2.0,
        step=0.5,
        key="wastage_percentage"
    )

    stone_charge = st.number_input(
        "Stone Charges (₹)",
        min_value=0.0,
        value=0.0,
        step=100.0,
        key="stone_charge"
    )

    other_charge = st.number_input(
        "Other Charges (₹)",
        min_value=0.0,
        value=0.0,
        step=100.0,
        key="other_charge"
    )


    st.divider()


    # ======================================================
    # GST
    # ======================================================

    st.markdown(
        '<div class="section-title">🧾 Tax</div>',
        unsafe_allow_html=True
    )

    gst_rate = st.number_input(
        "GST (%)",
        min_value=0.0,
        value=3.0,
        step=0.5,
        key="gst_rate"
    )


    st.write("")


    # ======================================================
    # CALCULATE BUTTON
    # ======================================================

    if st.button(
        "🧮 Calculate Gold Price",
        use_container_width=True,
        key="calculate_button"
    ):

        result = calculate_gold_price(
            purity=purity,
            gold_rate=gold_rate,
            weight=weight,
            making_percentage=making_percentage,
            wastage_percentage=wastage_percentage,
            stone_charge=stone_charge,
            other_charge=other_charge,
            gst_rate=gst_rate
        )

        st.session_state["result"] = result


    # ======================================================
    # RESULT
    # ======================================================

    if st.session_state["result"] is not None:

        result = st.session_state["result"]

        st.divider()

        st.markdown(
            '<div class="section-title">💰 Your Gold Price Breakdown</div>',
            unsafe_allow_html=True
        )

        st.info(
            f"Gold Purity: {result['purity']} | "
            f"Weight: {result['weight']:.2f} grams | "
            f"Rate: ₹{result['gold_rate']:,.2f} per gram"
        )


        col1, col2 = st.columns(2)

        with col1:

            st.metric(
                "Gold Value",
                f"₹{result['gold_value']:,.2f}"
            )

            st.metric(
                "Making Charges",
                f"₹{result['making_value']:,.2f}"
            )

            st.metric(
                "Wastage / VA",
                f"₹{result['wastage_value']:,.2f}"
            )

            st.metric(
                "Stone Charges",
                f"₹{result['stone_charge']:,.2f}"
            )


        with col2:

            st.metric(
                "Other Charges",
                f"₹{result['other_charge']:,.2f}"
            )

            st.metric(
                "Subtotal",
                f"₹{result['subtotal']:,.2f}"
            )

            st.metric(
                "GST",
                f"₹{result['gst_value']:,.2f}"
            )


        # ==================================================
        # FINAL PRICE
        # ==================================================

        st.divider()

        st.subheader("💰 Final Estimated Price")

        st.success(
            f"₹{result['final_price']:,.2f}"
        )


        # ==================================================
        # THANK YOU MESSAGE
        # ==================================================

        st.caption(
            "Thank you for visiting GoldBuy. "
            "We hope this helped you understand your jewellery price."
        )


    st.write("")


    # ======================================================
    # BACK TO WELCOME
    # ======================================================

    if st.button(
        "← Back to Welcome",
        use_container_width=True,
        key="back_to_welcome"
    ):

        st.session_state["page"] = "welcome"
        st.session_state["result"] = None
        st.rerun()