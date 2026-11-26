# -*- coding: utf-8 -*-
"""
Part 4 of the Technical Interview Dossier:
- Section 25: 100 Project-Specific Interview Question Bank
- Section 26: Questions with Ideal Answers & Deep Follow-ups
- Section 27: 50 Rapid-Fire Questions & Answers
- Section 28: 25 Tricky Questions & Expert Answers
- Section 29: Project Defense Section ("If Interviewer Challenges Your Project")
- Section 30: Final Technical Cheat Sheet
- Section 31: 20-Round Progressive Mock Interview Simulation
"""

def get_section_25():
    return """
    <h1><span class="section-num">25</span> Interview Question Bank (100 Questions)</h1>
    <p>A comprehensive repository of 100 questions covering architecture, Java, Spring Boot, React, ML, security, testing, and debugging.</p>

    <h2>Beginner Questions (Questions 1 – 20)</h2>
    <ol>
        <li>What is the core objective of the Bank Fraud Detection System?</li>
        <li>Which technologies are used for the frontend and backend in this project?</li>
        <li>What machine learning algorithm powers the fraud detection model?</li>
        <li>What is the function of the <code>/health</code> endpoint?</li>
        <li>What HTTP method and payload are used for the <code>/api/predict</code> endpoint?</li>
        <li>What dataset was used to train the machine learning model?</li>
        <li>How many records are present in the training dataset (<code>Fraud.csv</code>)?</li>
        <li>What are the three risk tiers visualized in the React dashboard?</li>
        <li>Why does the frontend use Vite instead of Create React App?</li>
        <li>What is the purpose of the Maven Wrapper (<code>mvnw</code> / <code>mvnw.cmd</code>)?</li>
        <li>What port does the Spring Boot backend run on by default?</li>
        <li>What port does the Vite React development server run on?</li>
        <li>What happens when a user submits an empty transaction form?</li>
        <li>What are the 5 valid transaction types accepted by the system?</li>
        <li>What does the <code>step</code> attribute represent in the transaction input?</li>
        <li>What is the difference between <code>oldbalanceOrg</code> and <code>newbalanceOrig</code>?</li>
        <li>What is a REST API and why is JSON used for data exchange?</li>
        <li>What role does <code>Jackson</code> play in the Spring Boot backend?</li>
        <li>What is the purpose of the <code>threshold</code> value returned in the API response?</li>
        <li>How is the Python script executed from Java?</li>
    </ol>

    <h2>Intermediate Questions (Questions 21 – 50)</h2>
    <ol start="21">
        <li>Why did you migrate the backend from Node.js (Express) to Spring Boot?</li>
        <li>How does <code>TransactionValidator</code> validate incoming requests before ML execution?</li>
        <li>How does <code>@RestControllerAdvice</code> work in <code>GlobalExceptionHandler.java</code>?</li>
        <li>What is the purpose of <code>@JsonProperty("oldbalanceOrg")</code> on DTO fields?</li>
        <li>How does <code>CorsConfig</code> prevent Cross-Origin Resource Sharing errors in browsers?</li>
        <li>How does Vite's reverse proxy work during local development?</li>
        <li>What is the difference between <code>PredictionClientException</code> and <code>PredictionServerException</code>?</li>
        <li>How does <code>ProcessBuilder</code> pass arguments to the Python interpreter?</li>
        <li>Why is it critical to set the working directory in <code>ProcessBuilder.directory()</code>?</li>
        <li>What features did you engineer from the raw transaction fields in Python?</li>
        <li>What is <code>sender_error</code> and how is it mathematically defined?</li>
        <li>What is <code>receiver_error</code> and how is it mathematically defined?</li>
        <li>Why is <code>np.log1p()</code> applied to the transaction amount?</li>
        <li>How are night hours defined in the feature pipeline and why do they matter?</li>
        <li>Why is <code>LabelEncoder</code> used for the transaction type field?</li>
        <li>What is the extreme class imbalance ratio in the PaySim dataset?</li>
        <li>What is <code>scale_pos_weight</code> in XGBoost and how was it calculated?</li>
        <li>Why is standard classification accuracy a useless metric in fraud detection?</li>
        <li>How did you choose the optimal decision threshold of <code>0.900752</code>?</li>
        <li>What is the difference between Precision and Recall in financial fraud?</li>
        <li>Why did you use a 60/20/20 train/validation/test split with stratification?</li>
        <li>What artifacts are bundled inside <code>best_fraud_model_v2.pkl</code>?</li>
        <li>How does <code>joblib</code> differ from standard Python <code>pickle</code>?</li>
        <li>How does the system prevent mathematical overflow on astronomical transaction amounts?</li>
        <li>How is unit testing performed on the controller without starting a full server?</li>
        <li>What is the difference between <code>@WebMvcTest</code> and <code>@SpringBootTest</code>?</li>
        <li>How does Mockito mock <code>PredictionService</code> during unit testing?</li>
        <li>Why did you define <code>PredictionService</code> as an interface?</li>
        <li>What is the role of <code>@ConfigurationPropertiesScan</code> in Spring Boot?</li>
        <li>How does the React frontend update its UI state when the API returns an error?</li>
    </ol>

    <h2>Advanced Questions (Questions 51 – 80)</h2>
    <ol start="51">
        <li>What is an OS pipe buffer deadlock and how did you prevent it in <code>PythonPredictionService</code>?</li>
        <li>Why did you use <code>CompletableFuture.supplyAsync()</code> for reading process streams?</li>
        <li>What happens if the Python prediction script hangs indefinitely?</li>
        <li>How does <code>process.destroyForcibly()</code> work under the hood on Windows vs Linux?</li>
        <li>Why did you extract the JSON substring starting at <code>stdout.indexOf('{')</code>?</li>
        <li>How does data leakage happen when computing the 99th percentile amount, and how did you prevent it?</li>
        <li>Why did Model B (with accounting errors) dramatically outperform Model A (without errors)?</li>
        <li>What XGBoost tree hyperparameters were tuned in <code>retrain_model.py</code>?</li>
        <li>Why was <code>tree_method='hist'</code> selected for XGBoost training?</li>
        <li>How does gradient boosting differ fundamentally from Random Forest?</li>
        <li>What is the exact mathematical loss function optimized by XGBoost for binary classification?</li>
        <li>Why did JDK 26 trigger a <code>MockitoException</code> with inline mock agents?</li>
        <li>How does dynamic proxying in JDK solve bytecode manipulation restrictions?</li>
        <li>What is the memory footprint and lifecycle of a spawned Python subprocess?</li>
        <li>How would you eliminate Python subprocess overhead in a production deployment?</li>
        <li>What is ONNX (Open Neural Network Exchange) and how could it run inside the JVM?</li>
        <li>How would you implement Redis for real-time sliding-window velocity checks?</li>
        <li>Why is double-entry bookkeeping discrepancy such an effective indicator of fraud?</li>
        <li>How does the React frontend ensure that stale verdicts are never shown to analysts?</li>
        <li>How do you handle floating-point precision issues between Java <code>Double</code> and Python <code>float64</code>?</li>
        <li>Why did you use <code>@JsonIgnoreProperties(ignoreUnknown = true)</code> on response DTOs?</li>
        <li>How does Spring Boot autoconfigure the embedded Tomcat web server?</li>
        <li>What thread pool does Tomcat use to service incoming HTTP requests?</li>
        <li>How does the system maintain thread safety across concurrent prediction requests?</li>
        <li>What is the difference between horizontal and vertical scaling for this service?</li>
        <li>Why is statelessness essential for horizontal auto-scaling behind an AWS ALB?</li>
        <li>How does <code>p99_amount</code> act as an anomaly detection threshold?</li>
        <li>What is the purpose of the <code>is_fraud</code> boolean flag vs the raw probability score?</li>
        <li>How would you implement model canary deployments using Spring Cloud Gateway?</li>
        <li>What monitoring metrics would you expose via Spring Boot Actuator and Micrometer?</li>
    </ol>

    <h2>Expert / Cross-Questioning (Questions 81 – 100)</h2>
    <ol start="81">
        <li>If 1,000 requests hit <code>/api/predict</code> per second, how will the current architecture behave?</li>
        <li>Why would spawning 1,000 Python processes per second cause CPU thrashing and out-of-memory (OOM) errors?</li>
        <li>How would you redesign the architecture using Apache Kafka for 10 million transactions a day?</li>
        <li>Why should Kafka topics be partitioned by <code>sender_account_id</code> instead of random round-robin?</li>
        <li>How does concept drift or adversarial fraud drift affect this XGBoost model over time?</li>
        <li>How would you design an automated continuous training pipeline using MLflow and Airflow?</li>
        <li>What happens if a bank fraudster discovers your <code>0.900752</code> decision threshold?</li>
        <li>How would you integrate SHAP (SHapley Additive exPlanations) for regulatory model transparency?</li>
        <li>How does the European Union AI Act or US FCRA impact automated banking fraud rejections?</li>
        <li>Why is false positive reduction often more economically valuable to a bank than raw fraud recall?</li>
        <li>How would you design a circuit breaker using Resilience4j if the ML service begins failing?</li>
        <li>What is the exact database schema you would design for auditing fraud evaluations?</li>
        <li>Why would you choose PostgreSQL with TimescaleDB over a NoSQL database like MongoDB?</li>
        <li>How would you secure the Spring Boot backend using Spring Security and JWT?</li>
        <li>How would you prevent replay attacks on the <code>/api/predict</code> endpoint?</li>
        <li>What are the trade-offs between gRPC sidecars vs in-memory ONNX embedded inference?</li>
        <li>How would you build a multi-stage Docker container that bundles both Java 21 and Python XGBoost?</li>
        <li>What is the difference between supervised fraud detection and unsupervised graph anomaly detection?</li>
        <li>How could Graph Neural Networks (GNNs) detect money laundering rings that XGBoost misses?</li>
        <li>If you had to rewrite this entire project from scratch tomorrow, what would you do differently?</li>
    </ol>
    """

