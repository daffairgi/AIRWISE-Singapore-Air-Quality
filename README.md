# AIRWISE — Singapore Air Quality Intelligence

An interactive air quality analytics dashboard for Singapore.

## Analytics
- Descriptive Analytics: Historical PM2.5 patterns
- Predictive Analytics: PM2.5 prediction and model evaluation
- Prescriptive Analytics: Regional monitoring optimization

## Technology
Python, Pandas, Plotly, Streamlit

## Dataset
Singapore Historical PM2.5 (2023–2024)

## Run Locally
pip install -r requirements.txt
streamlit run app.py

## Note
This dashboard uses historical data and model evaluation results.
It is not a live air quality monitoring system.

## Google Colab Notebook
The Jupyter Notebook contains the complete AIRWISE analytics workflow, including data ingestion, preprocessing, descriptive analytics, predictive modeling, and prescriptive recommendations.

**Data Storage:** The notebook uses Google Drive to store raw datasets, processed datasets, and analysis outputs. To rerun the notebook, the required source datasets must be available in the expected Google Drive directory structure.

**Dashboard:** The deployed Streamlit application uses CSV files stored in this GitHub repository and does not require access to the author's personal Google Drive.

**Live Dashboard:** https://airwise-singapore.streamlit.app/
