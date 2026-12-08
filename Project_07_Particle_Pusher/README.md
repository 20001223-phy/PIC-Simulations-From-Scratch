# Project 07 — Particle Pusher

## Objective
Implement a numerical particle pusher to update the positions and velocities of multiple charged particles under an applied electric field using the leapfrog integration method.

## Description
This project extends particle initialization by introducing time evolution. A population of computational electrons is initialized with spatial positions and randomly distributed initial velocities. Their motion is calculated under a prescribed uniform electric field.

The leapfrog method advances particle velocities and positions over successive time steps.

## Numerical Methods
- Leapfrog time integration
- Newton's second law
- Electric force: F = qE
- Particle acceleration: a = qE/m
- Analytical comparison of numerical positions and velocities

## Simulation Parameters
- Number of particles: 100
- Particle species: Electrons
- Electric field: 1000 V/m
- Time step: 1 × 10⁻¹² s
- Number of time steps: 1000
- Total simulation time: 1 × 10⁻⁹ s

## Results and Visualizations
The project produces:
1. Particle displacement trajectories over time.
2. Particle velocity evolution.
3. Comparison of initial and final velocity distributions.

## Numerical Validation
Numerical results are compared with analytical solutions for constant acceleration.

Maximum position error: approximately 7.11 × 10⁻¹⁵ m.

Maximum velocity error: approximately 2.39 × 10⁻⁸ m/s.

## Scope and Limitations
The electric field is prescribed and uniform. It is not calculated self-consistently from the particle distribution. Boundary conditions and particle interactions are not implemented.

Charge deposition, Poisson's equation, and grid-to-particle field interpolation will be integrated in a subsequent complete PIC simulation.

## Tools
- Python
- NumPy
- Matplotlib

## PIC Simulation Series
- Previous: Project 06 — Particle Initialization
- Current: Project 07 — Particle Pusher
- Next: Project 08 — Complete 1D Electrostatic PIC Simulation
