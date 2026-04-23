import pandas as pd
from groq import Groq

# CSV load karo
df = pd.read_csv("telco_churn_scored.csv")

def get_customer_data(customer_id):
    customer = df[df['customerID'] == customer_id]
    if customer.empty:
        return None
    return customer.iloc[0]

def explain_churn(customer_id):
    customer = get_customer_data(customer_id)
    if customer is None:
        print("Customer not found!")
        return

    customer_info = f"""
    Customer ID: {customer['customerID']}
    Contract Type: {customer['Contract']}
    Tenure: {customer['tenure']} months
    Monthly Charges: ${customer['MonthlyCharges']}
    Internet Service: {customer['InternetService']}
    Online Security: {customer['OnlineSecurity']}
    Tech Support: {customer['TechSupport']}
    Payment Method: {customer['PaymentMethod']}
    Churn Probability: {round(customer['churn_probability'] * 100, 2)}%
    Risk Segment: {customer['risk_segment']}
    Actual Churn: {'Yes' if customer['Churn'] == 1 else 'No'}
    """

    client = Groq(api_key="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")

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"""You are a telecom business analyst. 
Based on this customer data, explain in 3-4 bullet points why this customer is likely to churn or stay, and suggest 1 retention action.

{customer_info}

Keep it concise and business-focused."""
            }
        ],
        max_tokens=300
    )

    print(f"\n{'='*50}")
    print(f"AI Churn Analysis for {customer_id}")
    print(f"{'='*50}")
    print(response.choices[0].message.content)

# Test karo
explain_churn("5178-LMXOP")