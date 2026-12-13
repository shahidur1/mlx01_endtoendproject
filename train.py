import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# 1. Load dataset
df = pd.read_csv("placement.csv")

# 2. Separate features (cgpa, iq) and target (placement)
X = df[["cgpa", "iq"]]
y = df["placement"]

# 3. Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Train classifier
model = LogisticRegression()
model.fit(X_train, y_train)

# 5. Check accuracy
preds = model.predict(X_test)
print(f"Model Accuracy: {accuracy_score(y_test, preds) * 100:.2f}%")

# 6. Save model with joblib
joblib.dump(model, "placement_model.joblib")
print("Saved model to placement_model.joblib")
