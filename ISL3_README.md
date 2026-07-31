# 🚁 Autonomous Guidance & Control System Dashboard

An interactive simulation and visualization dashboard for **Drone PID Altitude Control** and **Autonomous Boat Path Tracking** subject to environmental disturbances (wind and water currents). Built with **Python**, **Streamlit**, and **Matplotlib**.

---

## 📌 Features

### 1. 🛸 Task 1: Drone Altitude PID Control
- **Dynamic Physics Engine:** Simulates 1D drone motion under gravity, motor thrust, and sudden wind forces.
- **Wind Disturbance Injection:** Evaluates system response and rejection when wind is introduced at $t = 6\text{s}$.
- **Live Gain Tuning:** Adjust Proportional ($K_p$), Derivative ($K_d$), and Integral ($K_i$) gains via real-time sliders.

### 2. 🚤 Task 2: Autonomous Boat Guidance & Path Tracking
- **Trajectory Following:** Tracks a desired sinusoidal trajectory across continuous waypoints.
- **2D Current Vectors:** Simulates cross-current forces ($Current_X$, $Current_Y$) acting on the hull.
- **Feedback Compensation:** Demonstrates path correction algorithms under clean and turbulent water conditions.

### 3. ♾️ Creative Bonus: Figure-Eight Trajectory Control
- **Parametric Motion:** Autonomous tracking of a Lemniscate (Figure-8) spatial path.
- **2D PD Controller:** Closed-loop position correction under constant crosswind vector disturbance.

---

## 🛠️ Tech Stack

- **Language:** Python 3.x
- **UI Framework:** Streamlit
- **Numerical Computations:** NumPy
- **Data Visualization:** Matplotlib

---

## 🚀 Getting Started Locally

### Prerequisites

Ensure you have Python installed on your machine.

### Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/drone-guidance-control-dashboard.git](https://github.com/your-username/drone-guidance-control-dashboard.git)
   cd drone-guidance-control-dashboard
