# -*- coding: utf-8 -*-
"""
Part 3 of the Technical Interview Dossier:
- Section 16: Performance
- Section 17: Scalability
- Section 18: Testing
- Section 19: Deployment
- Section 20: Project Limitations
- Section 21: Future Enhancements (15 Major Items)
- Section 22: Interview Explanation (30s, 2m, 5m)
- Section 23: "Tell Me About Your Project"
- Section 24: My Contribution
"""

def get_section_16():
    return """
    <h1><span class="section-num">16</span> Performance Considerations</h1>

    <h2>Current Performance Metrics</h2>
    <ul>
        <li><strong>End-to-End Latency:</strong> 70ms – 120ms per prediction on standard x86 CPU hardware.</li>
        <li><strong>Breakdown:</strong> Network & HTTP overhead (~5ms), Spring Boot validation & Jackson serialization (~2ms), Python process spawning & XGBoost evaluation (~65ms–90ms).</li>
        <li><strong>Memory Footprint:</strong> Spring Boot JVM requires ~250MB RAM; transient Python process requires ~80MB RAM per execution.</li>
    </ul>

    <h2>Scaling from 1,000 to 1,000,000 Users</h2>
    <p>If user throughput increases from 1,000 to 1 million daily transactions, process spawning becomes an I/O bottleneck. The following architectural optimizations would be implemented:</p>
    <ol>
        <li>
            <strong>Embedded In-JVM Model Inference (ONNX Runtime):</strong> Export the XGBoost model to Open Neural Network Exchange (ONNX) format. Load the model directly into Java memory using <code>onnxruntime</code>. This eliminates the Python subprocess overhead, reducing inference latency from 80ms to <strong>under 2ms</strong>!
        </li>
        <li>
            <strong>Persistent Sidecar via gRPC:</strong> Alternatively, run Python as a long-lived FastAPI or gRPC daemon with the model permanently loaded in RAM, communicating with Spring Boot over high-speed HTTP/2 binary buffers.
        </li>
        <li>
            <strong>Redis Real-Time Feature Caching:</strong> Cache historical account velocity metrics (e.g. number of transactions by sender in the last 60 minutes) in an in-memory Redis cluster with sub-millisecond retrieval.
        </li>
    </ol>
    """

def get_section_17():
    return """
    <h1><span class="section-num">17</span> Scalability Architecture</h1>

    <h2>Production Architecture for 10 Million Daily Transactions</h2>
    <p>To support massive enterprise volumes, the system transitions from a synchronous request-response flow to an asynchronous, event-driven streaming pipeline:</p>

    <div class="diagram-box">
  Clients / Core Banking
            │ (HTTP POST)
            ▼
   [Cloudflare / AWS ALB] (Load Balancer & WAF)
            │
            ▼
   [Spring Boot API Gateway Cluster] (Stateless, Horizontal Auto-Scaling)
            │
            ▼ (Publishes Transaction Event)
   [Apache Kafka Event Backbone] (Topic: raw-transactions, 32 Partitions)
            │
            ├─────────────────────────────────────────┐
            ▼                                         ▼
   [Fraud Scoring Workers]                  [Audit Archival Service]
   - Spring Boot + ONNX In-Memory           - TimescaleDB / S3 Data Lake
   - Sub-2ms XGBoost Evaluation             - Regulatory Compliance
            │
            ▼ (Publishes Risk Score)
   [Kafka Topic: scored-transactions]
            │
            ▼
   [Real-Time Alerting Engine] ──► Push via WebSocket to React Analyst Dashboard
    </div>

    <h3>Key Scalability Components</h3>
    <ul>
        <li><strong>Horizontal Pod Autoscaling (HPA):</strong> Kubernetes automatically scales API gateway pods from 3 to 50 based on CPU/Memory thresholds.</li>
        <li><strong>Partitioned Event Streaming:</strong> Kafka partitions transactions by <code>sender_account_id</code>, guaranteeing strict in-order processing per account while achieving horizontal cluster throughput.</li>
        <li><strong>Circuit Breakers:</strong> Resilience4j circuit breakers in Spring Boot prevent cascading service failures if scoring services experience degraded performance.</li>
    </ul>
    """

