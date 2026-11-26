# -*- coding: utf-8 -*-
"""
Part 1 of the Technical Interview Dossier:
- Cover Page
- Section 1: Project at a Glance
- Section 2: Project Story — From Problem to Solution
- Section 3: Complete System Workflow
- Section 4: System Architecture
- Section 5: Technology Stack — Why Each Technology?
- Section 6: Project Folder Structure
- Section 7: Frontend Deep Dive
- Section 8: Backend Deep Dive
"""

def get_cover_page():
    return """
    <div class="cover-page">
        <div class="cover-header">
            <span class="cover-badge">Confidential Technical Dossier & Interview Guide</span>
            <h1 class="cover-title">Bank Fraud Detection System</h1>
            <p class="cover-subtitle">Machine Learning Transaction Risk Analytics & Enterprise Architecture</p>
        </div>

        <div class="cover-meta-grid">
            <div class="cover-meta-item">
                <strong>Project Type</strong>
                <span>Full-Stack AI/ML Financial Security Platform</span>
            </div>
            <div class="cover-meta-item">
                <strong>Target Role</strong>
                <span>Software Engineer / Java Backend / Full-Stack / ML Systems</span>
            </div>
            <div class="cover-meta-item">
                <strong>Core Stack</strong>
                <span>React 18 + Vite | Spring Boot 3 (Java 21/26) | Python 3 + XGBoost</span>
            </div>
            <div class="cover-meta-item">
                <strong>Document Purpose</strong>
                <span>Comprehensive Technical Mastery & Cross-Examination Defense</span>
            </div>
        </div>

        <div style="background: rgba(15, 23, 42, 0.6); border: 1px solid rgba(59, 130, 246, 0.3); border-radius: 6px; padding: 18px;">
            <h3 style="color: #60a5fa; margin-top: 0; margin-bottom: 8px; font-size: 11pt;">Executive Technical Summary</h3>
            <p style="color: #cbd5e1; font-size: 8.8pt; line-height: 1.5; margin: 0; text-align: left;">
                This dossier provides a 360-degree, interview-ready breakdown of the Bank Fraud Detection System. 
                Engineered with a high-fidelity React frontend, an enterprise-grade Spring Boot 3 gateway, and an 
                optimized XGBoost classification engine trained on over 6.36 million financial records, the system 
                delivers sub-second, multi-tier risk classification (Safe, Suspicious, Fraud) while solving complex 
                challenges in class imbalance (730:1 ratio), process I/O streaming, and distributed service decoupling.
            </p>
        </div>

        <div class="cover-footer">
            <div>
                <strong>Author / Candidate:</strong> Software Engineer Candidate<br>
                <strong>Version:</strong> 2.0 (Spring Boot & XGBoost Unified)
            </div>
            <div style="text-align: right;">
                <strong>Classification:</strong> Master Technical Interview Guide<br>
                <strong>Date:</strong> 2026 Edition
            </div>
        </div>
    </div>
    """

