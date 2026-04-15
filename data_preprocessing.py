import pandas as pd
from sklearn.preprocessing import LabelEncoder

def preprocess_data(df):
    # Handle missing values
    df.fillna(df.median(numeric_only=True), inplace=True)
    df.fillna('Unknown', inplace=True)

    # Encode categorical if any
    # For now, all numeric

    return df

def feature_engineering(df):
    # Already have features, perhaps add derived features
    # For simplicity, return as is
    return df

if __name__ == "__main__":
    df = pd.read_csv('sample_data.csv')
    df = preprocess_data(df)
    df = feature_engineering(df)
    print("Preprocessed data:")
    print(df.head())