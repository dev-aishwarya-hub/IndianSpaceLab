# 🌡️ Heat Wave Vulnerability & Ground-Level Assessment GIS Platform

An advanced, interactive spatial assessment tool and GIS platform designed to monitor, analyze, and visualize microclimate heat wave risks for socio-economically vulnerable urban demographics—including construction workers, street vendors, agricultural laborers, elderly residents, and slum dwellers.

---

## 📌 Executive Summary

Urban heat islands (UHIs) and extreme heat wave events disproportionately affect vulnerable populations who work outdoors or live in inadequate shelter with limited cooling infrastructure. Standard meteorological forecasts measure city-wide ambient temperatures, often failing to capture localized microclimate exposure and hyper-local human vulnerability.

This platform bridges that gap by integrating **automated geocoding**, **live regional telemetry**, **GIS satellite imagery**, and a **multi-factor vulnerability index algorithm** to convert raw environmental inputs into actionable geospatial intelligence for emergency response, resource distribution, and climate mitigation.

---

## 🔥 Key Platform Features

### 📡 1. Automated Location Search & Geocoding
* **No Manual Coordinates Needed:** Users simply input a place or neighborhood name (e.g., *"Muradnagar"*, *"Connaught Place"*, *"Bhopal"*), and the system automatically queries OpenStreetMap's Nominatim engine to resolve exact latitude and longitude values.
* **Instant Map Focus:** Dynamically flies and zooms the map view smoothly to the selected location with high precision.

### 🌤️ 2. Real-Time Meteorological Telemetry
* **Live Temperature Fetching:** Integrates directly with Open-Meteo's weather forecasting API to retrieve live ambient temperature (°C) for any searched coordinate instantly.
* **Dynamic Form Auto-Fill:** Automatically populates local field survey inputs with live weather data, reducing manual data entry errors.

### 🗺️ 3. High-Definition GIS Satellite Visualization
* **ESRI World Imagery Layer:** Replaces standard 2D vector maps with high-resolution aerial satellite imaging to evaluate ground terrain, urban density, and surface characteristics.
* **CartoDB Voyager Labels:** Overlays clean, dark, high-contrast typography and street names directly onto satellite tiles for high readability.

### 📊 4. Thermal Heat Intensity & Risk Mapping
* **Dynamic Leaflet Heatmaps:** Generates a real-time thermal gradient overlay across data points to visually highlight dangerous heat clusters.
* **Color-Coded Severity Markers:**
  * 🔴 **Severe Risk ($\ge 42^\circ\text{C}$):** High intensity, triggering emergency alert status.
  * 🟠 **Moderate Risk ($38^\circ\text{C} - 41.9^\circ\text{C}$):** Requires hydration and shading interventions.
  * 🟢 **Low Risk ($< 38^\circ\text{C}$):** Standard ambient monitoring status.

### 👥 5. Target Vulnerability Indexing
Allows field teams to assess and log specific high-risk target demographics:
* Construction & Outdoor Laborers
* Street Vendors & Informal Market Traders
* Agricultural Workers
* Elderly Residents
* Dense Slum & Informal Settlement Dwellers

---

## 🏗️ Architecture & Technology Stack

| Layer | Technology Used | Description |
| :--- | :--- | :--- |
| **Frontend Framework** | HTML5, CSS3 (Modern Flexbox/Grid) | Custom dark-mode UI with high-contrast panel controls |
| **Typography & Styling** | Inter Font Family, CSS Backdrop Blur | Clean, modern glassmorphism terminal interface |
| **Mapping Core** | Leaflet.js v1.9.4 | Open-source JavaScript GIS interactive map renderer |
| **Heatmap Engine** | Leaflet.heat | Dynamic Canvas-based thermal heatmap plugin |
| **Satellite Imagery** | ESRI ArcGIS World Imagery | High-resolution aerial imagery tiles |
| **Geocoding API** | OpenStreetMap Nominatim API | Converts location names to geographical coordinates |
| **Weather API** | Open-Meteo Weather API | Retrieves real-time meteorological metrics |

---

## 📂 Repository Structure

```text
heat-wave-tracker/
├── index.html        # Main HTML layout, GIS map canvas, and styling
├── app.js            # Core JavaScript logic, API integration, and map plotting
├── README.md         # Comprehensive project documentation
└── .gitignore        # Ignores sensitive environment variables and local configs