def get_section_1():
    return """
    <h1><span class="section-num">01</span> Project at a Glance</h1>
    <p>A comprehensive high-level summary of the Bank Fraud Detection System designed for instant recall during executive, architectural, and behavioral interview screening.</p>

    <table>
        <tr>
            <th style="width: 25%;">Attribute</th>
            <th style="width: 75%;">Project Implementation Details</th>
        </tr>
        <tr>
            <td><strong>Project Name</strong></td>
            <td><strong>Bank Fraud Detection System: ML-Based Transaction Risk Analytics</strong></td>
        </tr>
        <tr>
            <td><strong>Domain</strong></td>
            <td>Financial Technology (FinTech), Banking Security, Real-Time Fraud Prevention, Applied Machine Learning</td>
        </tr>
        <tr>
            <td><strong>Problem Statement</strong></td>
            <td>
                High-volume electronic financial transfers (transfers, cash-outs, payments) suffer from sophisticated fraud that rules-based engines fail to detect in real time. Banks face millions in unauthorized transfers while struggling with alert fatigue caused by false positives.
            </td>
        </tr>
        <tr>
            <td><strong>Proposed Solution</strong></td>
            <td>
                An end-to-end, decoupled predictive platform that captures live transaction parameters, runs row-level dynamic accounting anomaly feature engineering (sender/receiver discrepancies), evaluates risk via a retrained XGBoost model, and visualizes confidence metrics on an interactive analyst dashboard.
            </td>
        </tr>
        <tr>
            <td><strong>Target Users</strong></td>
            <td>Bank Fraud Analysts, Risk Compliance Officers, Financial Crime Investigators, Tier-1 Support Teams.</td>
        </tr>
        <tr>
            <td><strong>Frontend Tech Stack</strong></td>
            <td>React 18.3, Vite 5.4, Vanilla CSS3 (Custom Design System, Glassmorphic Dashboard, CSS Keyframes).</td>
        </tr>
        <tr>
            <td><strong>Backend Tech Stack</strong></td>
            <td>Spring Boot 3.3.4, Java 21/26, Spring Web MVC, Jakarta Validation, Jackson JSON, Maven 3.9 + Wrapper.</td>
        </tr>
        <tr>
            <td><strong>ML / Inference Engine</strong></td>
            <td>Python 3.14, XGBoost 3.4 (`XGBClassifier`), NumPy, Pandas, Scikit-Learn, Joblib binary serialization.</td>
        </tr>
        <tr>
            <td><strong>Dataset & Training</strong></td>
            <td>PaySim Financial Dataset (`Fraud.csv`, 6,362,620 transactions, 8,213 frauds). Extreme class imbalance handled via `scale_pos_weight` (~730.0). Stratified 60/20/20 train/val/test split.</td>
        </tr>
        <tr>
            <td><strong>Decision Threshold</strong></td>
            <td>Optimal threshold calculated at <strong>0.900752</strong> (via Precision-Recall curve targeting &ge;90% recall while maximizing precision against untouched test data).</td>
        </tr>
        <tr>
            <td><strong>Architecture Pattern</strong></td>
            <td>Decoupled 3-Tier Micro-Architecture: Presentation Layer (SPA) &harr; REST API Gateway (Spring Boot) &harr; Low-Latency Process Inference Engine (Python/XGBoost).</td>
        </tr>
        <tr>
            <td><strong>Security & Bounds</strong></td>
            <td>Input sanitization, strict boundary checking (Transaction Hour 0-23, non-negative amounts, realistic upper bounds check against training p99 values), strict CORS policies.</td>
        </tr>
    </table>

    <div class="stat-grid">
        <div class="stat-card">
            <div class="stat-value">6.36M+</div>
            <div class="stat-label">Training Records</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">0.9008</div>
            <div class="stat-label">Optimal Threshold</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">&lt; 100ms</div>
            <div class="stat-label">Inference Latency</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">3 Tiers</div>
            <div class="stat-label">Risk Categorization</div>
        </div>
    </div>

    <div class="callout callout-interview">
        <div class="callout-title">30-Second Elevator Pitch (Memorize for Interviews)</div>
        <p>
            <em>"My project is an enterprise-grade Bank Fraud Detection System designed to analyze and flag high-risk transactions in sub-second time. It features a reactive React dashboard for financial analysts, a Spring Boot 3 REST API gateway that validates input integrity, and an XGBoost machine learning engine trained on over 6.3 million transactions. The system dynamically computes ledger discrepancies—such as sender and receiver balance errors—to detect subtle fraud patterns. The key technical challenge was handling extreme class imbalance (a 730-to-1 non-fraud ratio) and ensuring zero-deadlock asynchronous inter-process communication between the Java backend and the Python inference engine."</em>
        </p>
    </div>
    """