def get_section_26():
    return """
    <h1><span class="section-num">26</span> Questions with Ideal Answers & Follow-ups</h1>

    <!-- Q1 -->
    <div class="qa-card">
        <div class="qa-card-q">Q1: Walk me through what happens when an invalid transaction is submitted.</div>
        <div class="qa-card-short">
            <strong>Short Answer:</strong> When an invalid payload reaches <code>/api/predict</code>, <code>TransactionValidator</code> executes bounds checking before any subprocess is spawned. If errors exist, it immediately returns an HTTP 400 Bad Request containing a list of descriptive error strings.
        </div>
        <div class="qa-card-detail">
            <strong>Detailed Technical Explanation:</strong> In <code>FraudDetectionController.predict()</code>, the incoming <code>TransactionRequest</code> DTO is passed to <code>TransactionValidator.validate(request)</code>. The validator checks if <code>step</code> is between 0 and 23, amounts are non-negative, and the transaction type is in the approved set. If any check fails, the controller constructs a <code>Map.of("errors", errors)</code> response and terminates the request. This fail-fast design ensures expensive child process creation is completely bypassed for garbage data.
        </div>
        <div class="qa-card-followup">
            <strong>Follow-up:</strong> <em>What happens if the client sends a malformed JSON string (e.g. invalid syntax or string in a double field)?</em><br>
            <strong>Follow-up Answer:</strong> Jackson throws an <code>HttpMessageNotReadableException</code> during body parsing. Our <code>GlobalExceptionHandler</code> intercepts this exception via <code>@ExceptionHandler(HttpMessageNotReadableException.class)</code> and returns a clean HTTP 400 JSON response rather than leaking a 500 error or stack trace.
        </div>
    </div>

    <!-- Q2 -->
    <div class="qa-card">
        <div class="qa-card-q">Q2: How did you solve the class imbalance problem during model training?</div>
        <div class="qa-card-short">
            <strong>Short Answer:</strong> With only 0.129% fraud instances in the PaySim dataset (730:1 ratio), I configured XGBoost's <code>scale_pos_weight = 730.0</code> to penalize false negatives, and used Precision-Recall curve threshold optimization to establish an optimal decision threshold of <code>0.900752</code>.
        </div>
        <div class="qa-card-detail">
            <strong>Detailed Technical Explanation:</strong> In extreme class imbalance, standard accuracy is misleading because predicting 'not fraud' yields 99.87% accuracy while failing completely. Techniques like SMOTE (synthetic oversampling) can distort high-dimensional tabular feature correlations. Instead, I computed <code>scale_pos_weight = (y_train == 0).sum() / (y_train == 1).sum()</code>, which scales the gradient of the loss function for positive fraud instances. Because this aggressively pushes predicted probabilities upward, I tuned the classification boundary using the Precision-Recall curve on an untouched validation set, targeting &ge;90% recall while maximizing precision.
        </div>
        <div class="qa-card-followup">
            <strong>Follow-up:</strong> <em>Why did you tune the threshold on the validation set instead of the test set?</em><br>
            <strong>Follow-up Answer:</strong> Tuning the threshold on the test set is a form of data snooping and data leakage. The validation set is used for hyperparameter and threshold selection, while the final evaluation is reported on an untouched test set to ensure realistic out-of-sample generalization.
        </div>
    </div>

    <!-- Q3 -->
    <div class="qa-card">
        <div class="qa-card-q">Q3: Why did you experience an OS pipe buffer deadlock and how did CompletableFuture fix it?</div>
        <div class="qa-card-short">
            <strong>Short Answer:</strong> Operating system pipes have a limited buffer (4KB–64KB). When Java waited for the Python process to finish before draining stdout/stderr, Python blocked when trying to write to the full buffer, resulting in an indefinite circular deadlock.
        </div>
        <div class="qa-card-detail">
            <strong>Detailed Technical Explanation:</strong> When <code>ProcessBuilder.start()</code> launches a subprocess, the JVM creates pipes for stdin, stdout, and stderr. In the original synchronous code, <code>process.waitFor()</code> was called before reading <code>process.getInputStream()</code>. If Python wrote output exceeding the OS pipe buffer capacity, the OS suspended Python until the buffer was read. But Java was waiting for Python to exit before reading, so neither could progress. I resolved this by spawning two asynchronous tasks using <code>CompletableFuture.supplyAsync()</code> to consume stdout and stderr concurrently on separate threads while the main thread waits with a 15-second timeout.
        </div>
        <div class="qa-card-followup">
            <strong>Follow-up:</strong> <em>What thread pool does CompletableFuture.supplyAsync() use by default?</em><br>
            <strong>Follow-up Answer:</strong> By default, it uses the common <code>ForkJoinPool.commonPool()</code>. In a high-throughput production environment, we would supply a custom dedicated <code>ExecutorService</code> (such as a bounded <code>ThreadPoolExecutor</code>) to prevent I/O tasks from saturating the shared ForkJoinPool.
        </div>
    </div>
    """

