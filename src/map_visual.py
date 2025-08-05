import folium

def create_simple_aqi_map(df):
    """
    Create a simple map showing AQI data for Indian cities
    """
    india_map = folium.Map(
        location=[20.5937, 78.9629],  
        zoom_start=5,
        tiles='OpenStreetMap'
    )
    
    city_data = df.groupby(['city', 'latitude', 'longitude'])['aqi'].mean().reset_index()
    
    for _, row in city_data.iterrows():
        if row['aqi'] <= 50:
            color = 'green'
            aqi_level = 'Good'
        elif row['aqi'] <= 100:
            color = 'yellow'
            aqi_level = 'Moderate'
        elif row['aqi'] <= 150:
            color = 'orange'
            aqi_level = 'Unhealthy for Sensitive'
        elif row['aqi'] <= 200:
            color = 'red'
            aqi_level = 'Unhealthy'
        else:
            color = 'purple'
            aqi_level = 'Very Unhealthy'
        
        popup_text = f"""
        <b>{row['city'].title()}</b><br>
        Average AQI: {row['aqi']:.1f}<br>
        Level: {aqi_level}
        """
        
        folium.CircleMarker(
            location=[row['latitude'], row['longitude']],
            radius=8 + (row['aqi'] / 50), 
            popup=folium.Popup(popup_text, max_width=200),
            color='black',
            weight=1,
            fillColor=color,
            fillOpacity=0.7
        ).add_to(india_map)
    
    return india_map