def get_section_2():
    return """
    <h1><span class="section-num">02</span> Project Story — From Problem to Solution</h1>

    <h2>The Real-World Financial Crisis</h2>
    <p>
        In modern digital banking, cross-border wires, instant account transfers (e.g., FedNow, UPI, SEPA), and merchant cash-outs move billions of dollars daily. Fraudsters exploit these systems using credential stuffing, SIM swapping, mule accounts, and business email compromise (BEC).
    </p>

    <h3>Why Existing Solutions Fail</h3>
    <ul>
        <li>
            <strong>Static Rule Engines:</strong> Traditional banking rule engines evaluate crude thresholds (e.g., <em>"flag all transactions over $10,000"</em>). Criminals easily circumvent this by "smurfing" or "structuring" transactions into amounts of $9,800 or $4,950.
        </li>
        <li>
            <strong>High False Positive Rates:</strong> Rule engines generate massive false-positive alerts (>95%), overwhelming fraud investigation teams and creating immense friction for legitimate customers whose cards get blocked improperly.
        </li>
        <li>
            <strong>Ignoring Account Ledger Continuity:</strong> Fraudulent transfers consistently leave subtle balance inconsistencies—for example, when an attacker drains an account and the balance suddenly drops to zero, or where the destination balance doesn't reflect the incoming wire. Rule engines fail to compute row-level relational balance errors across sender and receiver accounts.
        </li>
    </ul>

    <h2>Our Proposed Solution</h2>
    <p>
        We designed and implemented a decoupled, real-time risk intelligence system that bridges high-performance web engineering with state-of-the-art gradient boosted trees:
    </p>
    <ol>
        <li>
            <strong>Dynamic Feature Engineering:</strong> Instead of inspecting the raw transfer amount in isolation, our pipeline calculates real-time accounting errors (<code>sender_error = |(oldbalanceOrg - amount) - newbalanceOrig|</code> and <code>receiver_error = |(oldbalanceDest + amount) - newbalanceDest|</code>).
        </li>
        <li>
            <strong>Trained Gradient Boosting (XGBoost):</strong> We trained an optimized XGBoost classifier on the 6.36 million row PaySim financial simulation dataset. XGBoost natively captures complex, non-linear feature interactions (such as the interaction between transfer type, late-night hours, and zero receiver balance).
        </li>
        <li>
            <strong>Precision-Recall Threshold Tuning:</strong> In fraud detection, standard accuracy is a useless metric because 99.87% of transactions are legitimate (a dummy model predicting 'not fraud' would achieve 99.87% accuracy while missing 100% of financial theft). We used Precision-Recall optimization on an isolated validation set to select a decision boundary (<code>0.900752</code>) ensuring at least 90% recall on fraud instances.
        </li>
        <li>
            <strong>Multi-Tiered Analyst Canvas:</strong> The user interface categorizes incoming risk into three actionable operational tiers: <strong>Safe</strong> (&lt;50%), <strong>Review Recommended</strong> (50% to 90.08%), and <strong>Potential Fraud Detected</strong> (&ge;90.08%), enabling immediate manual intervention or automated freezing.
        </li>
    </ol>
    """

