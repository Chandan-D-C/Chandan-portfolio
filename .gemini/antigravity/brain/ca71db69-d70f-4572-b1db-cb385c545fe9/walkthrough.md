# VoltVision Forecasting Dashboard Walkthrough

The modern, interactive data science dashboard has been successfully built and is currently running on your system! ⚡ 

## What Was Accomplished

1. **Streamlit App Creation**: 
   - Developed `app.py` functioning as a complete end-to-end stock forecasting dashboard utilizing the `all_stocks_5yr.csv` dataset.
   - Built an interactive sidebar for dynamically selecting company tickers and adjusting the historical price date range.
2. **Fintech Aesthetics**: 
   - Configured a responsive, custom dark mode layout using CSS (`#0d1117` backdrop) simulating a premium glassmorphic Fintech portal style.
3. **Exploratory Data Analysis (EDA)**:
   - Configured dynamic Plotly metrics cards displaying Latest Close, Price Difference, Open, High/Low, and Volume.
   - Designed 3 interactive visualization tabs: **Candlestick** charts, a custom **Trading Volume bar chart**, a **Time Series line trend** chart, and a **Seasonal Decomposition** chart utilizing `statsmodels` (Trend, Seasonality, Residuals).
4. **Machine Learning / AI Forecasting Engine**:
   - Added a multiselect tool to train multiple models:
     - **ARIMA** (Order: 5,1,0)
     - **SARIMA** (Order 2,1,2 with seasonal order)
     - **Prophet** (Meta's time series wrapper with Confidence Interval visualization)
     - **LSTM** (TensorFlow Sequential deep learning network)*
   - Implemented an interactive metric evaluation table matching predictions with testing data (scoring *MAE*, *RMSE*, and *MSE*) along with a comparative **RMSE Bar Chart** to highlight the most accurate model.
5. **Advanced Export & Interactions**:
   - Included file uploader for testing your own time series CSV combinations.
   - Fully downloadable predictions via a single unified CSV export button.

**Note on LSTM Module**: Since your current Python environment doesn't have a matching stable GPU release for TensorFlow, the dashboard has been specifically coded to gracefully skip generating the LSTM layers to avoid crashing until TensorFlow can be securely installed on your system. 

## Verification
- Dependencies were verified and gracefully installed.
- The streamlit application deployed successfully, exposed locally at: **http://localhost:8501**
- `app.py` has been implemented with `@st.cache_data` attributes to ensure instantaneous and unblocking UI performance upon data requests. 

You can head over to **http://localhost:8501** in your browser to immediately interact with the dashboard!
