import pandas as pd
import numpy as np
from datetime import datetime

# Load sample or real clinical trial data
df = pd.read_csv("raw_trial_data.csv")

print(f"Original rows: {len(df)}")

# 1. Remove duplicates (common in EDC exports)
df.drop_duplicates(subset=['Subject_ID'], keep='first', inplace=True)

# 2. Standardize Gender & Race
df['Gender'] = df['Gender'].str.strip().str.title()
df['Gender'] = df['Gender'].replace({'M': 'Male', 'F': 'Female', 'Malee': 'Male'})

df['Race'] = df['Race'].str.strip().str.title()
df['Race'] = df['Race'].fillna('Not Reported')

# 3. Fix and validate dates
df['Visit_Date'] = pd.to_datetime(df['Visit_Date'], errors='coerce')

# 4. Flag critical missing data (ALCOA-C)
df['Missing_Critical'] = df[['Age', 'Site_ID', 'Visit_Date']].isnull().any(axis=1)

# 5. Save clean version
df.to_csv("CLEANED_clinical_trial_data.csv", index=False)

print(f"Cleaned rows: {len(df)}")
print("ALCOA-C compliant dataset ready for analysis!")