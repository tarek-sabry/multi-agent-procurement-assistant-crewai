# Multi-Agent Procurement Assistant using CrewAI

An AI-powered procurement decision support system that uses multiple specialized AI agents to research products, evaluate technical specifications, compare alternatives, and generate supplier recommendations.

## Project Overview

This project demonstrates how a multi-agent AI system can support procurement decisions by automating product research and evaluation.

The system was developed for a fictional company, **TechWare Solutions**, to support the purchasing process of handheld barcode scanners for warehouse inventory management.

The procurement task focuses on purchasing **10 handheld barcode scanners** with support for 1D, 2D, and QR code scanning.

## Business Scenario

TechWare Solutions needs barcode scanners for warehouse operations. The system researches available products, evaluates their specifications, and generates a purchasing recommendation based on available evidence.

**Procurement Requirements:**
- Product: Handheld Barcode Scanner
- Quantity: 10 units
- Application: Warehouse Inventory Management
- Required scanning: 1D, 2D, and QR codes
- Preferred connectivity: USB and/or Wireless
- Additional preferences: Durability and ergonomic design

## Multi-Agent Architecture

The system uses CrewAI to coordinate specialized AI agents.

### 1. Procurement Search Agent
- Researches available barcode scanner products.
- Collects product and supplier information.
- Identifies relevant product alternatives.

### 2. Product Evaluation Agent
- Evaluates technical specifications.
- Compares product features and capabilities.
- Identifies missing or unverified information.

### 3. Supplier Recommendation Agent
- Analyzes the evaluation results.
- Compares purchasing alternatives.
- Generates a final procurement recommendation.
- Identifies information that should be confirmed before purchase.

## Technologies Used

- Python
- CrewAI
- Large Language Models (LLMs)
- Groq API
- Tavily Search API
- Streamlit
- HTML
- Markdown
- Kaggle Notebook

## Project Workflow

1. Define procurement requirements.
2. Research available products and suppliers.
3. Evaluate product specifications.
4. Compare alternatives.
5. Generate supplier recommendations.
6. Produce a final procurement report.
7. Display the results through a Streamlit application.

## Project Structure

```text
Multi-Agent Procurement Assistant using CrewAI/
│
├── Procurement_Assistant.ipynb
├── app.py
├── TechWare_Procurement_Report_Final.html
├── requirements.txt
└── README.md
```

## Streamlit Application

The project includes a Streamlit dashboard that presents the procurement analysis and final recommendations in an organized interface.

To run the application locally:

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## API Configuration

The notebook uses API credentials for Groq and Tavily.

Configure your API keys securely using Kaggle Secrets or environment variables.

**Important:** Never upload API keys, passwords, or other sensitive credentials to GitHub.

## Final Deliverables

- Multi-agent procurement workflow.
- Product research and evaluation.
- Supplier recommendation report.
- Interactive Streamlit dashboard.
- Final HTML procurement report.

## Important Procurement Considerations

AI-generated recommendations should be treated as decision-support outputs, not automatic purchasing approvals.

Before placing an order, the procurement team should:
- Obtain official supplier quotations.
- Verify product specifications and warranty terms.
- Confirm delivery time and local support.
- Conduct product testing when appropriate.
- Complete the final purchasing approval process.

## Author

**Tarek Sabry**

GitHub: [tarek-sabry](https://github.com/tarek-sabry)

---

*This project was developed as a practical application of multi-agent AI systems for procurement and supply chain decision support.*