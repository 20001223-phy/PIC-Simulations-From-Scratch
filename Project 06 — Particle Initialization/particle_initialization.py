
import os
import numpy as np
import matplotlib.pyplot as plt

# Create directory for figures
os.makedirs("figures", exist_ok=True)

# 1. DEFINE THE COMPUTATIONAL DOMAIN
x_min = 0.0
x_max = 10.0

# 2. DEFINE THE NUMBER OF PARTICLES
N_particles = 100

# 3. INITIALIZE PARTICLE POSITIONS
x_particles = np.linspace(x_min, x_max, N_particles)

# 4. DEFINE PARTICLE PROPERTIES
q = -1.602e-19       # Electron charge (C)
m = 9.109e-31        # Electron mass (kg)

# 5. INITIALIZE PARTICLE VELOCITIES
v_mean = 0.0         # Mean velocity (m/s)
v_std = 1.0e5        # Standard deviation (m/s)

v_particles = np.random.normal(
    v_mean,
    v_std,
    N_particles
)

# 6. DISPLAY INITIAL PARTICLE INFORMATION
print("Number of particles:", N_particles)
print("Simulation domain:", x_min, "to", x_max, "m")
print("Particle charge:", q, "C")
print("Particle mass:", m, "kg")
print()

print("First 10 particle positions and velocities:")

for i in range(10):
    print(
        f"Particle {i}: "
        f"x = {x_particles[i]:.4f} m, "
        f"v = {v_particles[i]:.4e} m/s"
    )

print()
print("Mean initial velocity:", np.mean(v_particles), "m/s")
print("Velocity standard deviation:", np.std(v_particles), "m/s")

# 7. VISUALIZE PARTICLE POSITIONS
plt.figure(figsize=(8, 5))
plt.scatter(
    x_particles,
    np.zeros(N_particles),
    marker="o"
)
plt.xlabel("Position (m)")
plt.ylabel("Particle Distribution")
plt.title("Initial Particle Positions")
plt.grid()
plt.tight_layout()
plt.savefig("figures/particle_positions.png", dpi=300)
plt.show()

# 8. VISUALIZE VELOCITY DISTRIBUTION
plt.figure(figsize=(8, 5))
plt.hist(v_particles, bins=15, edgecolor="black")
plt.xlabel("Velocity (m/s)")
plt.ylabel("Number of Particles")
plt.title("Initial Particle Velocity Distribution")
plt.grid()
plt.tight_layout()
plt.savefig("figures/velocity_distribution.png", dpi=300)
plt.show()
