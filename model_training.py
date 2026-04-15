import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import joblib

def train_models():
    df = pd.read_csv('sample_data.csv')
    features = ['curvature_deg', 'road_width_m', 'speed_limit', 'traffic_density', 'accident_history_3yr', 'weather_fog_freq', 'intersection_within_50m', 'surface_quality']
    X = df[features]
    y = df['risk_class']

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Logistic Regression
    lr = LogisticRegression(random_state=42)
    lr.fit(X_train, y_train)
    lr_pred = lr.predict(X_test)
    print("Logistic Regression Accuracy:", accuracy_score(y_test, lr_pred))
    print(classification_report(y_test, lr_pred))

    # Random Forest
    rf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf.fit(X_train, y_train)
    rf_pred = rf.predict(X_test)
    print("Random Forest Accuracy:", accuracy_score(y_test, rf_pred))
    print(classification_report(y_test, rf_pred))

    # Save models
    joblib.dump(lr, 'logistic_regression_model.pkl')
    joblib.dump(rf, 'random_forest_model.pkl')

    return lr, rf

if __name__ == "__main__":
    train_models()