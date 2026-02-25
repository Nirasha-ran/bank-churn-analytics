"""
Generate a realistic Bank Customer Churn dataset (10,000 rows, 14 columns)
matching the Kaggle 'Bank Customer Churn Prediction' schema.
"""
import pandas as pd
import numpy as np
import os

np.random.seed(42)
n = 10000

# --- Generate columns ---
row_number = np.arange(1, n + 1)
customer_id = np.random.randint(15000000, 16000000, size=n)

first_names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia',
               'Miller', 'Davis', 'Rodriguez', 'Martinez', 'Hernandez',
               'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas', 'Taylor',
               'Moore', 'Jackson', 'Martin', 'Lee', 'Perez', 'Thompson',
               'White', 'Harris', 'Sanchez', 'Clark', 'Ramirez', 'Lewis',
               'Robinson', 'Walker', 'Young', 'Allen', 'King', 'Wright',
               'Scott', 'Torres', 'Nguyen', 'Hill', 'Flores', 'Green',
               'Adams', 'Nelson', 'Baker', 'Hall', 'Rivera', 'Campbell',
               'Mitchell', 'Carter', 'Roberts']
surname = np.random.choice(first_names, size=n)

credit_score = np.clip(np.random.normal(650, 97, size=n).astype(int), 350, 850)

# Geography distribution: France ~50%, Germany ~25%, Spain ~25%
geography = np.random.choice(['France', 'Germany', 'Spain'], size=n, p=[0.50, 0.25, 0.25])
gender = np.random.choice(['Male', 'Female'], size=n, p=[0.545, 0.455])
age = np.clip(np.random.normal(39, 10, size=n).astype(int), 18, 92)
tenure = np.random.randint(0, 11, size=n)

# Balance: ~36% have zero balance
balance = np.where(
    np.random.random(n) < 0.36,
    0.0,
    np.clip(np.random.normal(76000, 62000, size=n), 0, 250000).round(2)
)

num_of_products = np.random.choice([1, 2, 3, 4], size=n, p=[0.50, 0.46, 0.03, 0.01])
has_cr_card = np.random.choice([0, 1], size=n, p=[0.29, 0.71])
is_active_member = np.random.choice([0, 1], size=n, p=[0.485, 0.515])
estimated_salary = np.random.uniform(11, 200000, size=n).round(2)

# --- Churn logic (realistic patterns, targeting ~20% overall churn) ---
churn_prob = np.full(n, 0.08)

# Age effect: 41-60 churn more
churn_prob = np.where((age >= 41) & (age <= 60), churn_prob + 0.15, churn_prob)
churn_prob = np.where(age > 60, churn_prob + 0.08, churn_prob)

# Germany effect
churn_prob = np.where(geography == 'Germany', churn_prob + 0.10, churn_prob)

# Inactive members churn more
churn_prob = np.where(is_active_member == 0, churn_prob + 0.06, churn_prob)

# More products = higher churn (counter-intuitive finding)
churn_prob = np.where(num_of_products >= 3, churn_prob + 0.55, churn_prob)

# Female slightly higher churn
churn_prob = np.where(gender == 'Female', churn_prob + 0.02, churn_prob)

# Balance effect: zero balance slightly more churn
churn_prob = np.where(balance == 0, churn_prob + 0.01, churn_prob)

# Poor credit slightly higher
churn_prob = np.where(credit_score < 600, churn_prob + 0.01, churn_prob)

churn_prob = np.clip(churn_prob, 0, 0.90)
exited = (np.random.random(n) < churn_prob).astype(int)

# --- Build DataFrame ---
df = pd.DataFrame({
    'RowNumber': row_number,
    'CustomerId': customer_id,
    'Surname': surname,
    'CreditScore': credit_score,
    'Geography': geography,
    'Gender': gender,
    'Age': age,
    'Tenure': tenure,
    'Balance': balance,
    'NumOfProducts': num_of_products,
    'HasCrCard': has_cr_card,
    'IsActiveMember': is_active_member,
    'EstimatedSalary': estimated_salary,
    'Exited': exited
})

output_path = os.path.join(os.path.dirname(__file__), 'raw', 'bank_churn.csv')
df.to_csv(output_path, index=False)
print(f"✅ Dataset generated: {output_path}")
print(f"   Rows: {len(df)}, Columns: {len(df.columns)}")
print(f"   Churn Rate: {exited.mean()*100:.1f}%")
print(f"   Geography distribution: {pd.Series(geography).value_counts().to_dict()}")
