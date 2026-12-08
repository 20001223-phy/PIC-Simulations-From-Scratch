
import os
import numpy as np
import matplotlib.pyplot as plt

# Create directory for figures
os.makedirs("figures", exist_ok=True)

# 1. DEFINE THE COMPUTATIONAL DOMAIN
x_min = 0.0
x_max = 10.0

# 2. INITIALIZE PARTICLES
N_particles = 100

x_particles = np.linspace(x_min, x_max, N_particles)

# 3. DEFINE PARTICLE PROPERTIES (ELECTRONS)
q = -1.602e-19
m = 9.109e-31

# 4. INITIALIZE PARTICLE VELOCITIES
np.random.seed(42)

v_mean = 0.0
v_std = 1.0e5

v_particles = np.random.normal(
    v_mean,
    v_std,
    N_particles
)

# Save initial conditions for comparison
x_initial = x_particles.copy()
v_initial = v_particles.copy()

# 5. DEFINE THE ELECTRIC FIELD
E_0 = 1.0e3  # Uniform electric field (V/m)

# 6. DEFINE TIME PARAMETERS
dt = 1.0e-12
N_steps = 1000

time = np.arange(N_steps + 1) * dt

# 7. CALCULATE PARTICLE ACCELERATION
a = q * E_0 / m

# 8. INITIALIZE LEAPFROG VELOCITY
v_half = v_initial - 0.5 * a * dt

# Store particle histories
x_history = np.zeros((N_steps + 1, N_particles))
v_history = np.zeros((N_steps + 1, N_particles))

x_history[0] = x_particles
v_history[0] = v_initial

# 9. PARTICLE PUSHER: LEAPFROG METHOD
for step in range(N_steps):

    # Update velocity by half-step
    v_half = v_half + a * dt

    # Update particle positions
    x_particles = x_particles + v_half * dt

    # Recover velocity at the integer time
    v_current = v_half + 0.5 * a * dt

    # Store particle positions and velocities
    x_history[step + 1] = x_particles
    v_history[step + 1] = v_current

# 10. ANALYTICAL SOLUTION FOR COMPARISON
total_time = N_steps * dt

x_analytical = (
    x_initial
    + v_initial * total_time
    + 0.5 * a * total_time**2
)

v_analytical = v_initial + a * total_time

position_error = np.abs(x_particles - x_analytical)
velocity_error = np.abs(v_history[-1] - v_analytical)

# 11. DISPLAY PARTICLE INFORMATION
print("Number of particles:", N_particles)
print("Electric field:", E_0, "V/m")
print("Time step:", dt, "s")
print("Number of time steps:", N_steps)
print("Total simulation time:", total_time, "s")
print("Particle acceleration:", a, "m/s^2")
print()

print("First 10 particle results:")

for i in range(10):
    print(
        f"Particle {i}: "
        f"Initial x = {x_initial[i]:.6f} m, "
        f"Final x = {x_particles[i]:.6f} m, "
        f"Initial v = {v_initial[i]:.4e} m/s, "
        f"Final v = {v_history[-1, i]:.4e} m/s"
    )

print()
print("Maximum position error:", np.max(position_error), "m")
print("Maximum velocity error:", np.max(velocity_error), "m/s")

# 12. VISUALIZE PARTICLE TRAJECTORIES
plt.figure(figsize=(8, 5))

for i in range(5):
    plt.plot(time, x_history[:, i], label=f"Particle {i}")

plt.xlabel("Time (s)")
plt.ylabel("Position (m)")
plt.title("Particle Trajectories")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig("figures/particle_trajectories.png", dpi=300)
plt.show()

# 13. VISUALIZE VELOCITY EVOLUTION
plt.figure(figsize=(8, 5))

for i in range(5):
    plt.plot(time, v_history[:, i], label=f"Particle {i}")

plt.xlabel("Time (s)")
plt.ylabel("Velocity (m/s)")
plt.title("Particle Velocity Evolution")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig("figures/velocity_evolution.png", dpi=300)
plt.show()

# 14. COMPARE INITIAL AND FINAL VELOCITY DISTRIBUTIONS
# 14. COMPARE INITIAL AND FINAL VELOCITY DISTRIBUTIONS

plt.figure(figsize=(8, 5))

all_velocities = np.concatenate((v_initial, v_history[-1]))

bins = np.linspace(
    np.min(all_velocities),
    np.max(all_velocities),
    16
)

plt.hist(v_initial, bins=bins, alpha=0.6,
         label="Initial velocities")

plt.hist(v_history[-1], bins=bins, alpha=0.6,
         label="Final velocities")

plt.xlabel("Velocity (m/s)")
plt.ylabel("Number of Particles")
plt.title("Initial and Final Velocity Distributions")
plt.legend()
plt.grid()
plt.tight_layout()
plt.savefig("figures/velocity_comparison.png", dpi=300)
plt.show()
