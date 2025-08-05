# AQI Mapping Project

A simple web dashboard to visualize Air Quality Index (AQI) data for Indian cities.



## How to Run

1. **Install Required Packages**
   ```
   pip install -r requirements.txt
   ```

2. **Run the Application**
   ```
   cd src
   streamlit run app.py
   ```

3. **Open in Browser**
   - The app will automatically open in your default web browser
   - If not, go to `http://localhost:8501`

## Project Structure

```
AQI-MAPPING-PROJECT/
├── data/
│   └── raw_aqi.csv          
├── src/
│   ├── app.py               
│   ├── data_loader.py       
│   ├── eda.py               
│   └── map_visual.py        
├── requirements.txt        
└── README.md   
```

## Data

The project uses AQI data for Indian cities including:
- City names
- Date records
- AQI values

## Color Coding on Map

- 🟢 Green: Good (AQI 0-50)
- 🟡 Yellow: Moderate (AQI 51-100)
- 🟠 Orange: Unhealthy for Sensitive (AQI 101-150)
- 🔴 Red: Unhealthy (AQI 151-200)
- 🟣 Purple: Very Unhealthy (AQI 201+)

