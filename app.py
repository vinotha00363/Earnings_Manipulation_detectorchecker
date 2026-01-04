import streamlit as st
import time

st.set_page_config(
    page_title="Earnings Manipulation Detection",
    layout="centered"
)

st.title("📊 Earnings Manipulation Detection System")
st.write(
    "This web application evaluates whether a company is likely "
    "to manipulate earnings using the **Beneish M-Score Model**."
)

st.markdown("---")

# =========================
# USER INPUT SECTION
# =========================
st.subheader("Step 1: Enter Financial Ratios")

dsri = st.number_input("DSRI – Days Sales in Receivables Index", value=1.0)
gmi = st.number_input("GMI – Gross Margin Index", value=1.0)
aqi = st.number_input("AQI – Asset Quality Index", value=1.0)
sgi = st.number_input("SGI – Sales Growth Index", value=1.0)
depi = st.number_input("DEPI – Depreciation Index", value=1.0)
sgai = st.number_input("SGAI – SG&A Expense Index", value=1.0)
tata = st.number_input("TATA – Total Accruals to Total Assets", value=0.0)
lvgi = st.number_input("LVGI – Leverage Index", value=1.0)

st.markdown("---")

# =========================
# PROCESS EXECUTION
# =========================
if st.button("▶ Run Earnings Manipulation Analysis"):

    with st.status("Running analysis...", expanded=True) as status:

        st.write("✔ Step 2: Inputs successfully received")
        time.sleep(1)

        st.write("✔ Step 3: Applying Beneish M-Score formula")
        st.code("""
M = -4.84
    + 0.92 × DSRI
    + 0.528 × GMI
    + 0.404 × AQI
    + 0.892 × SGI
    + 0.115 × DEPI
    − 0.172 × SGAI
    + 4.679 × TATA
    − 0.327 × LVGI
        """)
        time.sleep(1)

        st.write("✔ Step 4: Computing M-Score value")
        time.sleep(1)

        m_score = (
            -4.84
            + 0.92 * dsri
            + 0.528 * gmi
            + 0.404 * aqi
            + 0.892 * sgi
            + 0.115 * depi
            - 0.172 * sgai
            + 4.679 * tata
            - 0.327 * lvgi
        )

        st.write(f"Computed M-Score = **{m_score:.2f}**")
        time.sleep(1)

        st.write("✔ Step 5: Comparing with benchmark threshold (-2.22)")
        time.sleep(1)

        status.update(label="Analysis completed", state="complete")

    st.markdown("---")

    # =========================
    # FINAL RESULT
    # =========================
    st.subheader("Final Result")

    if m_score > -2.22:
        st.error("⚠️ The company is likely an **EARNINGS MANIPULATOR**")
    else:
        st.success("✅ The company is likely a **NON-MANIPULATOR**")
