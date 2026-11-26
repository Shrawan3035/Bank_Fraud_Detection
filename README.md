# Bank Fraud Detection System: ML-Based Transaction Risk Analytics

An enterprise-grade financial security platform. Leveraging machine learning models (XGBoost), historical transaction logs, dynamic feature engineering, and a reactive MERN-stack dashboard to assess real-time transaction risk, flag anomalies, and optimize manual review processes.

---

## Executive Summary
The Bank Fraud Detection System is designed to solve real-time financial security and risk management needs. By utilizing an optimized XGBoost classification model trained on millions of transaction records, the platform captures and analyzes absolute monetary transfers and accounting anomalies. The ingestion pipeline processes raw transaction inputs through a Spring Boot REST API, invokes Python-based predictive inference, and pushes live risk assessments to a high-performance React dashboard, enabling sub-second tracking and dynamic fraud alerting.

---

## System Architecture

The platform utilizes a decoupled Machine Learning inference and web presentation design:

```text
                  +-----------------------------------+
                  |          React Frontend           |
                  |     (Vite + React + CSS)          |
                  +-----------------+-----------------+
                                    ^
                                    | REST API (JSON)
                                    v
                  +-----------------+-----------------+
                  |       Spring Boot Server          |
                  |     (Java 21/26 + Spring Web)     |
                  +--------+-----------------+--------+
                           |                 ^
      Spawns inference     |                 | JSON Result
      child process        v                 |
                  +--------+--------+--------+--------+
                  |  Python Prediction Pipeline       |
                  |          (predict.py)             |
                  +-----------------+-----------------+
                                    ^
                                    | Loads Artifact
                                    v
                  +-----------------+-----------------+
                  |    XGBoost Unified Artifact       |
                  |   (best_fraud_model_v2.pkl)       |
                  +-----------------------------------+
```

### Decoupled Service Components
* **Fidelity Dashboard (Frontend/)**: A responsive React SPA engineered with Vite and vanilla CSS styling. Dynamically visualizes three-tier transaction risk assessments (Low Risk, Suspicious, High Risk) based on real-time probabilities.
* **API Gateway & Telemetry Broker (Backend/)**: Spring Boot REST application administering validation logic, bounds checking for anomalous inputs, and spawning Python child processes for machine learning inference.
* **Predictive Inference Engine (Backend/ml_training/)**: Python pipeline that receives JSON payloads, engineered features (e.g. accounting errors, hour-of-day flags), and generates raw probability scores via the XGBoost artifact.
* **Persistence Layer (Artifacts)**: Scalable machine learning artifacts generated via comprehensive Jupyter notebooks and automated retraining scripts (`retrain_model.py`).

---

## Quickstart & Execution

### 1. Run Spring Boot Backend
Navigate to the `Backend` directory and start the server using the bundled Maven Wrapper:
```bash
cd Backend
./mvnw spring-boot:run
```
*(On Windows PowerShell / CMD: `.\mvnw.cmd spring-boot:run`)*

The Spring Boot backend will start on port `5000`:
* Health check: `GET http://localhost:5000/health`
* Prediction: `POST http://localhost:5000/api/predict`

### 2. Run React Frontend
In a separate terminal, navigate to `Frontend`:
```bash
cd Frontend
npm run dev
```
Open `http://localhost:5173` in your browser.

---

## Functional Specifications

### 1. High-Fidelity Risk Canvas Tracking
Implements an interactive visual risk indicator. Real-time probability scores received from the Python inference engine are scaled proportionally to threshold boundaries, rendering smooth, live indicators of transaction risk tiers (Safe, Review, Fraud).

### 2. Stream-Based ML Inference Pipeline
Ingests transaction data packets from the React UI over the `/api/predict` endpoint. Raw user inputs are validated, converted into engineered features (like `sender_error` and `receiver_error`), and fed directly into the XGBoost model to ensure minimal latency.

### 3. Historical Analytics & Model Tuning
Aggregates time-series financial data (`Fraud.csv`) to compile dataset-wide analytics. Uses a strict stratified train/val/test split to select optimal decision thresholds that achieve >90% recall while maximizing precision against heavily imbalanced financial data.

### 4. Event-Driven Alerting Engine
Monitors live probability scores against pre-configured decision thresholds (e.g., 90.08%). If limits are exceeded, or if input amounts grossly violate out-of-distribution training limits, the backend triggers real-time alerts and manual review recommendations to the user dashboard for immediate response.
