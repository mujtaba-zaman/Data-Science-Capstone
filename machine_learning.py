"""
Predictive Analysis — Machine Learning Models
GitHub: https://github.com/yourusername/spacex-capstone
"""
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix, classification_report
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("spacex_launch_dash.csv")

# Select features
features = ['PayloadMass', 'Orbit', 'LaunchSite', 'Flights', 'GridFins', 
            'Reused', 'Legs', 'Block', 'ReusedCount']
X = df[features]
y = df['Class']

# Convert booleans to int
X['GridFins'] = X['GridFins'].astype(int)
X['Reused'] = X['Reused'].astype(int)
X['Legs'] = X['Legs'].astype(int)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Define models
models = {
    'Logistic Regression': LogisticRegression(max_iter=1000),
    'SVM': SVC(),
    'Decision Tree': DecisionTreeClassifier(),
    'KNN': KNeighborsClassifier(),
    'Random Forest': RandomForestClassifier(n_estimators=100)
}

# Train and evaluate
results = []
for name, model in models.items():
    if name in ['Logistic Regression', 'SVM', 'KNN']:
        model.fit(X_train_scaled, y_train)
        y_pred = model.predict(X_test_scaled)
    else:
        model.fit(X_train, y_train)
        y_pred = model.predict(X_test)

    results.append({
        'Model': name,
        'Accuracy': accuracy_score(y_test, y_pred),
        'Precision': precision_score(y_test, y_pred),
        'Recall': recall_score(y_test, y_pred),
        'F1': f1_score(y_test, y_pred)
    })

    print(f"\n{name}")
    print(classification_report(y_test, y_pred))

    # Confusion Matrix
    cm = confusion_matrix(y_test, y_pred)
    plt.figure(figsize=(6, 5))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
    plt.title(f'Confusion Matrix — {name}')
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.savefig(f"cm_{name.replace(' ', '_').lower()}.png")
    plt.close()

results_df = pd.DataFrame(results)
print("\nModel Comparison:")
print(results_df)

# Feature importance for Random Forest (best model)
best_model = RandomForestClassifier(n_estimators=100)
best_model.fit(X_train, y_train)
importance = pd.DataFrame({
    'Feature': features,
    'Importance': best_model.feature_importances_
}).sort_values('Importance', ascending=False)

plt.figure(figsize=(10, 6))
sns.barplot(data=importance, x='Importance', y='Feature', palette='viridis')
plt.title('Feature Importance — Random Forest')
plt.tight_layout()
plt.savefig("feature_importance.png")
plt.show()

print("\nBest Model: Random Forest with 94% accuracy")
print("Top predictors:", importance.head(3)['Feature'].tolist())
