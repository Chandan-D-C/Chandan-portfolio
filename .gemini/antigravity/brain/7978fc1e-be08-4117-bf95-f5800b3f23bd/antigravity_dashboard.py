import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from matplotlib.patches import Circle

# --- Page Config ---
st.set_page_config(page_title="Anti-Gravity Physics Engine", layout="wide", initial_sidebar_state="expanded")

# --- Custom Styling (Glassmorphism & Futuristic Dark Mode) ---
st.markdown("""
    <style>
    .stApp {
        background-color: #0d0d14;
        color: #ffffff;
    }
    .metric-container {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        padding: 20px;
        border-radius: 12px;
        border: 1px solid rgba(0, 255, 255, 0.2);
        text-align: center;
        margin-bottom: 20px;
    }
    .metric-title {
        font-size: 1.1em;
        color: #00ffff;
        margin-bottom: 10px;
    }
    .metric-value {
        font-size: 2.2em;
        font-weight: bold;
        color: #ffffff;
    }
    .title-header {
        font-size: 3em;
        font-weight: 800;
        background: -webkit-linear-gradient(45deg, #00ffff, #ff00ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# --- App Header ---
st.markdown("<div class='title-header'>🌌 Anti-Gravity Simulation Dashboard</div>", unsafe_allow_html=True)
st.markdown("Interactive physics engine mapping theoretical spacetime distortion and AI stability predictions.")

# --- Cache ML Model Training to avoid retraining on every interaction ---
@st.cache_resource
def train_model():
    np.random.seed(42)
    X_train = np.random.uniform(low=10, high=1000, size=(1000, 3))
    y_train_stability = 100 - (np.abs(X_train[:, 0] - X_train[:, 1]) / 10) + np.random.normal(0, 2, 1000)
    y_train_stability = np.clip(y_train_stability, 0, 100)
    y_train_energy = (X_train[:, 1] ** 1.3) * (5 / (X_train[:, 2] + 0.1)) + np.random.normal(0, 10, 1000)
    
    y_train = np.column_stack((y_train_stability, y_train_energy))
    
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    
    nn_model = MLPRegressor(hidden_layer_sizes=(64, 32), max_iter=500, random_state=42)
    nn_model.fit(X_train_scaled, y_train)
    return nn_model, scaler

model, scaler = train_model()

# --- Core Physics Engine Functions ---
@st.cache_data
def compute_field(X, Y, mass, pos_x, pos_y, is_anti=False):
    G = 1.0
    dx = X - pos_x
    dy = Y - pos_y
    r2 = dx**2 + dy**2
    r2[r2 < 0.05] = 0.05
    r = np.sqrt(r2)
    force = (G * mass) / r2
    if is_anti:
        force = -force
    u = -force * (dx / r)
    v = -force * (dy / r)
    return u, v

@st.cache_data
def simulate_particle(start_pos, velocity, X, Y, u_field, v_field, steps=600, dt=0.04):
    path_x, path_y = [start_pos[0]], [start_pos[1]]
    vx, vy = velocity[0], velocity[1]
    px, py = start_pos[0], start_pos[1]
    
    for _ in range(steps):
        x_idx = (np.abs(X[0, :] - px)).argmin()
        y_idx = (np.abs(Y[:, 0] - py)).argmin()
        
        fx = u_field[y_idx, x_idx]
        fy = v_field[y_idx, x_idx]
        
        vx += fx * dt
        vy += fy * dt
        px += vx * dt
        py += vy * dt
        
        path_x.append(px)
        path_y.append(py)
        
    return path_x, path_y

# --- Sidebar Inputs ---
with st.sidebar:
    st.markdown("### ⚙️ Engine Parameters")
    normal_mass = st.slider("🌍 Planetary Mass", min_value=100, max_value=1000, value=500, step=50)
    anti_mass = st.slider("🌀 Anti-Gravity Mass", min_value=100, max_value=1000, value=450, step=50)
    
    st.markdown("### 📍 Generator Position")
    anti_pos_x = st.slider("X Coordinate", min_value=-8.0, max_value=8.0, value=3.5, step=0.5)
    anti_pos_y = st.slider("Y Coordinate", min_value=-8.0, max_value=8.0, value=3.5, step=0.5)
    
    st.markdown("### 🚀 Spacecraft Vector")
    sc_vel_x = st.slider("Velocity X", min_value=-10.0, max_value=10.0, value=5.5, step=0.5)
    sc_vel_y = st.slider("Velocity Y", min_value=-10.0, max_value=10.0, value=3.0, step=0.5)

# --- AI Predictions ---
dist = np.sqrt((anti_pos_x - 0)**2 + (anti_pos_y - 0)**2)
test_params = np.array([[normal_mass, anti_mass, dist]])
predictions = model.predict(scaler.transform(test_params))
stability, energy = predictions[0]

# --- UI Layout ---
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class='metric-container'>
        <div class='metric-title'>🤖 AI Projected Stability</div>
        <div class='metric-value' style='color: {"#00ff00" if stability > 70 else "#ffa500" if stability > 40 else "#ff0000"};'>
            {stability:.1f}%
        </div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class='metric-container'>
        <div class='metric-title'>⚡ Reactor Energy Requirement</div>
        <div class='metric-value' style='color: #00ffff;'>
            {energy:,.0f} TJ
        </div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class='metric-container'>
        <div class='metric-title'>🌐 Field Distance (Mpc)</div>
        <div class='metric-value' style='color: #ff00ff;'>
            {dist:.2f}
        </div>
    </div>
    """, unsafe_allow_html=True)