def get_section_3():
    return """
    <h1><span class="section-num">03</span> Complete System Workflow</h1>
    <p>The diagram and breakdown below trace a single transaction from user keystroke to risk probability calculation and dashboard rendering.</p>

    <div class="diagram-box">
[1. User Input in React Form]
     │
     ▼ (User clicks "Analyze Transaction Risk")
[2. React App.jsx: Client Validation & JSON State Serialization]
     │
     ▼ HTTP POST /api/predict (JSON payload)
[3. Vite Reverse Proxy (Port 5173 -> Port 5000)]
     │
     ▼ HTTP POST Request forwarded to Tomcat Web Server
[4. Spring Boot: CorsConfig & Filter Chain Validation]
     │
     ▼
[5. FraudDetectionController.predict(TransactionRequest)]
     │
     ▼ Invokes TransactionValidator.validate(request)
[6. TransactionValidator: Checks step 0-23, amounts &gt;= 0, type enum]
     │ (If errors: Returns HTTP 400 with { "errors": [...] })
     ▼
[7. PythonPredictionService.predict(request)]
     │
     ├─► Serializes TransactionRequest to JSON via Jackson ObjectMapper
     ├─► Resolves python executable and path to 'ml_training/predict.py'
     ├─► ProcessBuilder spawns Python subprocess with working dir set to 'ml_training'
     ├─► Writes UTF-8 JSON string to child process standard input (stdin.close())
     ├─► CompletableFuture reads stdout and stderr asynchronously (zero pipe deadlock)
     ├─► Enforces 15-second timeout via process.waitFor(15, TimeUnit.SECONDS)
     │
     ▼ (Inside Python Subprocess: predict.py)
[8. Python ML Inference Engine]
     ├─► Loads joblib artifact 'best_fraud_model_v2.pkl' (Model, threshold, encoder)
     ├─► Validates bounds (amount &lt; max_train_amount * 2)
     ├─► Computes log_amount, hour (step % 24), is_night, sender_error, receiver_error
     ├─► Encodes transaction type via fitted LabelEncoder
     ├─► Calls model.predict_proba(df)[0, 1]
     └─► Outputs JSON to stdout: {"fraud_probability": 0.003487, "is_fraud": false, "threshold": 0.900752}
     │
     ▼ (Process finishes with exit code 0)
[9. Spring Boot Response Parsing]
     ├─► Extracts JSON from stdout stream
     ├─► Checks for {"error": "..."} key -> maps to PredictionClientException (HTTP 400)
     ├─► Deserializes stdout into PredictionResponse DTO via ObjectMapper
     └─► Returns ResponseEntity.ok(PredictionResponse) (HTTP 200)
     │
     ▼
[10. React Dashboard Update]
     ├─► Receives HTTP 200 JSON payload
     ├─► Updates 'result' state hook; clears loading spinner
     ├─► Evaluates risk tier: Safe (&lt;50%), Suspicious (50-90.08%), Fraud (&gt;=90.08%)
     └─► Renders animated risk gauge, verdict badge, and probability breakdown
    </div>

    <h3>Detailed Step-by-Step Technical Execution</h3>
    <table>
        <tr>
            <th>Step #</th>
            <th>Component / File</th>
            <th>Action Performed</th>
            <th>Data Passed / Returned</th>
        </tr>
        <tr>
            <td><strong>1 - 2</strong></td>
            <td><code>Frontend/src/App.jsx</code></td>
            <td>User fills form fields; <code>handleSubmit()</code> builds body payload, prevents default form reload, sets loading state.</td>
            <td><code>{ step: 14, amount: 45000, type: "TRANSFER", ... }</code></td>
        </tr>
        <tr>
            <td><strong>3</strong></td>
            <td><code>Frontend/vite.config.js</code></td>
            <td>Vite dev server proxies <code>/api/*</code> requests to <code>http://localhost:5000</code> avoiding browser CORS conflicts during local development.</td>
            <td>Raw HTTP request routed across TCP loopback.</td>
        </tr>
        <tr>
            <td><strong>4</strong></td>
            <td><code>com.bankfraud.config.CorsConfig</code></td>
            <td>Validates HTTP <code>Origin</code> header against allowed white-listed origins (<code>http://localhost:5173</code>, <code>http://127.0.0.1:5173</code>).</td>
            <td>Appends <code>Access-Control-Allow-Origin</code> headers.</td>
        </tr>
        <tr>
            <td><strong>5 - 6</strong></td>
            <td><code>TransactionValidator.java</code></td>
            <td>Performs boundary checks. Verifies <code>step &isin; [0, 23]</code>, numeric balances &ge; 0, and transaction type in supported set.</td>
            <td>Returns empty list (success) or List of error strings (HTTP 400).</td>
        </tr>
        <tr>
            <td><strong>7</strong></td>
            <td><code>PythonPredictionService.java</code></td>
            <td>Spawns Python subagent via <code>ProcessBuilder</code>. Streams JSON to process standard input. Reads standard output asynchronously.</td>
            <td>Writes JSON string; reads raw JSON text from Python.</td>
        </tr>
        <tr>
            <td><strong>8</strong></td>
            <td><code>Backend/ml_training/predict.py</code></td>
            <td>Loads <code>best_fraud_model_v2.pkl</code>, calculates 10 features (accounting errors, time flags), calls XGBoost <code>predict_proba</code>.</td>
            <td>Prints JSON object to standard output stream.</td>
        </tr>
        <tr>
            <td><strong>9</strong></td>
            <td><code>GlobalExceptionHandler.java</code></td>
            <td>Catches any process errors, malformed payloads, or Python client errors and maps them to clean HTTP response codes.</td>
            <td>Maps errors to HTTP 400 or HTTP 500 JSON.</td>
        </tr>
        <tr>
            <td><strong>10</strong></td>
            <td><code>Frontend/src/App.jsx</code></td>
            <td>Parses JSON response, sets <code>result</code> state, maps probability to CSS styles (<code>bar-safe</code>, <code>bar-suspicious</code>, <code>bar-fraud</code>).</td>
            <td>UI renders animated percentage and risk badge.</td>
        </tr>
    </table>
    """

