import streamlit as st
import pandas as pd
from data_loader import load_and_process_data
from eda import get_basic_stats, plot_top_cities
from map_visual import create_simple_aqi_map

st.set_page_config(
    page_title="AQI Dashboard - Indian Cities",
    page_icon="🌍",
    layout="wide"
)

def main():
    """
    Main function to run the Streamlit app
    """
    st.title("🌍 Air Quality Index (AQI) Dashboard")
    st.markdown("### Exploring Air Quality Data Across Indian Cities")
    st.markdown("---")
    
    try:
        with st.spinner("Loading data..."):
            df = load_and_process_data('data/raw_aqi.csv')
        
        st.success(f"✅ Data loaded successfully! Found {len(df)} records for {df['city'].nunique()} cities.")
        
    except Exception as e:
        st.error(f"Error loading data: {str(e)}")
        st.stop()
    
    st.sidebar.header("Dashboard Controls")
    
    cities = ['All Cities'] + sorted(df['city'].unique().tolist())
    selected_city = st.sidebar.selectbox("Select a City:", cities)
    
    
    if selected_city != 'All Cities':
        filtered_df = df[df['city'] == selected_city]
        st.sidebar.info(f"Showing data for: **{selected_city}**")
    else:
        filtered_df = df
        st.sidebar.info("Showing data for: **All Cities**")
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("📈 Key Statistics")
        stats_df = get_basic_stats(filtered_df)
        st.dataframe(stats_df, use_container_width=True)
    
    with col2:
        st.subheader("🏙️ Data Overview")
        st.write(f"**Date Range:** {df['date'].min()} to {df['date'].max()}")
        st.write(f"**Total Records:** {len(filtered_df):,}")
        st.write(f"**Cities Covered:** {filtered_df['city'].nunique()}")
        
        if len(filtered_df) > 0:
            avg_aqi = filtered_df['aqi'].mean()
            if avg_aqi <= 50:
                st.write("**Overall Air Quality:** 🟢 Good")
            elif avg_aqi <= 100:
                st.write("**Overall Air Quality:** 🟡 Moderate")
            elif avg_aqi <= 150:
                st.write("**Overall Air Quality:** 🟠 Unhealthy for Sensitive")
            else:
                st.write("**Overall Air Quality:** 🔴 Unhealthy")
    
    st.markdown("---")
    
    if selected_city == 'All Cities':
        st.subheader(f"🏆 Top 4 Most Polluted Cities")
        fig = plot_top_cities(df, n=5)
        st.pyplot(fig)
    else:
        st.subheader(f"📊 AQI Trend for {selected_city}")
        city_data = filtered_df.groupby('date')['aqi'].mean().reset_index()
        st.line_chart(city_data.set_index('date'))
    
    st.markdown("---")
    
    st.subheader("🗺️ AQI Map of India")
    st.markdown("*Circle size and color represent AQI levels. Click on markers for details.*")
    
    try:
        map_data = df if selected_city == 'All Cities' else filtered_df
        aqi_map = create_simple_aqi_map(map_data)
        st.components.v1.html(aqi_map._repr_html_(), height=500, scrolling=False)
    except Exception as e:
        st.error(f"Error creating map: {str(e)}")
    
    
main()