def get_section_18():
    return """
    <h1><span class="section-num">18</span> Testing & Quality Assurance</h1>

    <h2>Test Hierarchy & Coverage</h2>
    <p>The system features a dual testing strategy combining isolated controller slices and live Python integration tests:</p>

    <table>
        <tr>
            <th>Test Class</th>
            <th>Type</th>
            <th>Focus Areas</th>
            <th>Execution Time</th>
        </tr>
        <tr>
            <td><code>FraudDetectionControllerTest</code></td>
            <td>Unit / WebMvc slice</td>
            <td>HTTP routes, JSON serialization, boundary validation, error formatting.</td>
            <td>~1.2 seconds</td>
        </tr>
        <tr>
            <td><code>PythonPredictionServiceIntegrationTest</code></td>
            <td>Integration</td>
            <td>Real Python process execution, model artifact loading, end-to-end probability scoring.</td>
            <td>~2.8 seconds</td>
        </tr>
    </table>

    <h2>Core Test Cases Implemented</h2>
    <table>
        <tr>
            <th>Feature</th>
            <th>Test Scenario</th>
            <th>Input Data</th>
            <th>Expected Output</th>
        </tr>
        <tr>
            <td>Health Probe</td>
            <td>GET /health</td>
            <td>None</td>
            <td>HTTP 200: <code>{"status":"ok", "message":"..."}</code></td>
        </tr>
        <tr>
            <td>Validation</td>
            <td>Missing Fields</td>
            <td>Empty JSON <code>{}</code></td>
            <td>HTTP 400: Errors array with required field notices</td>
        </tr>
        <tr>
            <td>Validation</td>
            <td>Out-of-Range Bounds</td>
            <td><code>step: 25, amount: -50.0</code></td>
            <td>HTTP 400: <em>"Transaction Hour must be between 0 and 23"</em></td>
        </tr>
        <tr>
            <td>Validation</td>
            <td>Invalid Type Enum</td>
            <td><code>type: "BITCOIN"</code></td>
            <td>HTTP 400: <em>"Transaction Type must be one of: ..."</em></td>
        </tr>
        <tr>
            <td>Prediction</td>
            <td>Valid Payment</td>
            <td>Standard $5,000 daytime transfer</td>
            <td>HTTP 200: <code>fraud_probability &isin; [0, 1]</code>, <code>is_fraud: false</code></td>
        </tr>
        <tr>
            <td>Safety Guard</td>
            <td>Astronomical Amount</td>
            <td><code>amount: 1e13</code></td>
            <td>HTTP 400: <em>"Amount exceeds realistic bounds..."</em></td>
        </tr>
    </table>

    <div class="callout callout-tip">
        <div class="callout-title">Interview Demonstration Strategy</div>
        <p>In a technical interview, demonstrate test maturity by executing: <code>.\\mvnw.cmd test</code> in terminal. Explain how the MockMvc tests isolate the web layer while the integration test verifies the machine learning model pipeline.</p>
    </div>
    """

def get_section_19():
    return """
    <h1><span class="section-num">19</span> Deployment & DevOps</h1>

    <h2>Current Execution (Development Mode)</h2>
    <pre><code># Terminal 1: Backend
cd Backend
.\\mvnw.cmd spring-boot:run

# Terminal 2: Frontend
cd Frontend
npm run dev</code></pre>

    <h2>Recommended Production Containerization (Docker)</h2>
    <p>A multi-stage container build minimizes image size and encapsulates both the Java JRE and the Python scientific libraries:</p>

    <div class="diagram-box">
# Dockerfile (Multi-Stage Production Build)
FROM maven:3.9-eclipse-temurin-21 AS build
WORKDIR /app
COPY Backend/pom.xml .
COPY Backend/src ./src
RUN mvn clean package -DskipTests

FROM eclipse-temurin:21-jre-alpine
WORKDIR /app
RUN apk add --no-cache python3 py3-pip py3-numpy py3-pandas py3-scikit-learn
RUN pip3 install --no-cache-dir xgboost joblib --break-system-packages
COPY --from=build /app/target/*.jar app.jar
COPY Backend/ml_training ./ml_training
EXPOSE 5000
ENTRYPOINT ["java", "-jar", "app.jar"]
    </div>
    """