def get_section_4():
    return """
    <h1><span class="section-num">04</span> System Architecture</h1>
    <p>The system follows a modern Decoupled Multi-Tier Architecture separating high-performance presentation, robust enterprise business logic, and dedicated scientific machine learning computation.</p>

    <div class="diagram-box">
+-------------------------------------------------------------------------------+
|                             PRESENTATION TIER                                 |
|                                                                               |
|   +-----------------------------------------------------------------------+   |
|   |                         React 18 SPA (Vite)                           |   |
|   |   - App.jsx (Single Page Dashboard, Risk Canvas, Transaction Form)    |   |
|   |   - App.css (Glassmorphic Financial Styling, CSS Keyframes)           |   |
|   |   - Vite Dev Proxy (/api/* -> http://localhost:5000)                  |   |
|   +-----------------------------------------------------------------------+   |
+---------------------------------------┬---------------------------------------+
                                        │ REST API (HTTP / JSON)
                                        │ Port 5000
+---------------------------------------▼---------------------------------------+
|                          API GATEWAY & LOGIC TIER                             |
|                                                                               |
|   +-----------------------------------------------------------------------+   |
|   |                       Spring Boot 3 (Java 21)                         |   |
|   |   - FraudDetectionController (Exposes /health & /api/predict)          |   |
|   |   - CorsConfig (Permits http://localhost:5173 origins)                |   |
|   |   - TransactionValidator (Field bounds, enum validation)              |   |
|   |   - GlobalExceptionHandler (@RestControllerAdvice error normalization)|   |
|   |   - PredictionService (ProcessBuilder subprocess management)          |   |
|   |   - Asynchronous IO (CompletableFuture for non-blocking stream reads)  |   |
|   +-----------------------------------------------------------------------+   |
+---------------------------------------┬---------------------------------------+
                                        │ Standard Input/Output IPC
                                        │ JSON Stream
+---------------------------------------▼---------------------------------------+
|                        PREDICTIVE INFERENCE ENGINE                            |
|                                                                               |
|   +-----------------------------------------------------------------------+   |
|   |                      Python 3 Predictive Service                      |   |
|   |   - predict.py (Feature calculation, boundary limits, stdout pipe)    |   |
|   |   - Joblib Serializer (Loads unified model artifact)                  |   |
|   |   - Feature Engineering (sender_error, receiver_error, log_amount)    |   |
|   |   - LabelEncoder (type_enc transformation)                            |   |
|   +-----------------------------------------------------------------------+   |
|                                       │
|                                       ▼ Reads
|   +-----------------------------------------------------------------------+   |
|   |                   Persistence Layer (ML Artifacts)                    |   |
|   |   - best_fraud_model_v2.pkl (Trained XGBClassifier, p99, threshold)   |   |
|   |   - Fraud.csv (PaySim 6.36M transaction source benchmark)             |   |
|   +-----------------------------------------------------------------------+   |
+-------------------------------------------------------------------------------+
    </div>

    <h3>Architectural Design Principles</h3>
    <ul>
        <li>
            <strong>Separation of Concerns:</strong> The UI has zero knowledge of Python or machine learning libraries; it only cares about receiving probability scores. The Java backend manages HTTP contracts, validation, security, and process isolation. The Python script focuses exclusively on mathematical feature transformation and matrix evaluation.
        </li>
        <li>
            <strong>Stateless Scalability:</strong> The prediction endpoints are completely stateless. No session state is retained on the Spring Boot server, allowing the backend to scale horizontally behind a reverse proxy (e.g., NGINX, AWS ALB) with zero session replication overhead.
        </li>
        <li>
            <strong>Subprocess Isolation:</strong> By executing Python inference via standard I/O streams in an isolated process, a Python segmentation fault or memory leak in the C-based XGBoost library cannot crash the core Spring Boot application or JVM.
        </li>
    </ul>
    """

