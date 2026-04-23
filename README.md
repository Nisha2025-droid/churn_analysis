📊 Customer Churn Analysis — Telco Industry
A production-grade data analytics project that predicts customer churn, explains why customers leave, and recommends retention actions — powered by Machine Learning and GenAI.

🎯 Problem Statement
Telecom companies lose significant revenue every month due to customer churn. This project identifies who will leave, why they will leave, and what to do about it — turning raw data into actionable business decisions.
Business Impact:

7,043 customers analyzed
26.54% overall churn rate detected
$1,39,130 monthly revenue at risk identified
1,020 High Risk customers flagged for immediate retention action


🏗️ Tech Stack
LayerToolData Processing & MLPython (Pandas, Scikit-learn)Data WarehouseSnowflakeAnalysisSQLDashboardPower BIGenAI LayerGroq API (LLaMA 3.3)

🔄 Architecture
Kaggle CSV (7,043 rows)
      ↓
Python — EDA + Cleaning + ML Model
      ↓
Snowflake — Data Warehouse (CHURN_DB)
      ↓
SQL — Business Analysis Queries
      ↓
Power BI — Executive Dashboard
      ↓
GenAI Layer — AI Churn Explainer (Groq API)

📁 Project Structure
churn_analysis/
│
├── churn_analysis.ipynb       # EDA, Cleaning, ML Model
├── churn_explainer.py         # GenAI Layer — AI churn explanation
├── snowflake_setup.sql        # Snowflake DB + Table setup
├── telco_churn_scored.csv     # Cleaned dataset with churn scores
└── README.md

📈 Dashboard Preview
Show Image
Page 1 — Executive Overview:

KPI Cards: Total Customers, Churn Rate %, Revenue at Risk, High Risk Customers
Donut Chart: Churned vs Retained
Bar Chart: Churn by Contract Type
Bar Chart: Churn by Internet Service

Page 2 — Deep Dive Analysis:

Churn by Tenure Group
Churn by Payment Method
Senior vs Non-Senior Churn
Top 20 High Risk Customers Table


🤖 GenAI Layer — AI Churn Explainer
AI Churn Analysis for 5178-LMXOP
==================================================
- The customer has a high churn probability of 85.26% and is classified as High Risk.
- The customer is on a month-to-month contract, indicating a lack of long-term commitment.
- High monthly charges of $95.1 may be a factor in their decision to churn.
- Only 1 month tenure — customer hasn't experienced full service benefits yet.

Retention Action: Offer a promotional discount to reduce monthly charges
and encourage long-term contract commitment.

🔍 Key Business Insights
InsightFindingRiskiest ContractMonth-to-month → 42.71% churnRiskiest ServiceFiber Optic → 41.89% churnRiskiest Tenure0-12 months → 47.68% churnRiskiest PaymentElectronic Check → 45.29% churnSenior Citizens41.68% churn vs 23.61% non-senior

⚙️ ML Model Performance
MetricScoreAccuracy80%ROC-AUC0.84ModelLogistic Regression
Top Churn Drivers:

Short tenure (new customers = high risk)
Month-to-month contract
High monthly charges
No online security / tech support


🚀 How to Run
1. Install dependencies:
bashpip install pandas scikit-learn matplotlib seaborn groq
2. Run EDA + ML:
bashjupyter notebook churn_analysis.ipynb
3. Run GenAI Explainer:
bash# Add your Groq API key in churn_explainer.py
python churn_explainer.py

📌 Dataset
Telco Customer Churn — Kaggle

👩‍💻 Author
Nisha — Final Year BTech CSBS Student
Netaji Subhash Engineering College, Kolkata