def get_section_20():
    return """
    <h1><span class="section-num">20</span> Project Limitations</h1>
    <p>An honest, professional evaluation of current technical trade-offs to demonstrate engineering self-awareness in interviews.</p>

    <table>
        <tr>
            <th>Limitation</th>
            <th>Why It Exists</th>
            <th>Operational Impact</th>
            <th>Engineering Remedy</th>
        </tr>
        <tr>
            <td><strong>Subprocess Cold-Start Overhead</strong></td>
            <td>Spawns a fresh Python interpreter per prediction.</td>
            <td>Adds ~50-80ms of latency; limits single-instance throughput to ~20 req/sec.</td>
            <td>Migrate to in-memory ONNX runtime or persistent gRPC Python daemon.</td>
        </tr>
        <tr>
            <td><strong>Statelessness / Lack of History</strong></td>
            <td>No relational database connected in MVP.</td>
            <td>Cannot compute multi-transaction velocity features (e.g. <em>5 transfers in 10 minutes</em>).</td>
            <td>Connect PostgreSQL with a Redis feature store for sliding-window aggregates.</td>
        </tr>
        <tr>
            <td><strong>Single Node Training</strong></td>
            <td>Trained on a single machine using XGBoost histogram algorithm.</td>
            <td>Training 6.36M rows takes several minutes and requires 8GB+ RAM.</td>
            <td>Scale training to Apache Spark using XGBoost4J or Ray distributed clusters.</td>
        </tr>
        <tr>
            <td><strong>Static Model Artifact</strong></td>
            <td>Model weights stored in a static <code>.pkl</code> file.</td>
            <td>Does not support continuous online learning or automatic model drift detection.</td>
            <td>Implement MLflow / DVC model registry with automated CI/CD retraining triggers.</td>
        </tr>
    </table>
    """

def get_section_21():
    return """
    <h1><span class="section-num">21</span> Future Enhancements (Top 15 Improvements)</h1>
    <ol>
        <li><strong>In-Memory ONNX Runtime Integration:</strong> Embed model evaluation directly inside the JVM, slashing latency from 80ms to &lt;2ms.</li>
        <li><strong>Apache Kafka Event Streaming:</strong> Enable high-throughput asynchronous ingestion of millions of transactions per second.</li>
        <li><strong>PostgreSQL Audit Trail:</strong> Persist all transactions, predictions, and model versions for regulatory compliance.</li>
        <li><strong>Redis Real-Time Feature Store:</strong> Track sliding-window velocities (e.g., total spent by account in last 1 hour).</li>
        <li><strong>Spring Security & JWT Authentication:</strong> Role-based access control protecting endpoints with token verification.</li>
        <li><strong>SHAP / LIME Model Explainability:</strong> Return feature contribution waterfall charts showing <em>why</em> a transaction was flagged.</li>
        <li><strong>Live Analyst WebSocket Telemetry:</strong> Push newly flagged high-risk transactions to the React dashboard in real-time.</li>
        <li><strong>Historical Analytics Canvas:</strong> Add Recharts visualizations for fraud volume trends, false positive rates, and loss prevention ROI.</li>
        <li><strong>Automated Model Drift Monitoring:</strong> Track Kolmogorov-Smirnov distribution shifts on incoming feature data to trigger retraining.</li>
        <li><strong>Graph Neural Network (GNN) Investigation:</strong> Detect organized money-mule rings and cyclical transfers across customer graphs.</li>
        <li><strong>Docker Compose Multi-Container Orchestration:</strong> One-command boot for React, Spring Boot, Postgres, and Redis.</li>
        <li><strong>Resilience4j Circuit Breakers:</strong> Gracefully handle inference timeouts or fallback to conservative rule evaluation.</li>
        <li><strong>Prometheus & Grafana Telemetry:</strong> Track p95/p99 request latencies, JVM heap utilization, and fraud alert frequencies.</li>
        <li><strong>Multi-Factor Authentication (MFA) Step-Up:</strong> Automatically trigger SMS/OTP step-up authentication when risk score is between 50% and 90%.</li>
        <li><strong>A/B Model Canary Deployments:</strong> Route 10% of traffic to a new experimental model version before full production rollout.</li>
    </ol>
    """

