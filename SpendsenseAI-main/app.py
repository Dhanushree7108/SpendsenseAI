from dotenv import load_dotenv
import os

load_dotenv()

import streamlit as st
import pandas as pd
import plotly.express as px
import easyocr
from groq import Groq
from PIL import Image
import numpy as np
import json
import os
from dotenv import load_dotenv

load_dotenv()

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="SpendSense AI",
    page_icon="💳",
    layout="wide"
)

st.title("💳 SpendSense AI")
st.write("Upload bank statement screenshots and get categorized expenses.")

# -----------------------------
# GROQ
# -----------------------------
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# -----------------------------
# OCR
# -----------------------------
reader = easyocr.Reader(['en'], gpu=False)

uploaded_files = st.file_uploader(
    "Upload Bank Statement Screenshots",
    type=["png", "jpg", "jpeg"],
    accept_multiple_files=True
)

if uploaded_files:

    st.subheader("Uploaded Images")

    cols = st.columns(3)

    for i, img in enumerate(uploaded_files):
        with cols[i % 3]:
            st.image(img, use_container_width=True)

analyze = st.button(
    "🚀 Analyze Expenses",
    use_container_width=True
)

if analyze:

    if not uploaded_files:
        st.warning("Please upload screenshots first.")
        st.stop()

    with st.spinner("Reading screenshots..."):

        full_text = ""

        for file in uploaded_files:

            image = Image.open(file).convert("RGB")

            image = np.array(image)

            result = reader.readtext(image)

            for item in result:
                full_text += item[1] + "\n"

    st.success("OCR Completed")

    with st.expander("Extracted Text"):
        st.text(full_text)

    prompt = f"""
You are a finance assistant.

Extract every transaction from the text below.

Return ONLY valid JSON.

Format:

[
 {{
   "Date":"",
   "Merchant":"",
   "Amount":0,
   "Category":"Food"
 }}
]

Categories:
Food
Travel
Shopping
Grocery
Medical
Bills
Entertainment
Education
Fuel
Others

OCR TEXT:

{full_text}
"""

    with st.spinner("Analyzing using Groq..."):

        response = client.chat.completions.create(

            model="llama-3.1-8b-instant",

            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ],

            temperature=0

        )

        output = response.choices[0].message.content

        output = output.replace("```json","")
        output = output.replace("```","")

        try:

            data = json.loads(output)

            df = pd.DataFrame(data)

        except Exception:

            st.error("AI could not understand the OCR text.")

            st.text(output)

            st.stop()
                # -----------------------------
    # SUMMARY
    # -----------------------------

    if "Amount" in df.columns:
        df["Amount"] = pd.to_numeric(df["Amount"], errors="coerce").fillna(0)

    total = df["Amount"].sum()
    transactions = len(df)

    if transactions > 0:

        top_category = (
            df.groupby("Category")["Amount"]
            .sum()
            .idxmax()
        )

        top_merchant = (
            df.groupby("Merchant")["Amount"]
            .sum()
            .idxmax()
        )

    else:
        top_category = "-"
        top_merchant = "-"

    st.divider()

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("💰 Total Expense", f"₹{total:,.2f}")
    c2.metric("🧾 Transactions", transactions)
    c3.metric("📂 Top Category", top_category)
    c4.metric("🏪 Top Merchant", top_merchant)

    st.divider()

    # -----------------------------
    # TABLE
    # -----------------------------

    st.subheader("📋 Transactions")

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

    # -----------------------------
    # CHARTS
    # -----------------------------

    if transactions > 0:

        left, right = st.columns(2)

        with left:

            pie = px.pie(
                df,
                names="Category",
                values="Amount",
                title="Expense Distribution"
            )

            st.plotly_chart(
                pie,
                use_container_width=True
            )

        with right:

            summary = (
                df.groupby("Category")["Amount"]
                .sum()
                .reset_index()
            )

            bar = px.bar(
                summary,
                x="Category",
                y="Amount",
                title="Category Wise Spending"
            )

            st.plotly_chart(
                bar,
                use_container_width=True
            )

    st.divider()

    # -----------------------------
    # AI INSIGHTS
    # -----------------------------

    st.subheader("🤖 AI Insights")

    st.info(f"""
✅ Total Expense : ₹{total:,.2f}

✅ Number of Transactions : {transactions}

✅ Highest Spending Category : {top_category}

✅ Most Visited Merchant : {top_merchant}

💡 Suggestion:
Try reducing your spending in **{top_category}** to improve your monthly savings.
""")

    # -----------------------------
    # DOWNLOAD CSV
    # -----------------------------

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download CSV",
        data=csv,
        file_name="expenses.csv",
        mime="text/csv",
        use_container_width=True
    )

st.markdown("---")
st.caption("💙 Built with Streamlit + EasyOCR + Groq")