def get_section_5():
    return """
    <h1><span class="section-num">05</span> Technology Stack — Why Each Technology?</h1>
    <p>A detailed architectural evaluation comparing chosen technologies against alternatives and explaining engineering trade-offs.</p>

    <table>
        <tr>
            <th>Technology</th>
            <th>Role in Project</th>
            <th>Why We Chose It</th>
            <th>Alternative</th>
            <th>Why Alternative Was Rejected</th>
        </tr>
        <tr>
            <td><strong>Java 21 / Spring Boot 3</strong></td>
            <td>Backend REST Gateway, Validation, Subprocess IPC</td>
            <td>Enterprise standard for banking platforms. Strong typing, robust concurrency, built-in Tomcat web server, mature ecosystem, high-speed execution, first-class test harness.</td>
            <td>Node.js / Express</td>
            <td>Node.js is single-threaded; CPU-bound tasks or heavy synchronous data handling block the event loop. Spring Boot provides better memory isolation, thread pooling, and enterprise maintainability.</td>
        </tr>
        <tr>
            <td><strong>React 18</strong></td>
            <td>Analyst Presentation SPA</td>
            <td>Component-based UI architecture, virtual DOM for instant re-rendering of live risk indicators, declarative state management, large community.</td>
            <td>Vanilla HTML/JS or Angular</td>
            <td>Vanilla JS requires fragile manual DOM manipulation for complex reactive states. Angular is overly heavy with unnecessary boilerplate for a focused telemetry dashboard.</td>
        </tr>
        <tr>
            <td><strong>Vite 5</strong></td>
            <td>Frontend Build Tool & Dev Server</td>
            <td>Sub-second Hot Module Replacement (HMR) powered by native ES modules (ESBuild). Zero-config proxy setup for local development.</td>
            <td>Create React App (Webpack)</td>
            <td>Webpack is deprecated in modern React, slow to start, and bundles heavy development dependencies.</td>
        </tr>
        <tr>
            <td><strong>XGBoost 3</strong></td>
            <td>Predictive Fraud Classifier</td>
            <td>Industry standard for tabular financial data. Handles non-linear decision boundaries, supports native <code>scale_pos_weight</code> for severe imbalance, fast histogram-based training (<code>tree_method='hist'</code>).</td>
            <td>Deep Learning (MLP / PyTorch) or Random Forest</td>
            <td>Deep learning requires massive hyperparameter tuning, is prone to overfitting tabular records, and requires GPU hardware. Random Forest lacks the sequential error-correction of gradient boosting.</td>
        </tr>
        <tr>
            <td><strong>Python 3 + Joblib</strong></td>
            <td>Feature Engineering & Model Serialization</td>
            <td>Standard environment for data science. Joblib enables high-performance persistence of complex Python dictionaries containing estimators, thresholds, and encoders.</td>
            <td>Java Weka / PMML / ONNX</td>
            <td>Exporting complex Scikit-Learn pipelines to PMML/ONNX often leads to operator mismatch and type casting inconsistencies. Python ensures identical runtime inference as model training.</td>
        </tr>
        <tr>
            <td><strong>Maven Wrapper (mvnw)</strong></td>
            <td>Build & Dependency Management</td>
            <td>Ensures reproducible builds across any developer machine or CI/CD server without requiring pre-installed system Maven.</td>
            <td>System Maven or Gradle</td>
            <td>System Maven causes version drift across machines. Gradle syntax is more complex for standard enterprise microservices.</td>
        </tr>
    </table>
    """

