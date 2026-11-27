
import streamlit as st
from pathlib import Path
import re
import html
import markdown

# Configure Streamlit
st.set_page_config(
    page_title="TechWare Procurement Assistant",
    page_icon="📦",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
REPORT_PATH = BASE_DIR / "TechWare_Procurement_Report_Final.html"

# Custom Styling
st.markdown("""
<style>
.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}
h1 {
    color: #17365D;
}
h2, h3 {
    color: #24527A;
}
[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}
</style>
""", unsafe_allow_html=True)

# Application Header
st.title("📦 TechWare Solutions")
st.subheader("Multi-Agent Procurement Assistant")
st.caption("AI-Powered Procurement Decision Support System")

# Sidebar
st.sidebar.title("Procurement Overview")
st.sidebar.write("**Product:** Handheld Barcode Scanner")
st.sidebar.write("**Quantity:** 10 Units")
st.sidebar.write("**Company:** TechWare Solutions")

# Dashboard Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Products Researched", "3")
col2.metric("Purchase Quantity", "10")
col3.metric("Report Status", "Completed")

st.divider()

# Load Corrected Report Sections
st.header("📊 Corrected Procurement Analysis")

if REPORT_PATH.exists():

    report_content = REPORT_PATH.read_text(encoding="utf-8")

    sections = re.findall(
        r"<h2>(.*?)</h2>\s*<pre>(.*?)</pre>",
        report_content,
        re.DOTALL | re.IGNORECASE
    )

    corrected_sections = []

    for title, content in sections:

        title = html.unescape(title).strip()

        if title not in [
            "Corrected Product Evaluation",
            "Corrected Supplier Recommendation"
        ]:
            continue

        content = html.unescape(content)

        # Correct Procurement Information
        content = content.replace(
            "3 Nov 2026",
            "To be confirmed upon RFQ issuance"
        )

        content = content.replace(
            "2-3 (estimated)",
            "Not confirmed - supplier quotation required"
        )

        content = content.replace(
            "2–3 (estimated)",
            "Not confirmed - supplier quotation required"
        )

        corrected_sections.append((title, content))

    if corrected_sections:

        download_html = """
        <!DOCTYPE html>
        <html>
        <head>
        <meta charset="UTF-8">
        <title>TechWare Corrected Procurement Report</title>
        <style>
        body {
            font-family: Arial, sans-serif;
            margin: 40px;
            line-height: 1.7;
            color: #263445;
        }
        h1, h2, h3 {
            color: #17365D;
        }
        h2 {
            border-bottom: 2px solid #dce5ef;
            padding-bottom: 10px;
            margin-top: 35px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        th, td {
            border: 1px solid #dce5ef;
            padding: 10px;
            text-align: left;
            vertical-align: top;
        }
        th {
            background-color: #eaf0f7;
        }
        tr:nth-child(even) {
            background-color: #f7f9fc;
        }
        </style>
        </head>
        <body>
        <h1>TechWare Solutions</h1>
        <h2>Corrected Procurement Analysis Report</h2>
        <p>Handheld Barcode Scanners | Quantity: 10</p>
        """

        # Display Corrected Sections
        for title, content in corrected_sections:

            st.subheader(title)

            rendered_content = markdown.markdown(
                content,
                extensions=["tables", "fenced_code"]
            )

            st.markdown(
                rendered_content,
                unsafe_allow_html=True
            )

            download_html += (
                f"<h2>{html.escape(title)}</h2>"
                + rendered_content
            )

        # Final Procurement Action Plan
        st.divider()
        st.subheader("Final Procurement Action Plan")

        action_plan = """
| Step | Action | Owner | Timing | Deliverable |
|---|---|---|---|---|
| 1 | Draft and Issue RFQ | Procurement Lead | Upon approval | RFQ sent to authorized distributors |
| 2 | Receive Quotations | Procurement Team | After RFQ deadline | Written supplier quotations |
| 3 | Verify Specifications and Warranty | Procurement Team | Upon receiving quotations | Verified datasheets and warranty terms |
| 4 | Conduct Product Testing | Warehouse Team | Before purchase approval | Product testing results |
| 5 | Complete Final Evaluation | Procurement Lead | After quotations and testing | Weighted Evaluation Matrix |
| 6 | Approve Purchase | Management | After final evaluation | Purchase Order for 10 units |
"""

        st.markdown(
            action_plan,
            unsafe_allow_html=True
        )

        download_html += (
            "<h2>Final Procurement Action Plan</h2>"
            + markdown.markdown(
                action_plan,
                extensions=["tables"]
            )
        )

        download_html += """
        </body>
        </html>
        """

        # Download Report
        st.divider()

        st.download_button(
            label="📥 Download Corrected Procurement Report",
            data=download_html,
            file_name="TechWare_Corrected_Procurement_Report.html",
            mime="text/html",
            use_container_width=True
        )

    else:
        st.error(
            "Corrected report sections were not found. "
            "Please check the HTML report."
        )

else:
    st.error(
        "Final HTML report not found. "
        "Place the report in the same folder as app.py."
    )

# Project Architecture
st.divider()
st.header("⚙️ Project Architecture")

with st.expander("Multi-Agent Workflow"):

    st.markdown("""
    **1. Procurement Search Agent**
    - Searches for barcode scanner products.
    - Collects product information and prices.

    **2. Product Evaluation Agent**
    - Evaluates technical specifications.
    - Compares warranty and value for money.

    **3. Supplier Recommendation Agent**
    - Ranks available products.
    - Generates procurement recommendations.
    """)

with st.expander("Technology Stack"):

    st.markdown("""
    - Python
    - CrewAI
    - Groq LLM
    - Tavily Search API
    - Streamlit
    """)

st.divider()

st.caption(
    "TechWare Solutions | Multi-Agent Procurement Assistant"
)