def get_section_27():
    return """
    <h1><span class="section-num">27</span> 50 Rapid-Fire Technical Questions</h1>
    <p>Fast-paced, high-impact definitions and answers tailored to this project.</p>

    <table>
        <tr>
            <th>#</th>
            <th>Question</th>
            <th>Rapid Technical Answer</th>
        </tr>
        <tr><td>1</td><td>Why Spring Boot?</td><td>Provides production-ready, multi-threaded enterprise REST APIs with embedded Tomcat.</td></tr>
        <tr><td>2</td><td>Why React?</td><td>Virtual DOM enables instant reactive re-rendering of live risk gauges without page refreshes.</td></tr>
        <tr><td>3</td><td>Why Vite?</td><td>Native ES modules provide sub-second development server startup and instant HMR.</td></tr>
        <tr><td>4</td><td>Why XGBoost?</td><td>Gradient boosted decision trees dominate tabular financial data in accuracy and speed.</td></tr>
        <tr><td>5</td><td>GET vs POST?</td><td>GET retrieves resources idempotently; POST submits data to trigger state or inference processing.</td></tr>
        <tr><td>6</td><td>What is CORS?</td><td>Browser security mechanism restricting cross-origin HTTP requests unless explicitly permitted by server.</td></tr>
        <tr><td>7</td><td>HTTP 400 vs 500?</td><td>400 is client error (bad input/validation failure); 500 is internal server error (script crash).</td></tr>
        <tr><td>8</td><td>What is Joblib?</td><td>Optimized Python serializer for NumPy arrays and large Scikit-Learn/XGBoost estimators.</td></tr>
        <tr><td>9</td><td>What is Precision?</td><td>Of all transactions predicted as fraud, how many were actually fraud (TP / [TP + FP]).</td></tr>
        <tr><td>10</td><td>What is Recall?</td><td>Of all actual fraud transactions, how many did the model catch (TP / [TP + FN]).</td></tr>
        <tr><td>11</td><td>What is F1-Score?</td><td>Harmonic mean of Precision and Recall: 2 * (P * R) / (P + R).</td></tr>
        <tr><td>12</td><td>What is scale_pos_weight?</td><td>XGBoost hyperparameter scaling gradient loss for minority positive classes.</td></tr>
        <tr><td>13</td><td>What is sender_error?</td><td><code>|(oldbalanceOrg - amount) - newbalanceOrig|</code> — detects illicit ledger drains.</td></tr>
        <tr><td>14</td><td>What is receiver_error?</td><td><code>|(oldbalanceDest + amount) - newbalanceDest|</code> — detects balance inflation anomalies.</td></tr>
        <tr><td>15</td><td>What is log1p?</td><td>Computes <code>ln(1 + x)</code> to normalize right-skewed financial amount distributions.</td></tr>
        <tr><td>16</td><td>What is a DTO?</td><td>Data Transfer Object: encapsulates data sent across network boundaries without domain logic.</td></tr>
        <tr><td>17</td><td>What is @JsonProperty?</td><td>Jackson annotation mapping JSON keys to Java fields with mismatched naming conventions.</td></tr>
        <tr><td>18</td><td>What is @RestControllerAdvice?</td><td>Global interceptor handling exceptions thrown across all Spring controllers.</td></tr>
        <tr><td>19</td><td>What is ProcessBuilder?</td><td>Java API for creating, configuring, and executing operating system processes.</td></tr>
        <tr><td>20</td><td>What is CompletableFuture?</td><td>Java 8 concurrency abstraction for non-blocking asynchronous task execution and chaining.</td></tr>
        <tr><td>21</td><td>What is PaySim?</td><td>A realistic synthetic financial simulator dataset modeled on real mobile money transactions.</td></tr>
        <tr><td>22</td><td>What is Stratified Split?</td><td>Splitting data such that train, val, and test subsets maintain identical class proportions.</td></tr>
        <tr><td>23</td><td>What is Data Leakage?</td><td>When information from outside the training dataset is mistakenly used to create the model.</td></tr>
        <tr><td>24</td><td>Optimal Threshold?</td><td><code>0.900752</code> — tuned via Precision-Recall curve to guarantee &ge;90% fraud recall.</td></tr>
        <tr><td>25</td><td>What is tree_method='hist'?</td><td>XGBoost histogram binning algorithm that accelerates training by 10x-50x on large datasets.</td></tr>
        <tr><td>26</td><td>What is MockMvc?</td><td>Spring Test utility simulating HTTP requests against MVC controllers without running a web server.</td></tr>
        <tr><td>27</td><td>What is @WebMvcTest?</td><td>Spring Boot test annotation that loads only MVC web components, mocking the service layer.</td></tr>
        <tr><td>28</td><td>What is @SpringBootTest?</td><td>Loads the entire Spring application context for end-to-end integration testing.</td></tr>
        <tr><td>29</td><td>What is Maven Wrapper?</td><td>Self-contained script downloading and executing the exact project Maven version automatically.</td></tr>
        <tr><td>30</td><td>What is Subprocess stdin?</td><td>Standard input stream used by Java to pipe JSON data directly into the Python script.</td></tr>
        <tr><td>31</td><td>What is Subprocess stdout?</td><td>Standard output stream used by Python to print its JSON prediction back to Java.</td></tr>
        <tr><td>32</td><td>What is Subprocess stderr?</td><td>Standard error stream capturing Python stack traces or warnings.</td></tr>
        <tr><td>33</td><td>What is SIGKILL?</td><td>Operating system signal that forces immediate termination of an unresponsive process.</td></tr>
        <tr><td>34</td><td>What is ONNX?</td><td>Open format to represent machine learning models, allowing cross-platform in-memory scoring.</td></tr>
        <tr><td>35</td><td>What is Kafka?</td><td>Distributed event streaming platform capable of handling millions of transactions per second.</td></tr>
        <tr><td>36</td><td>What is Redis?</td><td>In-memory data store used for sub-millisecond feature caching and sliding-window aggregations.</td></tr>
        <tr><td>37</td><td>What is TimescaleDB?</td><td>PostgreSQL extension optimized for high-volume time-series financial audit logs.</td></tr>
        <tr><td>38</td><td>What is Glassmorphism?</td><td>Modern UI design trend featuring translucent cards, blurred backgrounds, and subtle borders.</td></tr>
        <tr><td>39</td><td>What is HMR?</td><td>Hot Module Replacement: replaces modules in a running application without a full reload.</td></tr>
        <tr><td>40</td><td>What is SOP?</td><td>Same-Origin Policy: browser security rule blocking requests across different origins.</td></tr>
        <tr><td>41</td><td>What is Input Sanitization?</td><td>Validating and scrubbing user input to prevent injection attacks and illegal bounds.</td></tr>
        <tr><td>42</td><td>What is Out-of-Bounds Check?</td><td>Rejecting inputs exceeding 2x training maximum to prevent uncalibrated tree extrapolations.</td></tr>
        <tr><td>43</td><td>What is Concept Drift?</td><td>Degradation of model accuracy over time as fraud techniques and user behaviors evolve.</td></tr>
        <tr><td>44</td><td>What is SHAP?</td><td>Cooperative game theory method calculating the exact feature contribution toward a prediction.</td></tr>
        <tr><td>45</td><td>What is Circuit Breaker?</td><td>Design pattern preventing systemic failures by stopping calls to a failing downstream service.</td></tr>
        <tr><td>46</td><td>What is Statelessness?</td><td>Design where server retains no client session data, allowing horizontal scaling.</td></tr>
        <tr><td>47</td><td>What is Tomcat?</td><td>Embedded open-source Java servlet container running the Spring Boot application.</td></tr>
        <tr><td>48</td><td>What is JVM?</td><td>Java Virtual Machine: executes compiled Java bytecode across any operating system.</td></tr>
        <tr><td>49</td><td>What is JDK 26?</td><td>Latest modern Java development kit featuring preview enhancements and strict agent controls.</td></tr>
        <tr><td>50</td><td>What is Single Page App?</td><td>Web app that dynamically rewrites the current page rather than loading entire new pages.</td></tr>
    </table>
    """

