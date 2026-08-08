import pandas as pd
from sklearn.ensemble import IsolationForest

df = pd.read_csv('login_data.csv')
X = df[['LoginAttempts']]

model = IsolationForest(contamination=0.14, random_state=42)
model.fit(X)


df['Prediction'] = model.predict(X)
df['Status'] = df['Prediction'].map({1: 'Normal', -1: 'Anomaly'})
print("\n=== Login Anomaly Detection Results ===")
print(df[['User', 'LoginAttempts', 'Status']])