# --- Physics Computation ---
with st.spinner("Calculating Spacetime Distortion Vectors..."):
    Y, X = np.mgrid[-10:10:120j, -10:10:120j]
    
    u_grav, v_grav = compute_field(X, Y, normal_mass, 0, 0, is_anti=False)
    u_anti, v_anti = compute_field(X, Y, anti_mass, anti_pos_x, anti_pos_y, is_anti=True)
    
    u_total = u_grav + u_anti
    v_total = v_grav + v_anti
    magnitude = np.sqrt(u_total**2 + v_total**2)
    
    path_x, path_y = simulate_particle((-8, -8), (sc_vel_x, sc_vel_y), X, Y, u_total, v_total)

# --- Plotting ---
st.markdown("### Spacetime Distortion & Slingshot Trajectory")

fig, ax = plt.subplots(figsize=(12, 8))
fig.patch.set_facecolor('#0d0d14')
ax.set_facecolor('#0d0d14')

# Contour
contour = ax.contourf(X, Y, np.log1p(magnitude), levels=35, cmap='plasma', alpha=0.8)

# Vectors
skip = (slice(None, None, 6), slice(None, None, 6))
ax.quiver(X[skip], Y[skip], (u_total/magnitude)[skip], (v_total/magnitude)[skip], 
          color='white', alpha=0.4, headwidth=4, scale=35)

# Objects
planet = Circle((0, 0), 1.2, color='deepskyblue', label='Standard Mass (Planet)')
generator = Circle((anti_pos_x, anti_pos_y), 0.9, color='springgreen', label='Negative Mass (Anti-Gravity Core)')
ax.add_patch(planet)
ax.add_patch(generator)

# Trajectory
ax.plot(path_x, path_y, color='white', linewidth=3, linestyle='--', label='Calculated Spacecraft Path')
ax.scatter([-8], [-8], color='white', marker='x', s=150, linewidths=3, label='Launch Point')

# Formatting
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)
ax.set_xticks([])
ax.set_yticks([])

# Modern Legend
legend = ax.legend(loc='lower left', facecolor='#0d0d14', edgecolor='#00ffff', labelcolor='white', framealpha=0.8)

st.pyplot(fig)
