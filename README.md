# 🌉 Bridge Health – Structural Health Monitoring System

## 📌 About the Project

**Bridge Health** is a web-based **Structural Health Monitoring System** designed to monitor the condition of a bridge using sensor data.

The system currently monitors two important parameters:

* 🌡️ **Temperature**
* 📳 **Vibration**

The sensor values are simulated by the Flask backend for demonstration purposes. The data is continuously sent to the dashboard, where it is displayed using numerical values and graphical visualization.

The system also analyzes the sensor values and generates an alert when abnormal conditions are detected.

---

## 🎯 Objective

The main objective of Bridge Health is to provide a simple and effective system for monitoring bridge conditions and identifying potential structural risks at an early stage.

The project aims to:

* Monitor bridge temperature.
* Monitor bridge vibration.
* Display sensor readings through a dashboard.
* Analyze sensor values automatically.
* Detect abnormal conditions.
* Generate structural risk alerts.
* Maintain sensor reading logs.
* Allow users to download sensor logs as CSV.

---

## ⚙️ How the System Works

```text
Sensor Data
     ↓
Flask Backend
     ↓
/data API
     ↓
Web Dashboard
     ↓
Temperature & Vibration Analysis
     ↓
Bridge Status
     ↓
SAFE / STRUCTURAL RISK
```

The Flask backend generates simulated temperature and vibration values.

The frontend requests the sensor data through the `/data` API and displays the values on the dashboard.

The system then checks the values against predefined thresholds.

### Current Alert Conditions

```text
Temperature > 50°C
        OR
Vibration > 10
        ↓
STRUCTURAL RISK DETECTED
```

Otherwise:

```text
Temperature ≤ 50°C
        AND
Vibration ≤ 10
        ↓
BRIDGE STATUS: SAFE
```

---

## ✨ Main Features

### 1. 📊 Monitoring Dashboard

The main dashboard displays:

* Current temperature
* Current vibration
* Temperature graph
* Vibration graph
* Bridge health status
* System connection status
* Current date and time

---

### 2. 🌡️ Temperature Monitoring

The system receives temperature readings from the backend and displays them in:

* Numerical format
* Line graph
* Sensor history

A temperature value above **50°C** triggers a structural risk warning in the current demonstration logic.

---

### 3. 📳 Vibration Monitoring

The system monitors simulated vibration values.

A vibration value above **10** triggers a structural risk warning.

---

### 4. 🚨 Automatic Alert System

The dashboard automatically changes its status based on sensor readings.

#### Normal Condition

```text
SYSTEM ONLINE - DATA RECEIVING

Bridge Status: SAFE
```

#### Risk Condition

```text
WARNING: STRUCTURAL RISK DETECTED

⚠ ALERT: Bridge Health Risk!
```

#### Connection Failure

```text
SYSTEM OFFLINE - CONNECTION LOST
```

---

### 5. 📈 Real-Time Graph

The dashboard uses **Chart.js** to visualize temperature and vibration readings.

The graph maintains the latest sensor readings and updates when new data is received.

---

### 6. 📋 Sensor Logs

The project includes a separate sensor log page.

Users can:

* View previous readings
* Search sensor logs
* Check SAFE/DANGER status
* Download logs as CSV
* Delete stored logs

---

## 🛠️ Technologies Used

### Backend

* Python
* Flask
* Flask REST API

### Frontend

* HTML5
* CSS3
* JavaScript
* Chart.js

### Data Storage

* Browser Local Storage for sensor logs

### Development Tools

* Visual Studio Code
* Git
* GitHub

---

## 📂 Project Structure

```text
bridgehealth/
│
├── backend/
│   └── app.py
│
├── dashboard/
│   ├── index.html
│   ├── logs.html
│   └── bridge.jpg
│
└── README.md
```

---

## 🔌 API

### Get Sensor Data

```http
GET /data
```

### Example Response

```json
{
    "temperature": 42.56,
    "vibration": 7.34
}
```

The values are currently generated using simulated sensor data for project demonstration.

---

## 🚀 How to Run the Project

### Step 1: Open the Project

Open the `bridgehealth` folder in VS Code.

### Step 2: Open Terminal

Go to the backend folder:

```bash
cd backend
```

### Step 3: Install Flask

```bash
pip install flask
```

### Step 4: Run the Backend

```bash
python app.py
```

The Flask server will start locally.

### Step 5: Open the Dashboard

Open the URL shown by Flask in your browser.

The Bridge Health dashboard will be displayed.

---

## 📊 Dashboard Components

| Component     | Purpose                               |
| ------------- | ------------------------------------- |
| Temperature   | Displays current bridge temperature   |
| Vibration     | Displays current vibration level      |
| Sensor Graph  | Visualizes sensor readings            |
| System Status | Shows backend connection status       |
| Alert         | Displays structural risk warning      |
| Date & Time   | Shows current system time             |
| Sensor Logs   | Stores and displays previous readings |
| CSV Download  | Downloads sensor records              |

---

## 🔐 Current System Limitations

This version uses **simulated sensor values** instead of physical IoT sensors.

The current project monitors:

* Temperature
* Vibration

It does not currently include physical crack, pressure, humidity, or strain sensors.

These can be added as future extensions.

---

## 🚀 Future Enhancements

The system can be expanded with additional structural monitoring capabilities such as:

* 🔍 AI-based crack detection using computer vision
* 🌡️ Physical temperature sensors
* 📳 Physical vibration sensors
* ⚖️ Pressure/load sensors
* 💧 Humidity sensors
* 📏 Strain sensors
* 📡 IoT-based real-time sensor communication
* ☁️ Cloud data storage
* 📱 Mobile application
* 🤖 AI-based structural risk prediction
* 📍 GPS-based bridge monitoring
* 🔔 SMS/email emergency notifications
* 📊 Advanced historical analytics

---

## 🎓 Project Purpose

Bridge Health demonstrates how **web development, sensor data simulation, REST APIs, data visualization, and automated alerts** can be combined to create a structural health monitoring application.

The project provides a foundation that can later be connected to real IoT sensors and advanced AI-based structural analysis systems.

---

## ⚠️ Disclaimer

This project is an **academic/prototype system** using simulated sensor data. The displayed thresholds and alerts are for demonstration purposes and should not be used as a substitute for professional structural engineering inspection or safety decisions.

---

## 👩‍💻 Project Status

**Current Version:** Prototype

**Monitoring Parameters:**

* Temperature
* Vibration

**Backend:** Flask

**Frontend:** HTML, CSS, JavaScript

**Visualization:** Chart.js

**Data Source:** Simulated sensor data