def get_section_28():
    return """
    <h1><span class="section-num">28</span> 25 Tricky Questions & Expert Answers</h1>
    <p>Questions interviewers ask to probe whether you genuinely wrote the code or copied a tutorial.</p>

    <!-- Trick 1 -->
    <div class="qa-card">
        <div class="qa-card-q">1. Why did you use `oldbalanceOrg` with "Org" and `newbalanceOrig` with "Orig"?</div>
        <div class="qa-card-short"><strong>Answer:</strong> That was an asymmetric naming convention in the original PaySim dataset benchmark. In Java, I mapped both cleanly using Jackson's <code>@JsonProperty("oldbalanceOrg")</code> and <code>@JsonProperty("newbalanceOrig")</code>, preserving wire compatibility with the dataset and frontend while maintaining clean Java conventions.</div>
    </div>

    <!-- Trick 2 -->
    <div class="qa-card">
        <div class="qa-card-q">2. If you retrain the model, why must you update both the model weights AND the threshold?</div>
        <div class="qa-card-short"><strong>Answer:</strong> The decision threshold (0.900752) is directly tied to the probability calibration produced by the specific tree structure and <code>scale_pos_weight</code>. Retraining shifts the predicted probability distribution, meaning a threshold tuned on Model 1 will produce erratic precision/recall metrics on Model 2. Our script bundles both inside the unified <code>best_fraud_model_v2.pkl</code> artifact.</div>
    </div>

    <!-- Trick 3 -->
    <div class="qa-card">
        <div class="qa-card-q">3. What happens if Python prints a warning (like a FutureWarning) to stdout before printing the JSON?</div>
        <div class="qa-card-short"><strong>Answer:</strong> Naive <code>ObjectMapper.readValue(stdout)</code> would fail with a JSON parse exception. To prevent this, our <code>PythonPredictionService</code> specifically locates the first open curly brace using <code>int startIndex = stdout.indexOf('{')</code> and parses only the JSON slice.</div>
    </div>

    <!-- Trick 4 -->
    <div class="qa-card">
        <div class="qa-card-q">4. Why did you use `tree_method='hist'` instead of the default exact greedy algorithm in XGBoost?</div>
        <div class="qa-card-short"><strong>Answer:</strong> The PaySim dataset has over 6.36 million rows. The exact greedy algorithm evaluates all continuous split points, taking hours to train. The histogram-based method bins continuous features into discrete buckets, reducing training time from hours to under 2 minutes on CPU with virtually zero loss in accuracy.</div>
    </div>

    <!-- Trick 5 -->
    <div class="qa-card">
        <div class="qa-card-q">5. What happens if two analysts submit predictions at the exact same millisecond?</div>
        <div class="qa-card-short"><strong>Answer:</strong> Spring Boot's Tomcat container allocates separate worker threads from its thread pool for each incoming HTTP request. Each thread executes <code>PythonPredictionService.predict()</code> independently, spawning its own isolated Python child process with distinct memory space and I/O streams. The service is completely thread-safe.</div>
    </div>
    """

