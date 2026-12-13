# Prism Routine - Implementation Plan

Prism Routine is a next-generation Routine and Habit Tracker with an immersive glass-prism UI, leveraging interactive 3D elements and comprehensive analytics.

## User Review Required

> [!IMPORTANT]
> - Are you okay with using **Next.js (App Router)** for both the frontend and backend (API routes)? This elegantly fulfills the React + Node.js requirement in a single cohesive project.
> - We will use **MongoDB** (via Mongoose) for the database. Do you have a MongoDB instance ready (like MongoDB Atlas), or should we use a local MongoDB instance? 
> - Given the complexity of the UI and the need for a premium feel, **I propose we build the stunning UI with mock data first.** This allows us to rapidly iterate on the glassmorphism, 3D Prism (Three.js), and Framer Motion animations before wiring up the real database backend. Does this approach work for you?

## Proposed Tech Stack
- **Frontend**: Next.js (React), Tailwind CSS, Framer Motion
- **3D Interactive Elements**: `@react-three/fiber` and `@react-three/drei` (Three.js)
- **Data Visualization**: Recharts (for charts), custom SVG/div grids for the 365-day heatmap
- **Backend**: Next.js API Routes (Node.js) + MongoDB (Mongoose)

## Architecture & Phases

### Phase 1: Project Setup & Theming
- Initialize Next.js workspace.
- Setup Tailwind configuration for glassmorphism (custom blurs, gradients, drop-shadows) and standard typography.
- Create the base layout with a premium dark theme and dynamic animated background.

### Phase 2: 3D Elements & Core UI
- Build the rotating interactive 3D Prism component utilizing WebGL.
- Ensure the 3D element is optimized and does not negatively impact page load or performance.
- Create base reusable UI components (Glass Panels, Buttons, Inputs).

### Phase 3: Habit Management (Frontend)
- Build the dashboard: weekly overview, daily task lists.
- Interactive, responsive, and animated habit check-in toggles.
- Habit creation, editing, and deletion forms.

### Phase 4: Analytics
- Build out the 365 heatmap calendar.
- Build interactive line graphs for consistency and progress.
- Simple dashboard for AI insights and achievements.

### Phase 5: Backend & Data Wiring
- Setup Mongoose models.
- Connect forms and UI states to API routes to make it fully functional.

## Verification Plan

### UI/UX Verification
- Run local dev server and test visually in the browser.
- Verify Three.js element rotates gracefully and glows according to metrics.
- Ensure all hover states, micro-animations, and glassmorphism themes render smoothly.

### Functional Verification
- Verify habits can be created, saved to the database, and retrieved.
- Test tracking logic (daily streaks, missed days).
