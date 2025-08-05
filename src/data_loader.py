import pandas as pd

CITY_COORDINATES = {
    'bangalore': (12.97, 77.59),
    'mumbai': (19.08, 72.88),
    'delhi': (28.70, 77.10),
    'chennai': (13.08, 80.27),
    'kolkata': (22.57, 88.36),
    'hyderabad': (17.39, 78.49),
    'pune': (18.52, 73.86),
    'ahmedabad': (23.02, 72.57),
    'jaipur': (26.91, 75.79)
}

def load_and_process_data(file_path):
    """
    Load CSV data and add coordinates for mapping
    """
    df = pd.read_csv(file_path)
    
    df.columns = df.columns.str.strip().str.lower()
    
    df['city_lower'] = df['city'].str.lower().str.strip()
    
    df['latitude'] = df['city_lower'].map(lambda x: CITY_COORDINATES.get(x, (None, None))[0])
    df['longitude'] = df['city_lower'].map(lambda x: CITY_COORDINATES.get(x, (None, None))[1])
    
    df = df.dropna(subset=['latitude', 'longitude', 'aqi'])
    
    df['aqi'] = pd.to_numeric(df['aqi'], errors='coerce')
    df = df.dropna(subset=['aqi'])
    
    return df