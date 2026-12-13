# Redesign Charging Load Forecasting Dashboard

This plan redesigns the current Next.js 15+ & Tailwind CSS 4 frontend into a futuristic, enterprise-grade AI analytics interface with a dark theme, glassmorphism, Recharts visualization, and Framer Motion layout animations.

## Proposed Changes

### Configuration
#### [MODIFY] [globals.css](file:///c:/Users/Dell/Desktop/Charging_load_forecasting/frontend/src/app/globals.css)
- Add complete design tokens for the `dark` theme.
- Add gradients (purple → blue), soft neon glows, and expanded glassmorphism utility classes.
- Make sure spacing, typography (Inter), and colors meet WCAG contrast.

### Layout & Navigation
#### [MODIFY] [layout.tsx](file:///c:/Users/Dell/Desktop/Charging_load_forecasting/frontend/src/app/layout.tsx)
- Embed a permanent but collapsible glassmorphic sidebar (`Sidebar` component).
- Implement top intelligent command bar containing a search mock, AI assistant indicator, and live time.
- Update global padding and grid structures.

### Dashboard Core
#### [MODIFY] [page.tsx](file:///c:/Users/Dell/Desktop/Charging_load_forecasting/frontend/src/app/dashboard/page.tsx)
- Restructure the UI grid to a responsive auto-fit grid.
- Keep the `useEffect` hooks calling `http://localhost:8000/api/forecast` and `/api/insights` intact (No backend logic modification).
- Update state and props passed down to components with animated state transitions.

### UI Components (in `src/components/dashboard` & `src/components/common`)
#### [MODIFY] [MainChart.tsx](file:///c:/Users/Dell/Desktop/Charging_load_forecasting/frontend/src/components/dashboard/MainChart.tsx)
- Replace static chart with Recharts `ComposedChart` or `AreaChart`.
- Add animated line + area with purple->blue gradients.
- Custom hover tooltip with glass blur.
- Time range switcher (mock data scaling if backend doesn't support it, or just visual focus).

#### [MODIFY] [KPIGrid.tsx](file:///c:/Users/Dell/Desktop/Charging_load_forecasting/frontend/src/components/dashboard/KPIGrid.tsx)
- Convert basic KPIs into interactive glowing cards.
- Add hover elevation, subtle motion physics.
- Add Data Skeleton Shimmer for loading state.

#### [NEW] [AnalyticsCards.tsx](file:///c:/Users/Dell/Desktop/Charging_load_forecasting/frontend/src/components/dashboard/AnalyticsCards.tsx)
- Build separate components: `WeatherImpactCard`, `TrafficDensityCard`, `GridStabilityPanel`, `ForecastConfidenceWidget`, `LiveEnergyMap` (placeholder).

#### [MODIFY] [InsightsPanel.tsx](file:///c:/Users/Dell/Desktop/Charging_load_forecasting/frontend/src/components/dashboard/InsightsPanel.tsx)
- Convert basic insights list into an AI Insight Summary Panel.
- Provide a conversational or intelligent narrative aesthetic.

#### [MODIFY] [ControlPanel.tsx](file:///c:/Users/Dell/Desktop/Charging_load_forecasting/frontend/src/components/dashboard/ControlPanel.tsx)
- Redesign sliders and toggles with custom neo-brutalist / sleek neon accents.

## Verification Plan

### Automated Tests
Currently, there are no Jest or Cypress tests identified in the Next.js setup. Verification will primarily be visual and manual.

### Manual Verification
1. Run `npm run dev` in the frontend directory.
2. Ensure the backend (`main.py`) is running on port 8000 to serve real data.
3. Open `http://localhost:3000/dashboard` in the browser.
4. Verify the visual aspects:
   - Check the dark theme and purple->blue gradients.
   - Test sidebar expand/collapse animation.
   - Hover on the cards and observe glow and shadow elevation.
   - Adjust control panel parameters and check if the charts update smoothly and the shimmer loading state appears.
   - Ensure the Next.js console has no hydration or rendering errors.
