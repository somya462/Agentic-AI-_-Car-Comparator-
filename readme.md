# Cars Comparator: Agentic AI

An AI-enhanced vehicle analyzer bridging data and consumer choice through smart recommendations, performance benchmarking, financial forecasting, and a self-learning chatbot.

## Table of Contents
- [Overview](#overview)
- [Core Features](#core-features)
- [System Architecture & Stack](#system-architecture--stack)
- [Project Structure](#project-structure)
- [Installation & Usage](#installation--usage)

## Overview
Designed to modernize digital automotive retail and market research, this application serves as a comprehensive digital companion for vehicle analysis. It provides prospective buyers and analysts with data-driven insights, side-by-side performance metrics, and automated reporting to facilitate informed decision-making.

## Core Features

* **Comparative Analytics Module:** Execute side-by-side vehicle comparisons with automated generation of visual performance metrics, including radar charts, gauge indicators, and comparative bar graphs. Includes functionality to export detailed analysis reports as customized PDF documents.
* **Algorithmic Recommendation Engine:** A decision support system that processes user-defined constraints—such as budget thresholds, performance priorities, and fuel type preferences—to calculate, score, and rank optimal vehicle matches.
* **Total Cost of Ownership (TCO) Forecasting:** A financial modeling tool that projects comprehensive 5-year ownership costs. The model accounts for customizable variables including daily transit distance, localized fuel pricing, projected maintenance, insurance premiums, and vehicle depreciation.
* **Depreciation Modeling:** Predictive analytics to estimate vehicle resale value over a 5-year lifecycle. The algorithm dynamically adjusts baseline depreciation rates based on engine displacement and horsepower output.
* **Self-Optimizing Conversational AI:** An integrated chatbot assistant capable of processing automotive queries. The system utilizes a continuous learning loop, writing unrecognized user-provided answers to local JSON storage to expand its knowledge base over time.

## System Architecture & Stack

* **Application Framework:** Streamlit
* **Data Processing & Analytics:** Pandas, NumPy
* **Data Visualization:** Matplotlib
* **Document Generation:** ReportLab
* **Data Persistence:** JSON (Local File System)

## Project Structure

```text
.
├── venv/                       # Python virtual environment (isolated dependencies)
├── .env                        # Local environment variables (excluded from version control)
├── app.py                      # Core application logic and user interface routing
├── learned_questions.json      # Dynamic knowledge base for the conversational AI
├── requirements.txt            # Explicit definitions of project dependencies
└── README.md                   # Project documentation