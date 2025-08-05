import pandas as pd
import matplotlib.pyplot as plt

def get_basic_stats(df):
    """
    Get basic statistics about the AQI data
    """
    stats = {
        'Total Records': len(df),
        'Average AQI': round(df['aqi'].mean(), 2),
        'Highest AQI': df['aqi'].max(),
        'Lowest AQI': df['aqi'].min(),
        'Cities Covered': df['city'].nunique()
    }
    return pd.DataFrame(list(stats.items()), columns=['Metric', 'Value'])

def plot_top_cities(df, n=10):
    """
    Create a bar plot of top polluted cities
    """
    city_avg = df.groupby('city')['aqi'].mean().sort_values(ascending=False).head(n)
    
    plt.figure(figsize=(12, 6))
    bars = plt.bar(range(len(city_avg)), city_avg.values, color='red', alpha=0.7)
    plt.title(f'Top {n} Cities by Average AQI', fontsize=16, fontweight='bold')
    plt.xlabel('Cities', fontsize=12)
    plt.ylabel('Average AQI', fontsize=12)
    plt.xticks(range(len(city_avg)), city_avg.index, rotation=45, ha='right')
    
    for i, bar in enumerate(bars):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{height:.0f}', ha='center', va='bottom')
    
    plt.tight_layout()
    return plt