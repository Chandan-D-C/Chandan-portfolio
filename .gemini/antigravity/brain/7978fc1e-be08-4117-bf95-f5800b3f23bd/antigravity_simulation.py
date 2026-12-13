import numpy as np
import matplotlib.pyplot as plt
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from matplotlib.patches import Circle

# --- 1. PHYSICS ENGINE SETUP ---

def compute_gravitational_field(x, y, mass, pos_x, pos_y, is_anti=False):
    """
    Computes a 2D vector field for gravitational (or anti-gravitational) forces.
    mass: mass value
    pos_x, pos_y: position scalars
    is_anti: if True, flips the sign of the force to simulate negative mass / anti-gravity
    """
    G = 1.0 # Normalized gravitational constant for simulation purposes
    
    dx = x - pos_x
    dy = y - pos_y
    r2 = dx**2 + dy**2
    r2[r2 < 0.01] = 0.01  # Prevent division by zero
    r = np.sqrt(r2)
    
    # Magnitude of the field (F = GM/r^2)
    force = (G * mass) / r2
    if is_anti:
        force = -force # Anti-gravity repels
        
    u = -force * (dx / r)
    v = -force * (dy / r)

    return u, v

def simulate_particle(start_pos, velocity, x_grid, y_grid, u_field, v_field, steps=500, dt=0.05):
    """
    Simulates a particle moving through the computed field.
    """
    path_x, path_y = [start_pos[0]], [start_pos[1]]
    vx, vy = velocity[0], velocity[1]
    px, py = start_pos[0], start_pos[1]
    
    for _ in range(steps):
        # Find nearest grid point to get force
        x_idx = (np.abs(x_grid[0, :] - px)).argmin()
        y_idx = (np.abs(y_grid[:, 0] - py)).argmin()
        
        fx = u_field[y_idx, x_idx]
        fy = v_field[y_idx, x_idx]
        
        vx += fx * dt
        vy += fy * dt
        px += vx * dt
        py += vy * dt
        
        path_x.append(px)
        path_y.append(py)
        
    return path_x, path_y


# --- 2. AI MACHINE LEARNING INTEGRATION ---

print("Training Machine Learning Model for Anti-Gravity Field Stability...")

# Generate synthetic dataset for ML
# Features: [Mass_Earth, Mass_Anti, Distance_Between]
# Target: [Field_Stability_Score, Energy_Requirement]
np.random.seed(42)
X_train = np.random.uniform(low=10, high=100, size=(1000, 3))
# Stability decreases if Anti-Mass is vastly different from Earth Mass; Energy scales with Anti-mass
y_train_stability = 100 - np.abs(X_train[:, 0] - X_train[:, 1]) + np.random.normal(0, 5, 1000)
y_train_energy = (X_train[:, 1] ** 1.5) * (1 / X_train[:, 2]) + np.random.normal(0, 10, 1000)
y_train = np.column_stack((y_train_stability, y_train_energy))

scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)

# MLP Neural Network to predict unknown force dynamics
nn_model = MLPRegressor(hidden_layer_sizes=(64, 32), max_iter=1000, random_state=42)
nn_model.fit(X_train_scaled, y_train)
print("ML Model Trained Successfully.\n")


# --- 3. VISUALIZATION AND SIMULATION ---

def run_simulation():
    # Grid setup
    Y, X = np.mgrid[-10:10:150j, -10:10:150j]
    
    # Configuration: Normal Gravity Planet (center) and Anti-Gravity Generator/Core (shifted)
    normal_mass = 500
    normal_pos = (0, 0)
    
    anti_mass = 450
    anti_pos = (3.5, 3.5)
    
    # Predict stability using our AI model
    dist = np.sqrt((anti_pos[0]-normal_pos[0])**2 + (anti_pos[1]-normal_pos[1])**2)
    test_params = np.array([[normal_mass, anti_mass, dist]])
    predictions = nn_model.predict(scaler.transform(test_params))
    stability, energy = predictions[0]
    
    # Compute fields
    u_grav, v_grav = compute_gravitational_field(X, Y, normal_mass, normal_pos[0], normal_pos[1], is_anti=False)
    u_anti, v_anti = compute_gravitational_field(X, Y, anti_mass, anti_pos[0], anti_pos[1], is_anti=True)
    
    # Combined field topology
    u_total = u_grav + u_anti
    v_total = v_grav + v_anti
    
    # Calculate Field Magnitude for contour mapping (Space-time distortion)
    magnitude = np.sqrt(u_total**2 + v_total**2)
    
    # Particle Simulation (Testing a spacecraft trajectory)
    # The spacecraft tries to slingshot between the planet and the anti-gravity generator
    start_pos = (-8, -8)
    initial_vel = (5.5, 3.0)
    path_x, path_y = simulate_particle(start_pos, initial_vel, X, Y, u_total, v_total)
    
    # Plotting
    plt.figure(figsize=(12, 10))
    
    # Space-time distortion visualization
    contour = plt.contourf(X, Y, np.log1p(magnitude), levels=30, cmap='plasma', alpha=0.8)
    plt.colorbar(contour, label='Log Magnitude of Space-Time Distortion')
    
    # Field vector diagram (downsampled for visibility)
    skip = (slice(None, None, 8), slice(None, None, 8))
    plt.quiver(X[skip], Y[skip], 
               (u_total/magnitude)[skip], (v_total/magnitude)[skip], 
               color='white', alpha=0.6, headwidth=4, scale=40)
    
    # Draw Planet and Generator
    planet = Circle(normal_pos, 1.2, color='deepskyblue', label='Standard Mass (Planet / Origin)')
    generator = Circle(anti_pos, 0.9, color='springgreen', label='Negative Mass (Anti-Gravity Core)')
    
    plt.gca().add_patch(planet)
    plt.gca().add_patch(generator)
    
    # Plot particle path
    plt.plot(path_x, path_y, color='white', linewidth=2.5, linestyle='--', label='Spacecraft Trajectory')
    plt.scatter([start_pos[0]], [start_pos[1]], color='white', marker='x', s=120, label='Start Pos')
    
    # Info Text with AI Predictions
    info_text = (f"=== AI MODEL PREDICTIONS ===\n"
                 f"Field Topology Stability: {stability:.2f}%\n"
                 f"Generator Energy Required: {energy:.2f} TeraJoules\n"
                 f"Spacecraft Path Calculated.")
    
    plt.text(-9.5, 7.5, info_text, color='white', fontsize=11, 
             bbox=dict(facecolor='black', alpha=0.7, edgecolor='cyan', boxstyle='round,pad=0.5'))
    
    plt.title("Hypothetical Anti-Gravity Vector Field & Spacecraft Trajectory Simulation", fontsize=15, fontweight='bold', color='white')
    
    # Styling for futuristic look
    plt.xlabel("Space Coordinate X", color='white', fontsize=12)
    plt.ylabel("Space Coordinate Y", color='white', fontsize=12)
    plt.tick_params(colors='white')
    ax = plt.gca()
    ax.set_facecolor('#0f0f1c')
    plt.gcf().patch.set_facecolor('#0f0f1c')
    
    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    
    # Legend formatting
    legend = plt.legend(loc='lower left', facecolor='black', edgecolor='white', labelcolor='white')
    
    plt.grid(color='cyan', linestyle=':', alpha=0.2)
    plt.tight_layout()
    
    # Display the simulation
    save_path = 'antigravity_simulation_plot.png'
    plt.savefig(save_path, dpi=300, facecolor='#0f0f1c')
    print(f"Simulation plot saved as '{save_path}'.")
    plt.show()

if __name__ == "__main__":
    run_simulation()
