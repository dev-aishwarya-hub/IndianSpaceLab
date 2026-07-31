# 🛰️ CanSat Ground Control Station (GCS) with AI Assistant

A modern, web-based Ground Control Station (GCS) designed for real-time CanSat telemetry monitoring, data visualization, GPS path tracking, and AI-driven mission analysis.

---

## 📌 Project Overview

The **CanSat Ground Control Station** provides flight controllers and mission teams with an interactive dashboard to monitor simulated or live telemetry streams across various mission phases (*Launch*, *Ascent*, *Descent*, *Landing*). 

It features built-in data visualization, live geographic tracking, error code diagnostics, high-resolution chart exports, raw CSV logging, and an AI Mission Assistant.

---

## Key Features

| Feature | Description |
| :--- | :--- |
| **🚀 Real-Time Telemetry Stream** | Tracks Altitude, Pressure, Temperature, Descent Speed, Battery Voltage, Payload Humidity, and Solar Power. |
| **📊 Dynamic Visualizations** | Real-time multi-axis charting powered by **Chart.js**. |
| **🗺️ Live GPS Tracking** | Spatial coordinate plotting and flight path history using **Leaflet.js** & OpenStreetMap. |
| **🤖 AI Mission Assistant** | Context-aware mission status queries, health checks, and anomaly reports (with built-in local fallback engine). |
| **🚨 System Diagnostics** | Automated out-of-range detection and error code flagging. |
| **💾 Export Capabilities** | Export raw telemetry logs to **CSV** and export graph captures to **PNG**. |
| **🔄 Complete System Reset** | Single-click state wipe to reset metrics, charts, map routes, and logs for new launches. |

---

## 🛠️ Tech Stack

* **Frontend:** HTML5, CSS3 (Variables & CSS Grid Layout)
* **Logic Engine:** Vanilla JavaScript (ES6+)
* **Charting Library:** [Chart.js](https://www.chartjs.org/) (v4.x)
* **Mapping Engine:** [Leaflet.js](https://leafletjs.com/) (v1.9.4) & OpenStreetMap
* **AI Engine:** Anthropic Claude API (with offline local fallback processor)

---

## 📂 Project Structure

```text
cansat-gcs/
│
├── index.html     # Dashboard layout, UI components, and panel containers
├── script.js      # Telemetry logic, Chart/Map instances, AI integration & export handlers
└── README.md      # Repository documentation
