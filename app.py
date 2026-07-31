import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# Page Configuration
st.set_page_config(page_title="Autonomous System Control Lab", layout="wide")

st.title("🚁 Guidance & Control System Dashboard")
st.markdown("Designed for **Drone PID Altitude Control** & **Boat Trajectory Guidance**.")

# Sidebar Navigation
task = st.sidebar.radio("Select Simulation Task", [
    "Task 1: Drone Altitude Control", 
    "Task 2: Autonomous Boat Guidance", 
    "Bonus: Figure-8 Drone Tracking"
])

# ==========================================
# TASK 1: DRONE ALTITUDE CONTROL
# ==========================================
if task == "Task 1: Drone Altitude Control":
    st.header("Task 1: Altitude Feedback & Wind Disturbance")
    
    st.sidebar.subheader("Controller Gains & Disturbances")
    Kp = st.sidebar.slider("Proportional Gain (Kp)", 0.0, 50.0, 15.0, 0.5)
    Kd = st.sidebar.slider("Derivative Gain (Kd)", 0.0, 30.0, 8.0, 0.5)
    Ki = st.sidebar.slider("Integral Gain (Ki)", 0.0, 10.0, 2.0, 0.1)
    wind = st.sidebar.slider("Wind Disturbance Force (N)", 0.0, 10.0, 3.0, 0.5)
    
    dt = 0.05
    t_max = 15.0
    times = np.arange(0, t_max, dt)
    target_alt = 10.0
    
    altitude, velocity, integral_error, prev_error = 0.0, 0.0, 0.0, 0.0
    altitudes = []
    
    for t in times:
        w = wind if t >= 6.0 else 0.0  # Wind turns on after t = 6s
        
        error = target_alt - altitude
        integral_error += error * dt
        derivative_error = (error - prev_error) / dt
        prev_error = error
        
        u = (Kp * error) + (Ki * integral_error) + (Kd * derivative_error)
        
        accel = u - 9.81 - w
        velocity += accel * dt
        altitude += velocity * dt
        
        if altitude < 0:
            altitude, velocity = 0, 0
            
        altitudes.append(altitude)
        
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(times, altitudes, label="Drone Altitude", color="#1f77b4", linewidth=2)
    ax.axhline(target_alt, color="red", linestyle="--", label="Target Altitude (10m)")
    ax.axvline(6.0, color="gray", linestyle=":", label="Wind Start (t = 6s)")
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Altitude (m)")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend()
    
    st.pyplot(fig)

# ==========================================
# TASK 2: BOAT GUIDANCE
# ==========================================
elif task == "Task 2: Autonomous Boat Guidance":
    st.header("Task 2: Path Following & Water Current Handling")
    
    col1, col2 = st.columns(2)
    with col1:
        kp = st.sidebar.slider("Path Gain (Kp)", 0.1, 10.0, 3.0, 0.1)
        kd = st.sidebar.slider("Damping Gain (Kd)", 0.0, 5.0, 1.5, 0.1)
    with col2:
        current_x = st.sidebar.slider("Water Current X", -2.0, 2.0, 0.5, 0.1)
        current_y = st.sidebar.slider("Water Current Y", -2.0, 2.0, 1.0, 0.1)
        
    dt = 0.1
    times = np.arange(0, 20, dt)
    x_des = times
    y_des = 5 * np.sin(0.5 * times)
    
    x_b, y_b, vx_b, vy_b = 0.0, 0.0, 0.0, 0.0
    x_path, y_path = [], []
    prev_ey = 0.0
    
    for i, t in enumerate(times):
        ex = x_des[i] - x_b
        ey = y_des[i] - y_b
        
        dey = (ey - prev_ey) / dt
        prev_ey = ey
        
        ax = 1.0 + kp * ex - current_x
        ay = (kp * ey) + (kd * dey) - current_y
        
        vx_b += ax * dt
        vy_b += ay * dt
        x_b += vx_b * dt
        y_b += vy_b * dt
        
        x_path.append(x_b)
        y_path.append(y_b)
        
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.plot(x_des, y_des, "b--", label="Target Trajectory")
    ax.plot(x_path, y_path, "g-", label="Actual Boat Path")
    ax.set_xlabel("X Position (m)")
    ax.set_ylabel("Y Position (m)")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend()
    
    st.pyplot(fig)

# ==========================================
# BONUS TASK: FIGURE-8 TRAJECTORY
# ==========================================
else:
    st.header("Bonus Task: Figure-Eight Trajectory Tracking")
    
    Kp = st.sidebar.slider("Track Gain Kp", 1.0, 10.0, 4.0, 0.5)
    Kd = st.sidebar.slider("Track Gain Kd", 0.0, 5.0, 2.0, 0.2)
    
    dt = 0.05
    t = np.arange(0, 4 * np.pi, dt)
    a = 10
    x_ref = a * np.sin(t)
    y_ref = a * np.sin(t) * np.cos(t)
    
    x, y, vx, vy = 0.0, 0.0, 0.0, 0.0
    x_t, y_t = [], []
    pex, pey = 0.0, 0.0
    
    for i in range(len(t)):
        ex = x_ref[i] - x
        ey = y_ref[i] - y
        dex = (ex - pex) / dt
        dey = (ey - pey) / dt
        pex, pey = ex, ey
        
        ax = (Kp * ex) + (Kd * dex) + 0.5
        ay = (Kp * ey) + (Kd * dey) - 0.3
        
        vx += ax * dt
        vy += ay * dt
        x += vx * dt
        y += vy * dt
        
        x_t.append(x)
        y_t.append(y)
        
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.plot(x_ref, y_ref, "r--", label="Desired Lemniscate")
    ax.plot(x_t, y_t, "b-", label="Tracked Path")
    ax.axis("equal")
    ax.grid(True, linestyle="--", alpha=0.6)
    ax.legend()
    
    st.pyplot(fig)mlit