def get_section_6():
    return """
    <h1><span class="section-num">06</span> Project Folder Structure</h1>
    <p>The codebase is organized into modular directories separating client presentation, enterprise service logic, legacy backups, and machine learning training pipelines.</p>

    <div class="diagram-box">
Bank Fraud Prediction/
├── Backend/                                # Enterprise Spring Boot 3 Backend
│   ├── .mvn/wrapper/                       # Maven wrapper binaries and configuration
│   ├── legacy_nodejs/                      # Archived Node.js Express server files
│   │   ├── index.js                        # Original Express entry point (reference)
│   │   ├── package.json                    # Node dependencies
│   │   └── package-lock.json
│   ├── ml_training/                        # Machine Learning Pipeline & Artifacts
│   │   ├── Analysis.ipynb                  # Exploratory Data Analysis & experiments
│   │   ├── Fraud.csv                       # PaySim 6.36M transaction dataset benchmark
│   │   ├── best_fraud_model_v2.pkl         # Serialized XGBoost model artifact (367 KB)
│   │   ├── predict.py                      # Subprocess inference pipeline (stdin/stdout)
│   │   └── retrain_model.py                # Automated training, PR tuning & artifact generation
│   ├── src/
│   │   ├── main/
│   │   │   ├── java/com/bankfraud/
│   │   │   │   ├── config/
│   │   │   │   │   ├── CorsConfig.java     # Cross-Origin Resource Sharing configuration
│   │   │   │   │   └── MlProperties.java   # Configurable properties (@ConfigurationProperties)
│   │   │   │   ├── controller/
│   │   │   │   │   └── FraudDetectionController.java # REST Endpoints (/health, /api/predict)
│   │   │   │   ├── dto/
│   │   │   │   │   ├── HealthResponse.java # System health check DTO
│   │   │   │   │   ├── PredictionResponse.java # Fraud probability & verdict DTO
│   │   │   │   │   └── TransactionRequest.java # Ingestion payload with Jackson field mappings
│   │   │   │   ├── exception/
│   │   │   │   │   ├── GlobalExceptionHandler.java    # Centralized REST error interceptor
│   │   │   │   │   ├── PredictionClientException.java # Client-side invalid bounds (HTTP 400)
│   │   │   │   │   └── PredictionServerException.java # Process/I/O execution failure (HTTP 500)
│   │   │   │   ├── service/
│   │   │   │   │   ├── PredictionService.java         # Service interface for inference
│   │   │   │   │   ├── PythonPredictionService.java   # ProcessBuilder IPC & stream handling
│   │   │   │   │   └── TransactionValidator.java      # Business rules validation engine
│   │   │   │   └── BankFraudApplication.java          # Spring Boot main runner class
│   │   │   └── resources/
│   │   │       └── application.properties             # Port 5000, script path, timeouts
│   │   └── test/java/com/bankfraud/
│   │       ├── FraudDetectionControllerTest.java      # MockMvc unit & validation tests
│   │       └── PythonPredictionServiceIntegrationTest.java # Live end-to-end Python inference tests
│   ├── mvnw & mvnw.cmd                     # Cross-platform Maven executable scripts
│   └── pom.xml                             # Maven POM (Spring Boot 3.3.4, Java 21, Web, Validation)
├── Frontend/                               # React 18 Single Page Application
│   ├── src/
│   │   ├── App.jsx                         # Main interactive dashboard component
│   │   ├── App.css                         # Glassmorphic financial styling & animations
│   │   ├── main.jsx                        # React root entry point
│   │   └── index.css                       # Global CSS resets
│   ├── index.html                          # HTML5 shell with Google Inter font
│   ├── package.json                        # Frontend dependencies (React 18, Vite 5)
│   └── vite.config.js                      # Vite server config & reverse proxy definition
├── requirements.txt                        # Python dependencies (xgboost, pandas, joblib)
└── README.md                               # Architectural documentation and run instructions
    </div>

    <h3>Layer Explanations</h3>
    <ul>
        <li><code>Backend/src/main/java/com/bankfraud/controller/</code>: Houses REST controllers. Responsible exclusively for HTTP routing, status code assignments, and delegating to the service layer.</li>
        <li><code>Backend/src/main/java/com/bankfraud/service/</code>: Contains business logic. <code>TransactionValidator</code> inspects data boundaries, while <code>PythonPredictionService</code> manages cross-runtime process execution.</li>
        <li><code>Backend/src/main/java/com/bankfraud/dto/</code>: Data Transfer Objects with Jackson annotations (e.g., <code>@JsonProperty("oldbalanceOrg")</code>) ensuring strict separation between internal domain models and external JSON schemas.</li>
        <li><code>Backend/src/main/java/com/bankfraud/exception/</code>: Global controller advice catching checked/unchecked exceptions and formatting them into uniform client error responses.</li>
        <li><code>Backend/ml_training/</code>: Houses the core machine learning assets. Isolated from the Java build lifecycle so model weights and training CSVs are not packaged into the final executable JAR.</li>
    </ul>
    """

def get_section_7():
    return """
    <h1><span class="section-num">07</span> Frontend Deep Dive</h1>
    <p>A comprehensive technical walkthrough of the React 18 Single Page Application engineered for bank fraud operations.</p>

    <h2>Component Structure & State Architecture</h2>
    <p>
        The frontend is structured around a centralized reactive component (<code>Frontend/src/App.jsx</code>) using React <code>useState</code> hooks to manage transaction inputs, asynchronous loading states, and prediction responses.
    </p>

    <h3>Core State Hooks</h3>
    <pre><code>const [form, setForm] = useState({
  step: "",
  amount: "",
  type: "PAYMENT",
  oldbalanceOrg: "",
  newbalanceOrig: "",
  oldbalanceDest: "",
  newbalanceDest: "",
});
const [result, setResult] = useState(null);
const [loading, setLoading] = useState(false);
const [apiErrors, setApiErrors] = useState([]);</code></pre>

    <h3>Risk Verdict Classification Engine</h3>
    <p>
        Once the backend responds with a calculated probability, the frontend evaluates the probability against threshold rules to assign visual classes, iconography, and operational recommendations:
    </p>
    <table>
        <tr>
            <th>Condition</th>
            <th>Risk Tier</th>
            <th>Visual Styling</th>
            <th>Operational Recommendation</th>
        </tr>
        <tr>
            <td><code>fraud_probability &ge; threshold (0.9008)</code></td>
            <td><span class="badge badge-red">Potential Fraud</span></td>
            <td><code>result-fraud</code>, <code>bar-fraud</code>, Crimson (#ef4444)</td>
            <td>Immediate transaction hold; account review triggered.</td>
        </tr>
        <tr>
            <td><code>0.50 &le; fraud_probability &lt; threshold</code></td>
            <td><span class="badge badge-amber">Suspicious</span></td>
            <td><code>result-suspicious</code>, <code>bar-suspicious</code>, Amber (#f59e0b)</td>
            <td>Flagged for manual review by senior fraud analyst.</td>
        </tr>
        <tr>
            <td><code>fraud_probability &lt; 0.50</code></td>
            <td><span class="badge badge-green">Legitimate</span></td>
            <td><code>result-safe</code>, <code>bar-safe</code>, Emerald (#10b981)</td>
            <td>Transaction cleared for straight-through processing.</td>
        </tr>
    </table>

    <h3>Form Reset & Error Clearing</h3>
    <p>
        The UI provides responsive event handling: whenever a user edits any field, previous verdicts and error banners are cleared instantly (<code>setResult(null); setApiErrors([]);</code>), preventing analysts from acting on stale evaluations.
    </p>

    <h3>Glassmorphic Visual Design (App.css)</h3>
    <p>
        The interface uses a tailored dark financial aesthetic:
    </p>
    <ul>
        <li>Deep slate background (<code>#0f172a</code>) with high-contrast card elevation (<code>#1e293b</code>).</li>
        <li>Dynamic CSS percentage bar rendering: <code>style={{ width: `${Math.min(result.fraud_probability * 100, 100)}%` }}</code>.</li>
        <li>Smooth pulse animations on the risk indicator using CSS <code>@keyframes pulse</code>.</li>
    </ul>
    """