def get_section_29():
    return """
    <h1><span class="section-num">29</span> Project Defense Section</h1>
    <p>Strategies for defending your architecture when an interviewer aggressively challenges your decisions.</p>

    <div class="qa-card">
        <div class="qa-card-q">Challenge: "Your architecture is terrible. Spawning a Python child process for every HTTP request is slow and unscalable!"</div>
        <div class="qa-card-detail">
            <strong>How to Defend:</strong><br>
            <em>"You're entirely right that process spawning has an overhead of roughly 60ms and is not suitable for 10,000 transactions per second. However, for our current tier of analyst simulation and medium-volume transactional verification, it provided three massive architectural advantages: complete process isolation (a Python segmentation fault cannot crash the JVM), zero JNI/C++ binding complexity, and the ability for data scientists to update Python dependencies without recompiling the Java gateway.<br><br>
            For a high-throughput production roadmap, I have already benchmarked the migration path: exporting the model to ONNX format and evaluating it directly in-process using onnxruntime inside the JVM, which cuts latency to under 2ms without subprocess overhead."</em>
        </div>
    </div>

    <div class="qa-card">
        <div class="qa-card-q">Challenge: "Why did you use XGBoost? A simple logistic regression or deep neural network would be much better!"</div>
        <div class="qa-card-detail">
            <strong>How to Defend:</strong><br>
            <em>"Logistic regression assumes linear decision boundaries and independent features, but financial fraud relies on non-linear interactions—such as the interaction between nighttime hours, transfer type, and account balance discrepancies. Logistic regression fails to capture these without manual polynomial feature expansion.<br><br>
            Deep neural networks, on the other hand, are notoriously prone to overfitting tabular records, require extensive normalization, and need GPU infrastructure. Empirical benchmarks (such as Grinsztajn et al., 2022) prove that gradient boosted decision trees consistently outperform deep models on tabular datasets while requiring significantly less compute."</em>
        </div>
    </div>

    <div class="qa-card">
        <div class="qa-card-q">Challenge: "Why didn't you build a microservices architecture with Kafka, Kubernetes, and Redis right from the start?"</div>
        <div class="qa-card-detail">
            <strong>How to Defend:</strong><br>
            <em>"Premature distributed complexity is the number one cause of failed software projects. Building a distributed Kafka cluster with multi-node state stores for an initial prototype introduces massive network overhead, eventual consistency debugging, and deployment friction. I chose a clean, decoupled modular monolith architecture first: proving the machine learning efficacy and establishing strict API contracts. Because the endpoints are completely stateless, transitioning to a distributed Kafka pipeline when traffic demands it is straightforward and low-risk."</em>
        </div>
    </div>
    """

