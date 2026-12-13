# Implementation Plan: Connecting Frontend to Backend APIs

## Goal
The goal is to modify the frontend application to take user inputs from the control panel and use them to fetch real-time load predictions and insights from the FastAPI backend, replacing the currently mocked frontend logic.

## Proposed Changes

### `frontend/src/app/dashboard/page.tsx`
- Replace the `useMemo` mock data generation for `chartData` with a `useState` and `useEffect` block.
- On `inputs` change, send a `POST` request to `http://localhost:8000/api/forecast` with the `DataRequest` payload (`traffic_pattern`, `weather_variable`, `time_parameter`).
- On component mount, or periodically, fetch insights from `GET http://localhost:8000/api/insights`.
- Add loading state management corresponding to the API requests.

### `frontend/src/components/dashboard/InsightsPanel.tsx`
- Modify the component to accept an `insights` prop (array of objects containing title, description, and type).
- Render the insights dynamically using `array.map()`, matching the visual styles to the `type` returned by the backend (`warning`, `success`, `info`).

## Verification Plan
### Automated Tests
- This codebase currently does not seem to have automated tests set up for this specific dashboard behavior.

### Manual Verification
1. Start the backend: `cd backend && uvicorn main:app --reload --port 8000`
2. Start the frontend: `cd frontend && npm run dev`
3. Open `http://localhost:3000` in the browser and navigate to the dashboard.
4. Interact with the traffic, weather, and time sliders.
5. Observe the network tab to ensure `POST /api/forecast` is being called with the new values.
6. Verify the "Grid Load Forecast" chart updates precisely based on the backend response.
7. Verify the "AI Insights" panel populates with data from `GET /api/insights`.