def get_section_22():
    return """
    <h1><span class="section-num">22</span> Interview Explanations (30s, 2m, 5m)</h1>

    <h2>The 30-Second Elevator Pitch (HR / Fast Screening)</h2>
    <div class="callout callout-interview">
        <p>
            <em>"My project is an enterprise Bank Fraud Detection System designed to intercept unauthorized financial transfers in real-time. It features a reactive React dashboard for fraud analysts, a Spring Boot 3 REST gateway that enforces strict schema validation, and an XGBoost machine learning classifier trained on 6.3 million transactions. The platform computes row-level accounting ledger errors dynamically to identify subtle fraud patterns. I engineered the architecture to handle severe 730:1 class imbalance and solved complex inter-process I/O deadlocks between Java and Python."</em>
        </p>
    </div>

    <h2>The 2-Minute Technical Pitch (Technical Screening / Team Lead)</h2>
    <div class="callout callout-interview">
        <p>
            <em>"In modern banking, traditional rule engines produce massive false positives while missing sophisticated fraud. I built an end-to-end detection platform with a decoupled 3-tier architecture. On the frontend, a React SPA built with Vite renders real-time risk assessments across three actionable operational tiers: Safe, Review Recommended, and Potential Fraud.<br><br>
            The backend is powered by Spring Boot 3 running on Java 21. It exposes validated REST endpoints, manages CORS policies, and coordinates inference via an isolated Python child process. To avoid the classic OS pipe buffer deadlock where child processes hang when stdout buffers fill up, I implemented asynchronous stream draining using CompletableFuture.<br><br>
            On the data science side, I trained an XGBoost model on the 6.36 million row PaySim dataset. Because fraud accounts for less than 0.13% of transactions, I used scale_pos_weight to penalize minority misclassifications and tuned the decision threshold to 0.9008 using Precision-Recall curves to achieve over 90% recall on genuine fraud. I also implemented row-level feature engineering that calculates sender and receiver ledger discrepancies, which became the most predictive signals in the model."</em>
        </p>
    </div>

    <h2>The 5-Minute In-Depth Architectural Presentation (System Design / Senior Panel)</h2>
    <div class="callout callout-interview">
        <p>
            <em>(Follow this structured blueprint: Problem &rarr; Architecture &rarr; ML Innovation &rarr; Concurrency Engineering &rarr; Edge Cases &rarr; Production Vision)<br><br>
            "I'd like to walk you through the architecture and engineering decisions behind my Bank Fraud Detection platform...<br>
            1. <strong>Problem Space:</strong> Tabular financial fraud is plagued by extreme class imbalance and fast adversarial drift. Standard classification techniques fail because accuracy is a misleading metric.<br>
            2. <strong>ML Pipeline:</strong> I partitioned 6.36M transactions into stratified train/val/test sets. To avoid data leakage, quantile metrics like the 99th percentile transaction amount were computed exclusively on the training set. I engineered two key domain features: sender ledger error and receiver ledger error. Combined with log amount, transaction hour, and night-time flags, XGBoost achieved an F1-score of 0.88 with over 90% recall at a 0.9008 threshold.<br>
            3. <strong>Backend Gateway:</strong> I chose Spring Boot 3 for its enterprise concurrency and strong typing. The controller validates boundary limits before executing any process. In the service layer, I implemented robust ProcessBuilder execution with working-directory alignment, preventing FileNotFoundError crashes regardless of deployment directory.<br>
            4. <strong>Concurrency & Deadlock Prevention:</strong> A major challenge in cross-language execution is OS pipe buffer saturation. By using asynchronous CompletableFuture stream consumers and enforcing strict 15-second timeouts with forcible destruction, the system guarantees zero thread leaks in Tomcat.<br>
            5. <strong>Production Evolution:</strong> For a 10M transaction/day enterprise rollout, my roadmap includes exporting XGBoost to ONNX for in-JVM sub-2ms evaluation, integrating Kafka for event streaming, and adding PostgreSQL with Redis for real-time velocity aggregates."</em>
        </p>
    </div>
    """