def get_section_30():
    return """
    <h1><span class="section-num">30</span> Final Technical Cheat Sheet</h1>
    <p>A quick 2-page revision summary to review 10 minutes before your technical interview.</p>

    <table>
        <tr>
            <th>Category</th>
            <th>Key Technical Facts & Numbers to Mention</th>
        </tr>
        <tr>
            <td><strong>Dataset</strong></td>
            <td>PaySim (<code>Fraud.csv</code>), 6,362,620 transactions, 8,213 frauds (0.129% fraud rate). Fraud only in TRANSFER & CASH_OUT.</td>
        </tr>
        <tr>
            <td><strong>Features</strong></td>
            <td>10 features: <code>amount</code>, <code>log_amount</code>, <code>is_high_amount</code> (p99), <code>hour</code> (step % 24), <code>is_night</code>, <code>balance_diff_orig</code>, <code>balance_diff_dest</code>, <code>type_enc</code>, <code>sender_error</code>, <code>receiver_error</code>.</td>
        </tr>
        <tr>
            <td><strong>Model</strong></td>
            <td>XGBoost (<code>XGBClassifier</code>, 100 trees, depth 6, lr 0.1, <code>tree_method='hist'</code>, <code>scale_pos_weight=730.0</code>).</td>
        </tr>
        <tr>
            <td><strong>Threshold</strong></td>
            <td><strong>0.900752</strong> (tuned on validation set via PR curve to guarantee &ge;90% recall while maximizing precision).</td>
        </tr>
        <tr>
            <td><strong>Backend</strong></td>
            <td>Spring Boot 3.3.4, Java 21/26, Spring Web MVC, Jakarta Validation, Jackson, Tomcat on port 5000.</td>
        </tr>
        <tr>
            <td><strong>IPC Concurrency</strong></td>
            <td><code>ProcessBuilder</code>, working dir set to <code>ml_training</code>, asynchronous stream readers via <code>CompletableFuture</code> to prevent pipe deadlocks, 15s timeout.</td>
        </tr>
        <tr>
            <td><strong>Frontend</strong></td>
            <td>React 18, Vite 5 (proxy <code>/api</code> &rarr; 5000), 3-tier risk canvas (Safe &lt;50%, Review 50-90.08%, Fraud &ge;90.08%).</td>
        </tr>
        <tr>
            <td><strong>Testing</strong></td>
            <td>6 automated tests: <code>FraudDetectionControllerTest</code> (MockMvc slice) & <code>PythonPredictionServiceIntegrationTest</code> (Live ML test).</td>
        </tr>
    </table>
    """

