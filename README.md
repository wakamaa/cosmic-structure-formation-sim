# Cosmological Structure Formation Simulation

This project simulates the formation of large-scale cosmic structures, such as galaxy clusters and filaments, driven by gravitational instability. It uses an N-body simulation to model the evolution of dark matter particles from the early universe to the present day, based on the standard Lambda-CDM ($ΛCDM$) cosmological model.

<div align="center">
<img src="cosmic_structure_formation.gif" alt="Animated GIF of a cosmic web simulation" width="600" />
</div>

## Project Overview

The simulation starts with small, initial density fluctuations—tiny ripples in the smooth, early universe. Over billions of years, gravity amplifies these fluctuations, pulling matter into denser regions. These regions form a vast, interconnected network known as the **cosmic web**, consisting of voids, filaments, sheets, and dense dark matter halos where galaxies eventually form.

## Key Features

* **N-Body Simulation:** A direct gravitational simulation that tracks the positions and velocities of a large number of dark matter particles.

* **Physical Fidelity:** The simulation incorporates the equations of motion from General Relativity, modeling the effects of cosmic expansion on structure growth.

* **Modular Design:** The codebase is designed for flexibility, allowing for easy modification of initial conditions, cosmological parameters (like dark energy density), and simulation run time.



## Getting Started

### Prerequisites

You will need Python 3.x and the necessary libraries. We recommend using a virtual environment and installing dependencies from the `requirements.txt` file.

```bash
pip install -r requirements.txt
```

### Running the Simulation

1. Clone this repository to your local machine:

   ```bash
   git clone [https://github.com/your-username/cosmic-structure-formation.git](https://github.com/your-username/cosmic-structure-formation.git)
   ```

2. Navigate to the project directory:

   ```bash
   cd cosmic-structure-formation
   ```

3. Run the main simulation script:

   ```bash
   python simulation.py
   ```

## Code Structure

* `simulation.py`: The core script that initializes the simulation, runs the time-stepping loop, and handles data output.

* `cosmology.py`: Contains the cosmological parameters and equations of motion.

* `initial_conditions.py`: Generates the initial particle distribution with small density perturbations.

* `requirements.txt`: A list of required Python libraries.

## Contributing

We welcome contributions from the community! Feel free to open an issue or submit a pull request for new features, bug fixes, or improvements to the simulation's performance.

## License

This project is licensed under the MIT License.

## Author

[Duncan Ndaini](https://github.com/wakamaa)