import pandas as pd
import random

# Number of records
N = 500

# Options
married_options = ['Yes', 'No']
education_options = ['Not Educated', 'WASSCE', 'University', 'Out from University']
employment_options = ['Yes', 'No']

data = []

for _ in range(N):
    married = random.choice(married_options)
    education = random.choice(education_options)
    employment = random.choice(employment_options)
    
    income = round(random.uniform(500, 25000), 2)
    loan_amount = round(random.uniform(100, 20000), 2)
    
    # Simple rule for approved: high income & employed & reasonable loan
    if employment == 'Yes' and income >= 5000 and loan_amount <= income * 5:
        approved = 1
    else:
        approved = 0
    
    data.append([married, education, employment, loan_amount, income, approved])

# Create DataFrame
df = pd.DataFrame(data, columns=['marital_status', 'education', 'employment_status', 'loan_amount', 'income', 'approved'])

# Save to CSV
df.to_csv('loan_dataset.csv', index=False)

print("loan_dataset.csv with 500 rows created successfully!")
