import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import StandardScaler

# Generate synthetic data
np.random.seed(42)
n_samples = 100

data = {
    'age': np.random.randint(20, 80, n_samples),
    'gender': np.random.choice(['Male', 'Female'], n_samples),
    'symptom1': np.random.randint(0, 2, n_samples), # 0: absent, 1: present
    'symptom2': np.random.randint(0, 2, n_samples),
    'symptom3': np.random.randint(0, 2, n_samples),
    'medical_history1': np.random.randint(0, 2, n_samples),
    'medical_history2': np.random.randint(0, 2, n_samples),
    'disease': np.random.choice([0, 1], n_samples, p=[0.7, 0.3]) # 0: absent, 1: present
}

df = pd.DataFrame(data)

# Convert categorical variables to numerical
df['gender'] = df['gender'].map({'Male': 0, 'Female': 1})

# Prepare data for model training
X = df[['age', 'gender', 'symptom1', 'symptom2', 'symptom3', 'medical_history1', 'medical_history2']]
y = df['disease']

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)

# Scale numerical features
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Train a logistic regression model
model = LogisticRegression(random_state=42)
model.fit(X_train, y_train)

# Make predictions on the test set
y_pred = model.predict(X_test)

# Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

print(f"Accuracy: {accuracy}")
print(f"Classification Report:\n{report}")

# Predict probability of disease for a new patient
new_patient = pd.DataFrame({
    'age': [55],
    'gender': [0], # Male
    'symptom1': [1],
    'symptom2': [0],
    'symptom3': [1],
    'medical_history1': [0],
    'medical_history2': [1]
})

# Scale the new patient data
new_patient_scaled = scaler.transform(new_patient)

# Predict the probability
probability = model.predict_proba(new_patient_scaled)[0][1]

print(f"Predicted probability of disease for new patient: {probability:.4f}")