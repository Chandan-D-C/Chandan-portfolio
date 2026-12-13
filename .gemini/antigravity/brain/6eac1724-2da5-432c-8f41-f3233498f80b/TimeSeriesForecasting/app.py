import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from statsmodels.tsa.statespace.sarimax import SARIMAX
from statsmodels.tsa.seasonal import seasonal_decompose
import math

try:
    from prophet import Prophet
except ImportError:
    Prophet = None

try:
    from sklearn.metrics import mean_absolute_error, mean_squared_error
    from sklearn.preprocessing import MinMaxScaler
except ImportError:
    pass

try:
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import LSTM, Dense, Dropout
except ImportError:
    pass

st.set_page_config(page_title="Stock Market Forecaster", layout="wide")

st.title("Time Series Analysis And Forecasting For Stock Market")

st.sidebar.header("Configuration")
uploaded_file = st.sidebar.file_uploader("Upload Stock Data (CSV)", type=['csv'])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    if 'date' in df.columns:
        df['date'] = pd.to_datetime(df['date'])
    elif 'Date' in df.columns:
        df = df.rename(columns={'Date': 'date'})
        df['date'] = pd.to_datetime(df['date'])
    
    company_list = df['Name'].unique() if 'Name' in df.columns else ['Unknown']
    company = st.sidebar.selectbox("Select Company:", company_list)
    
    if 'Name' in df.columns:
        data = df[df['Name'] == company].copy().sort_values('date')
    else:
        data = df.copy().sort_values('date')
        
    if 'close' not in data.columns and 'Close' in data.columns:
        data = data.rename(columns={'Close': 'close'})
        
    if 'date' in data.columns:
        data = data[['date', 'close']].set_index('date')
    else:
        data = data[['close']]
    
    train_frac = st.sidebar.slider("Train Fraction", 0.5, 0.95, 0.8)
    train_size = int(len(data) * train_frac)
    train = data.iloc[:train_size]
    test = data.iloc[train_size:]
    
    st.sidebar.info(f"Dataset Rows: {len(data)}")
    st.sidebar.info(f"Train Size: {train_size} | Test Size: {len(test)}")
    
    st.header(f"Exploratory Data Analysis: {company}")
    st.write(data.head())
    
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(data['close'], label=f"{company} Close")
    ax.set_title(f"{company} Close Price")
    ax.set_xlabel("Date")
    ax.set_ylabel("Price")
    ax.legend()
    ax.grid(True)
    st.pyplot(fig)
    
    with st.expander("Seasonal Decomposition"):
        period = st.slider("Seasonal Period (Days)", 1, min(365, len(data)), min(252, len(data)//2))
        if st.button("Run Decomposition"):
            try:
                decomposition = seasonal_decompose(data['close'], model='multiplicative', period=period)
                fig_decomp = decomposition.plot()
                fig_decomp.set_size_inches(12, 8)
                st.pyplot(fig_decomp)
            except Exception as e:
                st.error(f"Decomposition error: {e}")
        
    st.header("Modelling Forecast")
    models_to_run = st.multiselect("Select Models to Configuration (Note: run them below):", ["ARIMA", "SARIMA", "Prophet", "LSTM"], default=["ARIMA"])
    
    if "results" not in st.session_state:
        st.session_state.results = []
    if st.button("Clear Results"):
        st.session_state.results = []
        
    if "ARIMA" in models_to_run:
        st.markdown("---")
        st.subheader("ARIMA")
        col1, col2, col3 = st.columns(3)
        p = col1.number_input("ARIMA p", 0, 10, 5)
        d = col2.number_input("ARIMA d", 0, 5, 1)
        q = col3.number_input("ARIMA q", 0, 10, 0)
        
        if st.button("Run ARIMA"):
            with st.spinner("Training ARIMA..."):
                arima_model = ARIMA(train['close'], order=(p, d, q))
                arima_fit = arima_model.fit()
                arima_forecast = arima_fit.forecast(steps=len(test))
                
                fig, ax = plt.subplots(figsize=(12, 5))
                ax.plot(train['close'], label='Train')
                ax.plot(test['close'], label='Test')
                ax.plot(test.index, arima_forecast, label='ARIMA FORECAST')
                ax.set_title(f"{company} ARIMA FORECAST")
                ax.legend()
                st.pyplot(fig)
                
                mae = mean_absolute_error(test['close'], arima_forecast)
                mse = mean_squared_error(test['close'], arima_forecast)
                rmse = np.sqrt(mse)
                st.success(f"**MAE:** {mae:.4f}  |  **RMSE:** {rmse:.4f}")
                st.session_state.results.append({"Model": f"ARIMA({p},{d},{q})", "MSE": mse, "MAE": mae, "RMSE": rmse})

    if "SARIMA" in models_to_run:
        st.markdown("---")
        st.subheader("SARIMA")
        col1, col2, col3 = st.columns(3)
        sarima_p = col1.number_input("SARIMA p", 0, 5, 2)
        sarima_d = col2.number_input("SARIMA d", 0, 5, 1)
        sarima_q = col3.number_input("SARIMA q", 0, 5, 2)
        
        col4, col5, col6, col7 = st.columns(4)
        sarima_P = col4.number_input("Seasonal P", 0, 5, 1)
        sarima_D = col5.number_input("Seasonal D", 0, 5, 1)
        sarima_Q = col6.number_input("Seasonal Q", 0, 5, 1)
        sarima_s = col7.number_input("Seasonal s", 1, 365, 12)
        
        if st.button("Run SARIMA"):
            with st.spinner("Training SARIMA..."):
                sarima_order = (sarima_p, sarima_d, sarima_q)
                seasonal_order = (sarima_P, sarima_D, sarima_Q, sarima_s)
                sarima_model = SARIMAX(train['close'], order=sarima_order, seasonal_order=seasonal_order,
                                       enforce_stationarity=False, enforce_invertibility=False)
                sarima_fit = sarima_model.fit(disp=False)
                sarima_forecast = sarima_fit.forecast(steps=len(test))
                
                fig, ax = plt.subplots(figsize=(12, 5))
                ax.plot(train['close'], label='Train')
                ax.plot(test['close'], label='Test')
                ax.plot(test.index, sarima_forecast, label='SARIMA FORECAST')
                ax.set_title(f"{company} SARIMA FORECAST")
                ax.legend()
                st.pyplot(fig)
                
                mae = mean_absolute_error(test['close'], sarima_forecast)
                mse = mean_squared_error(test['close'], sarima_forecast)
                rmse = np.sqrt(mse)
                st.success(f"**MAE:** {mae:.4f}  |  **RMSE:** {rmse:.4f}")
                st.session_state.results.append({"Model": "SARIMA", "MSE": mse, "MAE": mae, "RMSE": rmse})
                
    if "Prophet" in models_to_run:
        st.markdown("---")
        st.subheader("Prophet")
        if Prophet is None:
            st.error("Prophet is not installed.")
        else:
            if st.button("Run Prophet"):
                with st.spinner("Training Prophet..."):
                    df_prophet = pd.DataFrame({'ds': data.index, 'y': data['close']}).reset_index(drop=True)
                    
                    train_p = df_prophet.iloc[:train_size]
                    test_p = df_prophet.iloc[train_size:]
                    
                    m = Prophet(daily_seasonality=False, yearly_seasonality=True, weekly_seasonality=True)
                    m.fit(train_p)
                    
                    future = m.make_future_dataframe(periods=len(test_p))
                    forecast = m.predict(future)
                    
                    fig1 = m.plot(forecast)
                    plt.title(f"Prophet Forecast for {company} Stock", fontsize=16)
                    plt.xlabel("Date")
                    plt.ylabel("Closing Price")
                    st.pyplot(fig1)
                    
                    fig2 = m.plot_components(forecast)
                    st.pyplot(fig2)
                    
                    df_merged = test_p.merge(forecast[['ds', 'yhat']], on='ds', how='inner')
                    mae = mean_absolute_error(df_merged['y'], df_merged['yhat'])
                    mse = mean_squared_error(df_merged['y'], df_merged['yhat'])
                    rmse = np.sqrt(mse)
                    st.success(f"**MAE:** {mae:.4f}  |  **RMSE:** {rmse:.4f}")
                    st.session_state.results.append({"Model": "Prophet", "MSE": mse, "MAE": mae, "RMSE": rmse})

    if "LSTM" in models_to_run:
        st.markdown("---")
        st.subheader("LSTM")
        col1, col2, col3 = st.columns(3)
        epochs = col1.number_input("Epochs", 1, 500, 50)
        batch_size = col2.number_input("Batch Size", 1, 256, 64)
        time_step = col3.number_input("Time Step", 1, 300, 100)
        
        if st.button("Run LSTM"):
            with st.spinner("Training LSTM (this might take a while)..."):
                scaler = MinMaxScaler(feature_range=(0, 1))
                scaled_data = scaler.fit_transform(data[['close']])
                
                train_data = scaled_data[:train_size]
                test_data = scaled_data[max(0, train_size - time_step):]
                
                def create_dataset(dataset, time_step=1):
                    dataX, dataY = [], []
                    for i in range(len(dataset)-time_step):
                        a = dataset[i:(i+time_step), 0]
                        dataX.append(a)
                        dataY.append(dataset[i + time_step, 0])
                    return np.array(dataX), np.array(dataY)
                
                if len(train_data) <= time_step:
                    st.error("Train size is too small for the selected time step.")
                elif len(test_data) <= time_step:
                    st.error("Test size is too small to make predictions with this time step.")
                else:
                    X_train, y_train = create_dataset(train_data, time_step)
                    X_test, y_test = create_dataset(test_data, time_step)
                    
                    X_train = X_train.reshape(X_train.shape[0], X_train.shape[1], 1)
                    X_test  = X_test.reshape(X_test.shape[0], X_test.shape[1], 1)
                    
                    model = Sequential()
                    model.add(LSTM(50, return_sequences=True, input_shape=(time_step, 1)))
                    model.add(LSTM(50, return_sequences=True))
                    model.add(LSTM(50))
                    model.add(Dense(1))
                    model.compile(loss='mean_squared_error', optimizer='adam')
                    
                    model.fit(X_train, y_train, validation_data=(X_test, y_test), epochs=epochs, batch_size=batch_size, verbose=0)
                    
                    train_predict = model.predict(X_train)
                    test_predict = model.predict(X_test)
                    
                    train_predict = scaler.inverse_transform(train_predict)
                    test_predict = scaler.inverse_transform(test_predict)
                    
                    y_test_inv = scaler.inverse_transform(y_test.reshape(-1, 1))
                    
                    fig, ax = plt.subplots(figsize=(12, 5))
                    ax.plot(y_test_inv, label='Actual Price')
                    ax.plot(test_predict, label='LSTM Prediction')
                    ax.set_title(f'{company} Stock Price Prediction using LSTM')
                    ax.set_xlabel('Time Steps')
                    ax.set_ylabel('Price')
                    ax.legend()
                    st.pyplot(fig)
                    
                    mae = mean_absolute_error(y_test_inv, test_predict)
                    mse = mean_squared_error(y_test_inv, test_predict)
                    rmse = math.sqrt(mse)
                    st.success(f"**MAE:** {mae:.4f}  |  **RMSE:** {rmse:.4f}")
                    st.session_state.results.append({"Model": f"LSTM (epochs={epochs})", "MSE": mse, "MAE": mae, "RMSE": rmse})
                
    st.markdown("---")
    if len(st.session_state.results) > 0:
        st.header("📊 Model Comparison")
        results_df = pd.DataFrame(st.session_state.results)
        
        st.dataframe(results_df)
        
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("RMSE Comparison")
            fig_rmse, ax_rmse = plt.subplots(figsize=(8, 5))
            ax_rmse.bar(results_df['Model'], results_df['RMSE'], color='orange')
            ax_rmse.set_ylabel("RMSE")
            plt.xticks(rotation=45)
            st.pyplot(fig_rmse)
            
        with col2:
            st.subheader("MSE Comparison")
            fig_mse, ax_mse = plt.subplots(figsize=(8, 5))
            ax_mse.bar(results_df['Model'], results_df['MSE'], color='purple')
            ax_mse.set_ylabel("MSE")
            plt.xticks(rotation=45)
            st.pyplot(fig_mse)
else:
    st.info("Please upload a CSV file on the sidebar to get started.")
