# Streamlit Stock Forecaster Walkthrough

The stock forecasting platform has been successfully built and the Streamlit server is currently running locally. 

## What was accomplished
- Combined the data processing, EDA, and 4 models (ARIMA, SARIMA, Prophet, LSTM) into a unified, interactive `app.py`.
- Resolved missing dependency issues in the current environment (`matplotlib`, `statsmodels`, `scikit-learn`).
- Built a sidebar configuration panel to easily upload your stock CSVs (`all_stocks_5yr.csv`), select specific stock ticker symbols, and split the train/test datasets interactively.
- Interactive charting natively generated using `matplotlib` inside the Streamlit frontend.
- Added model benchmarking so you can select multiple models to evaluate and visually compare the RMSE and MSE metrics side-by-side.

## Application Interface
![Streamlit App Verification](file:///C:/Users/Dell/.gemini/antigravity/brain/cfc4eb72-5560-4cf1-bd4f-1bb9ebdd952b/streamlit_verify_2_1774088819740.webp)

## How to run it yourself
The server is actively running. You can view the app immediately in your browser at:
`http://localhost:8501`

To run the application again in the future, simply execute the following commands in your terminal:
```powershell
# Navigate to the project directory
cd "c:\Users\Dell\.gemini\antigravity\brain\6eac1724-2da5-432c-8f41-f3233498f80b\TimeSeriesForecasting"

# Run the Streamlit app
python -m streamlit run app.py
```

Upload your `all_stocks_5yr.csv` file on the sidebar to get started!
