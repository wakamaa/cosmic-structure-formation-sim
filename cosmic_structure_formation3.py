import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import multiprocessing
import os

# --- Simulation Parameters ---
NUM_PARTICLES = 1000
DIMENSIONS = 2
GRAVITATIONAL_CONSTANT = 0.5 # A chosen constant to make the visualization interesting
TIMESTEP = 0.05
SOFTENING_LENGTH = 0.1 # Prevents singularities when particles get too close

# --- Multiprocessing Setup ---
# Automatically detect the number of available CPU cores
NUM_CORES = multiprocessing.cpu_count()

print(f"Detected {NUM_CORES} CPU cores for parallel processing.")

# --- Particle Initialization ---
# Particles are randomly placed in a 2D box with no initial velocity.
# i use two types of particles: "dark matter" and "gas."
# Dark matter is purely gravitational.
# Gas also has a random initial velocity and a different color.

# Position array: [x, y] for each particle
positions = np.random.rand(NUM_PARTICLES, DIMENSIONS) * 10
# Velocity array: [vx, vy] for each particle
velocities = np.zeros((NUM_PARTICLES, DIMENSIONS))
# Mass array: All particles have the same mass for simplicity
masses = np.ones(NUM_PARTICLES)
# Particle types for visualization
particle_types = np.random.choice(['dark_matter', 'gas'], NUM_PARTICLES, p=[0.8, 0.2])
colors = np.where(particle_types == 'dark_matter', 'blue', 'orange')
initial_velocities_gas_indices = np.where(particle_types == 'gas')
velocities[initial_velocities_gas_indices] = (np.random.rand(len(initial_velocities_gas_indices[0]), DIMENSIONS) - 0.5) * 2

# --- Simulation Logic (The Core Physics) ---

def calculate_single_particle_force(args):
    """
    Calculates the gravitational force on a single particle from all other particles.
    This function is designed to be run in parallel for each particle.
    """
    i, pos, masses, softening_length, gravitational_constant = args
    num_particles = pos.shape[0]
    force_on_i = np.zeros(DIMENSIONS)

    for j in range(num_particles):
        if i == j:
            continue

        # Vector from j to i
        vector = pos[j] - pos[i]
        # Distance squared, with softening to prevent singularities
        distance_squared = np.sum(vector**2) + softening_length**2
        distance = np.sqrt(distance_squared)

        # Gravitational force magnitude
        force_magnitude = (gravitational_constant * masses[i] * masses[j]) / distance_squared

        # Force vector
        force = (vector / distance) * force_magnitude
        force_on_i += force

    return force_on_i

def calculate_forces_parallel(pos, masses):
    """
    Calculates the gravitational force on each particle using multiprocessing.
    It distributes the calculation for each particle across available CPU cores.
    """
    #print(f"Starting parallel force calculation for {pos.shape[0]} particles using {NUM_CORES} cores.")
    
    # Prepare arguments for each worker process
    tasks = [(i, pos, masses, SOFTENING_LENGTH, GRAVITATIONAL_CONSTANT) for i in range(pos.shape[0])]
    
    # Create a multiprocessing pool
    # 'with' statement ensures the pool resources are properly managed
    with multiprocessing.Pool(processes=NUM_CORES) as pool:
        # Map the calculate_single_particle_force function to the tasks
        # Each task (force calculation for one particle) runs on a separate process
        all_forces = pool.map(calculate_single_particle_force, tasks)
    
    #print("Parallel force calculation finished.")
    return np.array(all_forces)


def update_simulation():
    """
    The main simulation loop. Calculates forces and updates particle positions and velocities.
    """
    global positions, velocities

    # Calculate forces for all particles using the parallel function
    forces = calculate_forces_parallel(positions, masses)

    # Update velocities and positions using Euler-Cromer integration
    accelerations = forces / masses[:, np.newaxis]
    velocities += accelerations * TIMESTEP
    positions += velocities * TIMESTEP

    # Apply boundary conditions (wrap around the box)
    positions %= 10

# --- Visualization ---

# Ensure that matplotlib is set up correctly when using multiprocessing
# This is especially important on some OS (like macOS) to avoid deadlocks
# due to how multiprocessing forks processes and shares GUI resources.
if __name__ == '__main__':
    # Create a directory to save frames if it doesn't exist
    OUTPUT_DIR = "cosmic_structure_frames"
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
        #print(f"Created output directory: {OUTPUT_DIR}")

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_facecolor('black')
    scatter = ax.scatter(positions[:, 0], positions[:, 1], c=colors, s=5, alpha=0.7)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_title('Cosmic Structure Formation', color='white')
    ax.set_xlabel('X Position', color='white')
    ax.set_ylabel('Y Position', color='white')

    # Set tick and label colors to white
    ax.tick_params(axis='x', colors='white')
    ax.tick_params(axis='y', colors='white')
    ax.spines['left'].set_color('white')
    ax.spines['bottom'].set_color('white')
    ax.spines['right'].set_color('white')
    ax.spines['top'].set_color('white')

    def update_plot(frame):
        """
        Function to update the plot for each animation frame and save it.
        """
        #print(f"--- Animation Frame {frame} ---")
        update_simulation()
        scatter.set_offsets(positions)

        # Save the current frame to a file
        frame_filename = os.path.join(OUTPUT_DIR, f"cosmic_structure_formation_{frame:04d}.png")
        fig.savefig(frame_filename, dpi=150, bbox_inches='tight', facecolor='black')
        #print(f"Saved frame: {frame_filename}")

        return scatter,

    # Create the animation
    ani = animation.FuncAnimation(fig, update_plot, frames=200, interval=50, blit=True)

    plt.show()