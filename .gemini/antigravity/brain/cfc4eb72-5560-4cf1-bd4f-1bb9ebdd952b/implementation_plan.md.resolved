# Streamlit Frontend for Stock Market Forecasting

The goal of this project is to build an interactive frontend using Streamlit for the Time Series Analysis and Forecasting code provided by the user.

## Proposed Application Structure

The application will be contained in a single main file `app.py`, which will logically handle different sections. To keep the UI fast and responsive, we can provide modular functions to run each stock forecasting model.

### Key Features
1. **Data Upload & Filtering**: A sidebar to upload the CSV file (so that it's dynamic, instead of hardcoding the path) and select a specific company ticker (e.g., `AAPL`).
2. **Exploratory Data Analysis (EDA)**: Line charts of closing prices and seasonal decomposition plots using `statsmodels`.
3. **Model Configuration**: Selectors for which model(s) to run (ARIMA, SARIMA, Prophet, LSTM) and their basic hyperparameters (like steps, epochs).
4. **Forecasting & Evaluation**: For each selected model:
   - Run the time series split.
   - Train the model.
   - Display forecast vs actuals chart.
   - Output MAE and RMSE metrics.
5. **Model Comparison**: A section that dynamically generates the comparison tables and bar charts (MSE, RMSE) across all executed models.

## User Review Required
> [!NOTE]
> Training an LSTM and evaluating metrics directly in a Streamlit app might take some time (e.g., up to a minute) during script re-runs. Streamlit caching (`@st.cache_data` and `@st.cache_resource`) will be heavily utilized to ensure models aren't unnecessarily re-trained when interacting with other elements of the UI.

Please let me know if you would like me to proceed with creating this Streamlit app!

## Proposed Changes
### Frontend App

#### [NEW] app.py
This will hold the Streamlit layout and all necessary logic to connect the data upload, processing, model execution (Statsmodels ARIMA/SARIMA, Prophet, Keras LSTM) and plotting (via Matplotlib or Streamlit's native charts). We will use `st.sidebar` for configurations and standard methods to display data and graphs.

## Verification Plan
1. Start the Streamlit server locally using `streamlit run app.py`.
2. Browse the UI and interact with the data uploader.
3. Test combinations of models (ARIMA, Prophet, LSTM).
4. Verify plots render correctly and metrics table matches expectations.
