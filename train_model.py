import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score

df = pd.read_csv("incident_data.csv")

category_encoder = LabelEncoder()
priority_encoder = LabelEncoder()

df["Category"] = category_encoder.fit_transform(df["Category"])
df["Priority"] = priority_encoder.fit_transform(df["Priority"])

X = df.drop("Critical", axis=1)
y = df["Critical"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

pred = model.predict(X_test)

print(
    "Accuracy:",
    accuracy_score(y_test, pred)
)

joblib.dump(model, "incident_model.pkl")

joblib.dump(
    category_encoder,
    "category_encoder.pkl"
)

joblib.dump(
    priority_encoder,
    "priority_encoder.pkl"
)

print("Model Saved Successfully!")