def get_section_31():
    return """
    <h1><span class="section-num">31</span> 20-Round Technical Mock Interview</h1>
    <p>A progressive simulation of a grueling 45-minute technical interview, increasing from basic questions to architectural cross-examination.</p>

    <!-- Round 1 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 1: "Can you give me an overview of what you built?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "I built an end-to-end Bank Fraud Detection and Risk Analytics platform. It features a reactive React dashboard where fraud analysts simulate and review transactions, a Spring Boot 3 REST API gateway that validates input integrity, and an XGBoost machine learning model trained on 6.36 million financial records to detect real-time transaction anomalies."
        </div>
    </div>

    <!-- Round 2 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 2: "Why did you use Spring Boot instead of Node.js?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "I originally prototyped the backend with Node.js Express, but migrated to Spring Boot 3 for enterprise reliability. Spring Boot gives us strong typing, mature validation frameworks, and multi-threaded worker pools. In our architecture, safely managing background processes and asynchronous stream consumption is far more robust in Java than in Node's single-threaded event loop."
        </div>
    </div>

    <!-- Round 3 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 3: "What specific features did you engineer for the ML model?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "The most impactful features were two accounting error metrics: sender ledger error, which checks if old balance minus transfer amount equals new balance, and receiver ledger error. I also engineered log-transformed amount, a binary 99th percentile high-amount flag, transaction hour (step modulo 24), and an off-peak night-time flag."
        </div>
    </div>

    <!-- Round 4 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 4: "Why did you choose a decision threshold of 0.9008 instead of the default 0.50?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "Because we used <code>scale_pos_weight = 730.0</code> to handle severe class imbalance, predicted probabilities were scaled aggressively upward. A default 0.50 threshold generated excessive false alarms. Using a Precision-Recall curve on an isolated validation set, 0.900752 was the mathematically optimal threshold that maintained &ge;90% recall on fraud while maximizing operational precision."
        </div>
    </div>

    <!-- Round 5 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 5: "What was the most challenging bug you encountered in the backend?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "An operating system pipe buffer deadlock. When Java launched the Python process and called <code>process.waitFor()</code> synchronously before draining standard output, the OS pipe buffer filled up, causing Python to block on write and Java to wait on exit. I solved it by implementing asynchronous stream consumption using <code>CompletableFuture.supplyAsync()</code> to continuously drain stdout and stderr."
        </div>
    </div>

    <!-- Round 6 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 6: "How did you prevent data leakage during model training?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "I enforced strict train/validation/test isolation before computing dataset statistics. Specifically, the 99th percentile transaction amount threshold was computed strictly on <code>X_train</code> and then applied as a static cutoff to the validation and test sets. Computing quantiles across the entire dataset prior to splitting would leak test distribution metrics into training."
        </div>
    </div>

    <!-- Round 7 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 7: "How does the frontend handle API errors?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "When the backend returns an HTTP 400 or 500, the React <code>handleSubmit()</code> catches the non-200 response, parses the JSON payload, and sets the <code>apiErrors</code> state hook. The UI dynamically renders an accessible red error banner listing all validation issues while keeping form inputs intact for quick correction."
        </div>
    </div>

    <!-- Round 8 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 8: "Why did you use @JsonProperty on the TransactionRequest DTO?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "The PaySim dataset and original frontend had asymmetric property names—<code>oldbalanceOrg</code> ending in 'Org' versus <code>newbalanceOrig</code> ending in 'Orig'. <code>@JsonProperty</code> allowed me to preserve exact wire compatibility with incoming JSON while adhering to clean Java camelCase encapsulation."
        </div>
    </div>

    <!-- Round 9 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 9: "How do you test the controller without running the Python script?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "In <code>FraudDetectionControllerTest</code>, I used <code>@WebMvcTest</code> combined with Mockito's <code>@MockBean private PredictionService predictionService</code>. This spins up an isolated Spring MVC slice that validates HTTP routing, validation rules, and JSON output in under 1.5 seconds without touching Python or the filesystem."
        </div>
    </div>

    <!-- Round 10 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 10: "What happens if a user inputs a transaction amount of 100 trillion dollars?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "It passes numeric schema validation in Java, but the Python inference pipeline contains an explicit safety guard: if amount exceeds twice the maximum training amount (~92.4 million), it raises a <code>ValueError</code> stating the amount exceeds realistic bounds. Java catches this, maps it to a <code>PredictionClientException</code>, and returns HTTP 400."
        </div>
    </div>

    <!-- Round 11 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 11: "Why did you create PredictionService as an interface?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "To adhere to the Dependency Inversion Principle. It decouples the controller from the specific process-based implementation, allowing us to swap in an in-memory ONNX service or gRPC client in the future without changing a single line in the controller. It also solved a JDK 26 Mockito bytecode mocking issue by enabling dynamic proxy mocking."
        </div>
    </div>

    <!-- Round 12 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 12: "How does the Vite reverse proxy work in development?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "In <code>vite.config.js</code>, I configured a proxy rule mapping any path starting with <code>/api</code> to <code>http://localhost:5000</code> with <code>changeOrigin: true</code>. This allows the frontend to issue relative requests to <code>/api/predict</code> without triggering browser CORS preflight blocks during development."
        </div>
    </div>

    <!-- Round 13 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 13: "What is the memory and CPU overhead of spawning Python per request?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "Each Python invocation takes roughly 60ms to 90ms of CPU time and consumes ~80MB of RAM to load the interpreter and Joblib artifact into memory before terminating. Under low to moderate traffic, this is completely fine, but at enterprise scale it would cause CPU thrashing."
        </div>
    </div>

    <!-- Round 14 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 14: "How would you eliminate the Python process spawning overhead entirely?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "By converting the trained XGBoost model to ONNX format using <code>onnxmltools</code>. We can then load the model directly into the Java JVM using Microsoft's <code>onnxruntime</code> Java package, evaluating predictions in-memory in under 2 milliseconds with zero process spawning."
        </div>
    </div>

    <!-- Round 15 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 15: "Why did you choose PostgreSQL over MongoDB for future persistence?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "Banking transactions are fundamentally relational and require strict ACID guarantees. Financial ledgers cannot tolerate eventual consistency or lost writes. PostgreSQL provides robust transactional atomicity, foreign key constraints between accounts and transactions, and can be extended with TimescaleDB for high-speed time-series analytics."
        </div>
    </div>

    <!-- Round 16 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 16: "How would you scale this application to 10 million transactions a day?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "I would introduce Apache Kafka as an asynchronous event backbone. The Spring Boot gateway would ingest transactions, perform schema validation, and publish them to a partitioned <code>raw-transactions</code> topic. A pool of worker microservices with embedded ONNX models would consume partitions in parallel, write risk scores back to Kafka, and push alerts via WebSockets."
        </div>
    </div>

    <!-- Round 17 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 17: "How would you prevent replay attacks on the prediction endpoint?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "By requiring an idempotency key (such as a UUID) in an <code>Idempotency-Key</code> HTTP header or transaction payload. The backend would store processed idempotency keys in Redis with an expiration window (e.g. 24 hours). If a duplicate key is received, it returns the cached verdict without re-evaluating."
        </div>
    </div>

    <!-- Round 18 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 18: "What happens if a bank fraudster figures out your 0.9008 threshold?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "Adversaries could probe the API to discover transaction amounts that score just below 0.9008. To counter this, production systems introduce random jitter to decision boundaries, use ensemble models with dynamic thresholds, and implement rate-limiting and behavioral anomaly detection on probing accounts."
        </div>
    </div>

    <!-- Round 19 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 19: "How would you monitor model accuracy and drift in production?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "I would implement continuous monitoring on incoming feature distributions using Prometheus and Grafana. By calculating the Population Stability Index (PSI) or Kolmogorov-Smirnov distance between incoming transactions and the training baseline, we can detect feature drift before accuracy drops, automatically alerting the ML engineering team to retrain."
        </div>
    </div>

    <!-- Round 20 -->
    <div class="qa-card">
        <div class="qa-card-q">Round 20: "If you had one more month to work on this, what would you build?"</div>
        <div class="qa-card-detail">
            <strong>Candidate:</strong> "I would implement three high-priority features: first, in-JVM ONNX model inference to achieve sub-2ms evaluation; second, SHAP waterfall charts on the React dashboard so fraud investigators can see the top 3 reasons why a transaction was flagged; and third, a Redis-backed sliding-window velocity engine to detect rapid-fire account draining in real time."
        </div>
    </div>
    """