def get_section_8():
    return """
    <h1><span class="section-num">08</span> Backend Deep Dive</h1>
    <p>A comprehensive examination of the Spring Boot 3 enterprise service layer, input validation, and process isolation.</p>

    <h2>Controller Layer (FraudDetectionController.java)</h2>
    <p>
        The controller exposes two primary endpoints:
    </p>
    <ul>
        <li><code>GET /health</code>: Lightweight liveness and readiness probe for container orchestrators (returns <code>{"status": "ok", "message": "Bank Fraud Detection API is running."}</code>).</li>
        <li><code>POST /api/predict</code>: Ingests the JSON transaction payload, delegates to the validator, executes inference, and returns prediction metrics.</li>
    </ul>

    <h2>Validation Engine (TransactionValidator.java)</h2>
    <p>
        To ensure bulletproof system stability and prevent out-of-distribution math crashes in Python, the validator enforces strict rules before any process is spawned:
    </p>
    <ul>
        <li><strong>Hour of Transaction (step):</strong> Must not be null, must be an integer between <code>0</code> and <code>23</code>.</li>
        <li><strong>Transaction Amount:</strong> Must not be null, must be numeric, must be &ge; <code>0.0</code>.</li>
        <li><strong>Transaction Type:</strong> Must belong strictly to the supported domain set: <code>CASH_IN</code>, <code>CASH_OUT</code>, <code>DEBIT</code>, <code>PAYMENT</code>, <code>TRANSFER</code>.</li>
        <li><strong>Account Balances:</strong> <code>oldbalanceOrg</code>, <code>newbalanceOrig</code>, <code>oldbalanceDest</code>, and <code>newbalanceDest</code> must be numeric and non-negative.</li>
    </ul>

    <h2>Subprocess Manager (PythonPredictionService.java)</h2>
    <p>
        Cross-runtime orchestration between the JVM and Python is a frequent source of production bugs (buffer deadlocks, hanging threads). Our implementation solves this via:
    </p>
    <ol>
        <li>
            <strong>Working Directory Alignment:</strong> Sets <code>ProcessBuilder.directory()</code> to the <code>ml_training</code> directory so relative artifact references (<code>joblib.load("best_fraud_model_v2.pkl")</code>) resolve seamlessly.
        </li>
        <li>
            <strong>Asynchronous Stream Ingestion:</strong> Reads standard output and standard error using separate <code>CompletableFuture.supplyAsync()</code> threads. This prevents the OS pipe buffer (typically 4KB-64KB) from filling up and deadlocking the child process.
        </li>
        <li>
            <strong>Hard Timeout Enforcement:</strong> <code>process.waitFor(15, TimeUnit.SECONDS)</code> ensures that an unhandled Python script hang never leaks worker threads in Tomcat. If a timeout occurs, <code>process.destroyForcibly()</code> cleans up the OS process tree.
        </li>
        <li>
            <strong>Graceful Error Mapping:</strong> Extracts Python JSON exception strings and rethrows them as <code>PredictionClientException</code> (HTTP 400) or <code>PredictionServerException</code> (HTTP 500).
        </li>
    </ol>
    """
