# **Cars Comparator: Agentic AI**

Bridging the gap between raw automotive data and intelligent consumer choice.

This project is an AI-enhanced vehicle analyzer delivering smart recommendations, real-time performance benchmarking, long-term financial forecasting, and a self-learning conversational intelligence layer.

---

### **📋 Table of Contents**
* [Overview](#-overview)
* [Core Features](#-core-features)
* [System Architecture](#-system-architecture)
* [Project Structure](#-project-structure)

---

### **📌 Overview**
Designed to modernize digital automotive retail and market research, **Cars Comparator: Agentic AI** serves as a comprehensive digital companion for high-fidelity vehicle analysis. Moving far beyond static spreadsheets, it provides prospective buyers, fleet managers, and automotive analysts with data-driven insights, side-by-side performance benchmarks, and automated PDF reporting to finalize critical purchasing decisions.

---

### **🚀 Core Features**
* **Comparative Analytics Module**: Instantly generates comparative data visualizations including Radar Charts for multi-dimensional stat overlays, Gauge Indicators for performance metrics, and Bar Graphs for easy spec mapping.
* **Enterprise Reporting**: Exports high-resolution, customized PDF reports generated dynamically via ReportLab for offline evaluation or client presentations.
* **Algorithmic Recommendation Engine**: A mathematical decision-support system that processes user-defined constraints (budget caps, performance weighting, fuel type preferences) and calculates compatibility indexes to surface optimal vehicle matches.
* **Total Cost of Ownership (TCO) Forecasting**: Projects long-term financial impacts by calculating life variables including daily transit distances, regional fuel/electricity pricing, scheduled maintenance cycles, and insurance premiums.
* **Predictive Depreciation Modeling**: Estimates real-world vehicle resale values across a 5-year lifecycle, automatically adjusting baseline slopes based on engineering specs like displacement and horsepower.
* **Self-Optimizing Conversational AI**: An integrated chatbot that learns from user interactions, capturing unrecognized queries into a local JSON storage matrix to expand its knowledge base without requiring cloud-dependent retraining.

---

### **🏗️ System Architecture**
The application follows a modular, local-first architecture:
* **UI Framework**: Streamlit (Interactive, reactive data rendering).
* **Data Processing**: Pandas, NumPy.
* **Visualization**: Matplotlib.
* **Document Architecture**: ReportLab (Dynamic vector PDF publishing).
* **Persistence Layer**: Local structured JSON.


### **📁 Project Structure**
```text
├── venv/                   # Isolated Python virtual environment
├── .env                    # Local runtime environment variables (git-ignored)
├── app.py                  # Main application execution & UI logic
├── learned_questions.json  # Dynamic, self-optimizing chatbot knowledge base
├── requirements.txt        # Explicit third-party project dependencies
└── README.md               # Project documentation

⚙️ Installation & Usage

1. Clone the Environment
git clone https://github.com/somya462/cars-comparator-agentic-ai.git
cd cars-comparator-agentic-ai

2. Set Up the Virtual Environment
Create the environment:
python -m venv venv

Activate the environment:

Windows: venv\Scripts\activate

macOS/Linux: source venv/bin/activate

3. Dependency Provisioning
pip install -r requirements.txt

4. Initialize the Platform
streamlit run app.py
