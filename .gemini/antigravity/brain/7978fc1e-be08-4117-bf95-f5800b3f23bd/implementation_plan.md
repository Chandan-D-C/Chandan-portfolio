# Stock Market Forecasting Application Plan

We will build a complete web application with a modern frontend and a powerful backend, replacing the Streamlit app.

## Proposed Changes

### Backend Component (FastAPI)
The backend will utilize the same dataset and forecasting models (ARIMA, SARIMA, Prophet, LSTM) that were available in the previous `app.py`.
- Create `backend/api.py`: FastAPI server that loads `all_stocks_5yr.csv`.
- Create endpoints:
  - `/api/companies`: Get list of companies.
  - `/api/data/{company}`: Get historical data for a specific company.
  - `/api/forecast/arima`: Run ARIMA model and return train, test, and forecast data.
  - `/api/forecast/sarima`: Run SARIMA model.
  - `/api/forecast/prophet`: Run Prophet model.
  - `/api/forecast/lstm`: Run LSTM model.

### Frontend Component (Vite + React)
A modern, glassmorphism-styled frontend using React, TailwindCSS, and Recharts.
- Initialize with Vite: `npx -y create-vite@latest frontend --template react`
- Install dependencies: `tailwindcss`, `recharts`, `lucide-react`, `axios`
- Pages/Components:
  - **Dashboard**: Main view with company selection.
  - **Historical Chart**: Recharts line chart showing historical closing prices.
  - **Forecast Chart**: Overlays the model forecast on top of the actual data.
  - **Control Panel**: Sliders and inputs for model parameters.

## Verification Plan
### Automated Tests
- Run `npm run build` to ensure the React app builds correctly.
- Test FastAPI endpoints locally.

### Manual Verification
- Start `uvicorn` and `npm run dev`.
- Ensure the frontend can connect to the backend and display charts.