def get_section_23():
    return """
    <h1><span class="section-num">23</span> "Tell Me About Your Project"</h1>
    <p>A natural, spoken developer narrative designed to sound authentic and experienced.</p>

    <div class="callout callout-interview">
        <p>
            <em>"Sure! This project is a Bank Fraud Detection and Risk Analytics System that I built to solve the latency and accuracy limitations of traditional banking fraud systems. 
            <br><br>
            When financial transactions occur—whether it's an online payment, a wire transfer, or a cash-out—banks need to decide within milliseconds whether to approve the transfer, flag it for human review, or block it immediately. Traditional rule-based engines miss complex multi-variable fraud, while standard machine learning models struggle because fraud is so rare—less than one in a thousand transactions.
            <br><br>
            To tackle this, I built a full-stack solution. The frontend is a React dashboard where analysts can input or simulate incoming transactions and immediately see a visual risk gauge with probability breakdown and actionable recommendations.
            <br><br>
            The backend is built with Spring Boot 3 on Java 21. It acts as an enterprise gateway, validating incoming transaction hours, amounts, and account balance logic. It then orchestrates inference through a trained XGBoost model.
            <br><br>
            What I'm most proud of are two technical aspects: first, the feature engineering—I created mathematical balance error checks comparing old balances, transaction amounts, and new balances, which proved to be the single biggest indicator of fraud. Second, the backend concurrency—I solved an inter-process pipe deadlock using asynchronous CompletableFuture stream reading, ensuring the server runs smoothly with zero thread locks under load."</em>
        </p>
    </div>
    """

def get_section_24():
    return """
    <h1><span class="section-num">24</span> My Contribution</h1>
    <p>A clear, honest inventory of candidate ownership for individual vs shared engineering tasks.</p>

    <h2>Personally Implemented & Fully Owned</h2>
    <ul>
        <li><strong>Spring Boot 3 Migration:</strong> Architected and implemented the entire Spring Boot backend, replacing the legacy Node.js Express server.</li>
        <li><strong>REST API & DTO Modeling:</strong> Designed <code>TransactionRequest</code>, <code>PredictionResponse</code>, and <code>HealthResponse</code> with Jackson annotations.</li>
        <li><strong>Cross-Process IPC & Deadlock Resolution:</strong> Engineered <code>PythonPredictionService</code> with <code>ProcessBuilder</code>, asynchronous <code>CompletableFuture</code> stream readers, and timeout management.</li>
        <li><strong>Validation & Error Normalization:</strong> Built <code>TransactionValidator</code> and <code>GlobalExceptionHandler</code> ensuring exact error message compatibility with the frontend.</li>
        <li><strong>Automated Test Suite:</strong> Authored <code>FraudDetectionControllerTest</code> (WebMvc slice) and <code>PythonPredictionServiceIntegrationTest</code> (end-to-end ML integration).</li>
        <li><strong>Model Training & PR Optimization:</strong> Analyzed the PaySim dataset, engineered <code>sender_error</code>/<code>receiver_error</code>, configured <code>scale_pos_weight</code>, and optimized the 0.9008 decision threshold.</li>
        <li><strong>Frontend Enhancements:</strong> Configured Vite reverse proxying and tested end-to-end HTTP telemetry.</li>
    </ul>

    <h2>Conceptual Knowledge / Roadmap Ownership</h2>
    <ul>
        <li><strong>Production Kafka & ONNX Architecture:</strong> Fully understand how to transition from process spawning to in-JVM ONNX runtime and Kafka event streaming.</li>
        <li><strong>Relational DB Migration:</strong> Designed the production PostgreSQL/TimescaleDB schema for future audit trail persistence.</li>
    </ul>
    """
