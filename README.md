# VisionDrive: Accident-Prone Area Prediction Prototype

This is a basic prototype for predicting accident-prone areas based on road parameters.

## Features
- Data collection from real APIs (OpenStreetMap, OpenWeatherMap) with fallback to sample data
- Feature engineering and data cleaning
- Model training with Logistic Regression and Random Forest
- Streamlit UI with two prediction modes:
  - Select from predefined road segments
  - Input custom parameters for specific areas
- Interactive map visualization with risk indicators

## Setup
1. Create virtual environment: `python3 -m venv venv`
2. Activate: `source venv/bin/activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Train models: `python model_training.py`
5. Run app: `streamlit run app.py`

## Files
- `requirements.txt`: Dependencies (streamlit, pandas, scikit-learn, etc.)
- `sample_data.csv`: Sample dataset with 15 road segments
- `data_collection.py`: Real API data collection with fallbacks
- `data_preprocessing.py`: Cleaning and feature engineering
- `model_training.py`: Trains and saves both models
- `app.py`: Streamlit UI with two prediction modes
- `README.md`: Setup instructions

## API Integration
- **OpenStreetMap**: Fetches real road geometry data
- **OpenWeatherMap**: Gets current weather conditions (API key included)
- **Fallback**: Uses sample data when APIs are unavailable

## Model Performance
- **Logistic Regression**: ~67% accuracy on test set
- **Random Forest**: 100% accuracy on test set

## UI Modes
1. **Road Segment Mode**: Choose from existing roads and get prediction
2. **Custom Area Mode**: Enter detailed parameters for any location

Access the app at: http://localhost:8501
Select model, choose road segment, predict risk.