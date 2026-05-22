import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# =====================================================
# LOAD DATA
# =====================================================

df = pd.read_csv("marketing_campaign_data_messy (1).csv")

print("Dataset Loaded Successfully")
print(df.head())

# =====================================================
# CLEAN COLUMN NAMES
# =====================================================

df.columns = df.columns.str.strip()
df = df.loc[:, ~df.columns.duplicated()]

print("\nColumns:")
print(df.columns)

# =====================================================
# HANDLE MISSING VALUES
# =====================================================

# Fill missing channel
df['Channel'] = df['Channel'].fillna("Unknown")

# Numeric columns
numeric_cols = [
    'Impressions',
    'Clicks',
    'Conversions'
]

for col in numeric_cols:

    df[col] = pd.to_numeric(
        df[col],
        errors='coerce'
    )

    df[col] = df[col].fillna(
        df[col].median()
    )

# =====================================================
# CLEAN SPEND
# =====================================================

df['Spend'] = (
    df['Spend']
    .astype(str)
    .replace(r'[^\d.]', '', regex=True)
)

df['Spend'] = pd.to_numeric(
    df['Spend'],
    errors='coerce'
)

df['Spend'] = df['Spend'].fillna(
    df['Spend'].median()
)

# =====================================================
# HANDLE DATES
# =====================================================

df['Start_Date'] = pd.to_datetime(
    df['Start_Date'],
    errors='coerce'
)

df['End_Date'] = pd.to_datetime(
    df['End_Date'],
    errors='coerce'
)

df['Start_Date'] = df['Start_Date'].ffill()
df['End_Date'] = df['End_Date'].ffill()

# =====================================================
# FEATURE ENGINEERING
# =====================================================

df['Campaign_Duration'] = (
    df['End_Date'] - df['Start_Date']
).dt.days

df['Campaign_Duration'] = df[
    'Campaign_Duration'
].fillna(0)

# Remove negative duration
df.loc[
    df['Campaign_Duration'] < 0,
    'Campaign_Duration'
] = 0

# CTR Feature
df['CTR'] = (
    df['Clicks'] /
    (df['Impressions'] + 1)
)

# CPC Feature
df['CPC'] = (
    df['Spend'] /
    (df['Clicks'] + 1)
)

# =====================================================
# CLEAN CHANNEL
# =====================================================

df['Channel'] = (
    df['Channel']
    .astype(str)
    .str.lower()
    .str.strip()
)

# =====================================================
# LABEL ENCODING
# =====================================================

encoder = LabelEncoder()

df['Channel_Encoded'] = encoder.fit_transform(
    df['Channel']
)

# =====================================================
# FEATURE SELECTION
# =====================================================

feature_cols = [
    'Spend',
    'Campaign_Duration',
    'CPC',
    'Channel_Encoded'
]

X = df[feature_cols]

# TARGET
y = df['Conversions']

# =====================================================
# TRAIN TEST SPLIT
# =====================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# =====================================================
# SCALING
# =====================================================

scaler = StandardScaler()

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# =====================================================
# MODEL
# =====================================================

model = RandomForestRegressor(
    n_estimators=300,
    random_state=42
)

# Train
model.fit(X_train_scaled, y_train)

# =====================================================
# PREDICTIONS
# =====================================================

y_pred = model.predict(X_test_scaled)

# =====================================================
# EVALUATION
# =====================================================

mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("\n========================")
print("MODEL PERFORMANCE")
print("========================")

print(f"MAE: {mae:.2f}")
print(f"R2 Score: {r2:.2f}")

# =====================================================
# SAVE FILES
# =====================================================

joblib.dump(model, "marketing_model.pkl")
joblib.dump(scaler, "scaler.pkl")
joblib.dump(encoder, "label_encoder.pkl")
joblib.dump(feature_cols, "feature_cols.pkl")

print("\nModel saved successfully!")