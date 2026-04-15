import requests
import pandas as pd
import json

def collect_road_data(lat_min=26.70, lon_min=83.30, lat_max=26.85, lon_max=83.50):
    # Real OpenStreetMap Overpass API for road geometry
    query = f"""
    [out:json];
    way["highway"]({lat_min},{lon_min},{lat_max},{lon_max});
    out body geom;
    """
    try:
        response = requests.get("https://overpass-api.de/api/interpreter", params={"data": query}, timeout=30)
        response.raise_for_status()
        data = response.json()
        roads = []
        for element in data.get('elements', []):
            if 'tags' in element and 'geometry' in element:
                road = {
                    'id': element['id'],
                    'name': element['tags'].get('name', 'Unknown'),
                    'highway': element['tags'].get('highway', 'unknown'),
                    'maxspeed': int(element['tags'].get('maxspeed', 50)) if element['tags'].get('maxspeed') else 50,
                    'surface': element['tags'].get('surface', 'asphalt'),
                    'lanes': int(element['tags'].get('lanes', 2)) if element['tags'].get('lanes') else 2,
                    'geometry': element['geometry']
                }
                roads.append(road)
        return pd.DataFrame(roads)
    except Exception as e:
        print(f"Error fetching road data: {e}")
        return pd.DataFrame()  # Return empty if API fails

def collect_accident_data():
    # For accident data, using sample data since real APIs may require authentication
    # In production, integrate with government APIs like MORTH or Kaggle datasets
    accidents = [
        {"location": "Jungle Corasia Road", "lat": 26.7520, "lon": 83.3710, "accident_history_3yr": 9, "traffic_density": 2100},
        {"location": "Rapti Nagar Road", "lat": 26.7480, "lon": 83.3610, "accident_history_3yr": 3, "traffic_density": 1500},
        {"location": "Mohaddipur Bypass", "lat": 26.7710, "lon": 83.3950, "accident_history_3yr": 1, "traffic_density": 800},
    ]
    return pd.DataFrame(accidents)

def collect_weather_data(lat, lon, api_key="9a13033ccfcf4d313b2635ca3b561a93"):
    # Real OpenWeatherMap API - replace with your API key
    try:
        response = requests.get("https://api.openweathermap.org/data/2.5/weather",
                               params={"lat": lat, "lon": lon, "appid": api_key}, timeout=10)
        response.raise_for_status()
        data = response.json()
        weather_info = {
            'weather_main': data['weather'][0]['main'],
            'visibility_m': data.get('visibility', 10000),
            'wind_speed': data['wind']['speed'],
            'temp_c': data['main']['temp'] - 273.15  # Convert Kelvin to Celsius
        }
        return weather_info
    except Exception as e:
        print(f"Error fetching weather data: {e}")
        # Fallback to mock data
        return {
            'weather_main': 'Fog',
            'visibility_m': 500,
            'wind_speed': 3.2,
            'temp_c': 12.4
        }

def get_road_features(road_df, accident_df, lat, lon):
    # Combine data to create features for a specific location
    # Find nearest road
    nearest_road = None
    min_dist = float('inf')
    for _, road in road_df.iterrows():
        for point in road['geometry']:
            dist = (point['lat'] - lat)**2 + (point['lon'] - lon)**2
            if dist < min_dist:
                min_dist = dist
                nearest_road = road

    if nearest_road is None:
        return None

    # Get accident data for this road
    accident_data = accident_df[accident_df['location'] == nearest_road['name']]
    accident_history = accident_data['accident_history_3yr'].iloc[0] if not accident_data.empty else 0
    traffic_density = accident_data['traffic_density'].iloc[0] if not accident_data.empty else 1000

    # Mock some features - in real implementation, calculate from geometry
    features = {
        'curvature_deg': 42.1,  # Would calculate from geometry
        'road_width_m': nearest_road['lanes'] * 3.5,  # Estimate
        'speed_limit': nearest_road['maxspeed'],
        'traffic_density': traffic_density,
        'accident_history_3yr': accident_history,
        'weather_fog_freq': 0.41,  # Would calculate from historical weather
        'intersection_within_50m': 1 if 'intersection' in nearest_road['name'].lower() else 0,
        'surface_quality': 3 if nearest_road['surface'] == 'asphalt' else 2
    }
    return features

if __name__ == "__main__":
    print("Fetching real road data from OpenStreetMap...")
    road_df = collect_road_data()
    print(f"Collected {len(road_df)} road segments")

    print("Fetching accident data...")
    accident_df = collect_accident_data()
    print(f"Collected {len(accident_df)} accident records")

    print("Fetching weather data...")
    weather = collect_weather_data(26.76, 83.37)
    print(f"Weather: {weather}")

    # Example: Get features for a specific location
    if not road_df.empty:
        features = get_road_features(road_df, accident_df, 26.76, 83.37)
        if features:
            print(f"Features for location: {features}")