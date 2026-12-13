# VoltVision – Intelligent EV Charging Grid Forecasting System

A futuristic, glassmorphism-style AI-powered web platform for EV charging grid load forecasting. The frontend will be built as a fully functional, production-ready React SPA with simulated AI data, 3D visualizations, and premium dark-mode UI.

> [!IMPORTANT]
> This plan covers the **frontend-only** implementation. The backend (FastAPI), ML models (TensorFlow/Scikit-learn), and database (PostgreSQL) are scoped for a future phase. All AI predictions and data will be **simulated with realistic mock data** to create a fully interactive demo experience.

## Proposed Changes

### Project Initialization

#### [NEW] voltvision/ (Vite + React project)
- Initialize with `npx -y create-vite@latest ./ --template react`
- Install dependencies: `three`, `@react-three/fiber`, `@react-three/drei`, `react-router-dom`, `recharts`, `framer-motion`
- Set up folder structure:
  ```
  src/
    components/     # Reusable UI components
    pages/          # Page-level components (7 sections)
    data/           # Mock data generators
    hooks/          # Custom React hooks
    three/          # Three.js 3D components
    styles/         # Global CSS + design tokens
    utils/          # Utility functions
  ```

---

### Design System & Global Styles

#### [NEW] src/styles/index.css
- CSS custom properties for dark theme, neon-blue palette, glassmorphism tokens
- `--glass-bg`, `--glass-border`, `--neon-blue`, `--neon-glow` variables
- Typography using Inter font from Google Fonts
- Animated gradient backgrounds, glow effects, smooth transitions
- Responsive breakpoints

---

### Reusable Components

#### [NEW] src/components/Navbar.jsx
- Glassmorphism navigation bar with frosted glass effect
- Route links to all 7 sections, mobile hamburger menu

#### [NEW] src/components/GlassPanel.jsx  
- Reusable translucent floating panel with backdrop blur

#### [NEW] src/components/NeonButton.jsx
- Electric-blue glow button with hover micro-interactions

#### [NEW] src/components/MetricCard.jsx
- Animated stat card with icon, value, label, trend indicator

#### [NEW] src/components/GridStressIndicator.jsx
- Tri-state visual indicator (Normal/Moderate/Critical) with color coding

#### [NEW] src/components/Footer.jsx
- Minimal footer with links and branding

---

### Page 1: Landing Page

#### [NEW] src/pages/Landing.jsx
- Hero section with 3D rotating energy sphere (Three.js via @react-three/fiber)
- Taglines: "Powering the Future of Smart EV Infrastructure" / "Predict. Optimize. Electrify."
- Animated feature cards showcasing platform capabilities
- CTA buttons routing to Dashboard
- Smooth scroll-based animations

#### [NEW] src/three/EnergySphere.jsx
- Three.js animated glowing sphere with particle effects and electric arcs

---

### Page 2: Dashboard

#### [NEW] src/pages/Dashboard.jsx
- Real-time animated energy flow visualization (simulated with interval updates)
- Dynamic power usage gauge (kW/MW) with animated arc
- Station-wise load comparison (bar chart via Recharts)
- City-level heatmap grid (CSS grid with color intensity)
- Grid stress indicator component
- All data driven by realistic mock generators with random fluctuation

#### [NEW] src/data/dashboardData.js
- Mock data generators for live grid metrics, station loads, city demand

---

### Page 3: Forecast Lab

#### [NEW] src/pages/ForecastLab.jsx
- 24-hour load prediction line chart with animated drawing
- 7-day forecast with shaded confidence intervals (Recharts AreaChart)
- Model selection toggle (Linear Regression / Random Forest / LSTM / Transformer)
- Each model produces different simulated prediction curves
- Accuracy metrics panel (MAE, RMSE, MAPE) updating per model selection
- AI confidence gauge (animated radial indicator)

#### [NEW] src/data/forecastData.js
- Simulated time-series predictions for each model type

---

### Page 4: Smart Optimization Center

#### [NEW] src/pages/Optimization.jsx
- Optimal charging time slot grid (green/yellow/red zones)
- Peak-hour avoidance alert cards
- Demand-response simulation with interactive slider controls
- Dynamic pricing chart showing price vs. demand curves
- Carbon emission savings counter

#### [NEW] src/data/optimizationData.js
- Mock optimization suggestions, pricing curves, emission data

---

### Page 5: Analytics

#### [NEW] src/pages/Analytics.jsx
- Hourly/Daily/Monthly pattern charts with tab switching
- Weather correlation scatter plot
- Peak load anomaly detection timeline with highlighted anomalies
- Holiday impact comparison bars
- Renewable energy integration pie chart

#### [NEW] src/data/analyticsData.js
- Historical pattern data, weather correlations, anomaly points

---

### Page 6: About Technology

#### [NEW] src/pages/About.jsx
- Tech stack visual showcase (React, Three.js, FastAPI, TensorFlow, PostgreSQL)
- Architecture diagram (CSS-based visual)
- Team/vision section with glassmorphic cards

---

### Page 7: Contact

#### [NEW] src/pages/Contact.jsx
- Contact form with glassmorphism styling
- GitHub link, social links
- Animated background

---

### Innovation Layer (3D City)

#### [NEW] src/three/SmartCity.jsx
- 3D building blocks that change color/glow based on load data
- Animated connections between buildings representing the grid
- Integrated into Dashboard page

#### [NEW] src/three/PowerGrid.jsx
- Interactive network graph of power grid nodes with animated energy flow lines

---

### App Shell & Routing

#### [NEW] src/App.jsx
- React Router setup with all 7 routes
- Navbar + Footer layout wrapper
- Page transition animations

---

## Verification Plan

### Automated Tests
- Run `npm run build` to verify the project compiles without errors
- Run `npm run dev` and use browser subagent to visually verify each page loads correctly

### Browser Verification
1. Navigate to `http://localhost:5173/` and verify:
   - Landing page renders with 3D sphere, taglines, and feature cards
   - Navigation works across all 7 sections
   - Dashboard shows animated charts and live-updating metrics
   - Forecast Lab model toggle changes predictions
   - Optimization Center shows interactive pricing simulation
   - Analytics displays pattern charts
   - About and Contact pages render properly
   - Glassmorphism styling is visible (blurred panels, neon highlights)
   - Responsive layout works at different viewport sizes
