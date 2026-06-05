# 🌦️ Multi-Agent Weather Intelligence System

## 📌 Project Overview

The Multi-Agent Weather Intelligence System is an AI-powered weather forecasting application built using CrewAI, Gemini, Streamlit, and OpenWeatherMap API.

The application uses multiple AI agents collaborating together to provide weather insights. One agent retrieves real-time weather information from a weather API, while another agent analyzes the weather data and generates meaningful descriptions, recommendations, and activity suggestions using Google's Gemini model.

This project demonstrates Agentic AI concepts such as:

* Multi-Agent Collaboration
* Tool Usage
* Agent Communication
* Sequential Task Execution
* Real-Time API Integration
* LLM-Powered Analysis

---

## 🚀 Features

### 🌦️ Real-Time Weather Retrieval

* Fetches live weather information using OpenWeatherMap API.
* Retrieves:

  * Temperature
  * Humidity
  * Wind Speed
  * Weather Condition

### 🤖 Multi-Agent Architecture

The application consists of two collaborating AI agents:

#### Agent 1: Weather Data Analyst

Responsibilities:

* Accept user location input.
* Call the Weather API.
* Retrieve and validate weather information.
* Pass structured weather data to the next agent.

#### Agent 2: Weather Intelligence Specialist

Responsibilities:

* Analyze weather information.
* Generate weather summaries.
* Provide travel recommendations.
* Suggest outdoor activities.
* Generate user-friendly weather insights.

### 💎 Gemini Integration

* Uses Google's Gemini model for intelligent weather interpretation.
* Converts raw weather data into natural language explanations.

### 🎨 Streamlit Dashboard

* Interactive user interface.
* Location search functionality.
* Agent workflow visualization.
* Weather intelligence reports.

---

## 🏗️ System Architecture


User Input
    │
    ▼
Weather Data Agent
    │
    ▼
OpenWeatherMap API
    │
    ▼
Weather Data
    │
    ▼
Weather Intelligence Agent
    │
    ▼
Gemini Model
    │
    ▼
Weather Analysis Report
    │
    ▼
Streamlit Dashboard


---

## 🛠️ Technologies Used

### Backend

* Python
* CrewAI
* Gemini API
* OpenWeatherMap API

### Frontend

* Streamlit

### AI & Agent Framework

* CrewAI
* Gemini

### Environment Management

* Python Dotenv

---


## ⚙️ Installation

### Clone Repository

```bash
git clone <repository-url>
cd weather_agents
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Required Packages

```bash
pip install crewai
pip install streamlit
pip install requests
pip install python-dotenv
pip install litellm
pip install google-generativeai
```

---

## 🔄 Workflow

### Step 1

User enters a location.

Example:

```text
Hyderabad
```

### Step 2

Weather Data Agent retrieves weather information from OpenWeatherMap API.

### Step 3

Structured weather data is passed to the Weather Intelligence Agent.

### Step 4

Gemini analyzes the weather information.

### Step 5

The application generates:

* Weather Summary
* Activity Suggestions
* Travel Recommendations
* Weather Insights

### Step 6

Results are displayed in the Streamlit dashboard.

---

## 🎯 Learning Outcomes

This project helped in understanding:

* CrewAI Agent Development
* Agent Collaboration
* Tool Integration
* Gemini API Usage
* Weather API Integration
* Streamlit Dashboard Development
* AI-Powered Automation
* Multi-Agent Systems

---

## 🔮 Future Enhancements

* 7-Day Weather Forecast
* Weather Trend Charts
* Interactive Maps
* Voice-Based Weather Queries
* Historical Weather Analysis
* Weather Alerts and Notifications
* Multi-City Comparison Dashboard
* Weather Report Export (PDF)

---

## 👨‍💻 Author

Kavyasree

Final Year B.Tech (Computer Science and Engineering)

Interests:

* Artificial Intelligence
* Agentic AI
* Machine Learning
* Cybersecurity
* Full Stack Development
