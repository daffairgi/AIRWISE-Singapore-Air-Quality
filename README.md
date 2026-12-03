# AIRWISE — Singapore Air Quality Intelligence

**Enterprise Analytics Final Project**

**Student:** Daffa Irgi Ramadhan  
**Student ID (NIM):** 2802440866  
**Class:** LA18  
**University:** BINUS University

## Project Overview

AIRWISE analyzes Singapore's historical PM2.5 data from 2023–2024 to identify air pollution patterns, predict PM2.5 concentrations, and optimize regional monitoring priorities. The project integrates Descriptive, Predictive, and Prescriptive Analytics to support data-driven environmental monitoring decisions.

## Dataset Information

**Dataset:** Singapore Historical PM2.5 (2023–2024)  
**Source:** National Environment Agency (NEA), Singapore  
**Records:** 83,692 raw observations  
**Coverage:** Central, East, North, South, and West

**Official Dataset Sources:**

- [Historical PM2.5 (2023)](https://data.gov.sg/datasets/d_2e5049336e1a6e44b4c236a73e6c7e48/view)
- [Historical PM2.5 (2024)](https://data.gov.sg/datasets/d_468a8a5ff6ab9b781068bd9aaf8792f8/view)

**License:** [Singapore Open Data Licence](https://data.gov.sg/open-data-licence)

## Key Questions

1. **Descriptive Analytics:** How do PM2.5 concentrations vary across Singapore's regions and time periods?
2. **Predictive Analytics:** Which model provides the most accurate PM2.5 predictions?
3. **Prescriptive Analytics:** How can monitoring priorities be optimized under limited monitoring capacity?

## Key Findings

- **Descriptive:** Average PM2.5 increased from 11.16 µg/m³ in 2023 to 12.16 µg/m³ in 2024.
- **Predictive:** Weighted Ensemble achieved the lowest prediction error, with MAE = 3.017 and RMSE = 4.103.
- **Prescriptive:** Weighted Ensemble-based monitoring achieved a 64.652% Top-2 Capture Rate, improving by 24.537 percentage points compared with Equal Rotation.

## Dashboard

**Live Dashboard:** https://airwise-singapore.streamlit.app/

The dashboard consists of three pages:

- Air Quality Overview
- Predictive Intelligence
- Monitoring Optimization

Built using Python, Streamlit, and Plotly.

## Project Files

| Folder / File | Description |
|---|---|
| `report/` | Final project report (PDF) |
| `notebook/` | Complete Python analysis notebook |
| `pipeline/` | Data pipeline architecture diagram |
| `data/raw/` | Original PM2.5 datasets |
| `data/processed/` | Model-ready dataset |
| `data/` | Dashboard-ready CSV files |
| `views/` | Streamlit dashboard pages |
| `app.py` | Main Streamlit application |
| `requirements.txt` | Python dependencies |

## How to Run the Notebook

1. Open `notebook/2802440866_analysis(github).ipynb` in Google Colab.
2. Select **Runtime → Restart session and run all**.
3. The notebook automatically loads datasets from this public GitHub repository.
4. Review the Descriptive, Predictive, and Prescriptive Analytics results.

**Note:** The GitHub-based notebook is recommended for evaluation. The Google Drive-based notebook is included as development documentation.

## AI Usage Disclosure

AI tools were used to assist with project development and documentation.

**Tools:** ChatGPT (OpenAI) and Canva AI.

**Example Prompts:**

- "Explain preprocessing techniques for historical PM2.5 data."
- "Help develop predictive and prescriptive analytics using Python."
- "Create a six-stage data pipeline diagram for AIRWISE."

AI-assisted outputs were reviewed, tested, and adapted to the project requirements. Analytical results were verified using Google Colab.

## Project Limitation

AIRWISE uses historical data and simulated monitoring capacity. Its recommendations do not represent a real-time operational monitoring system.
