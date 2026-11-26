package com.bankfraud.service;

import com.bankfraud.config.MlProperties;
import com.bankfraud.dto.PredictionResponse;
import com.bankfraud.dto.TransactionRequest;
import com.bankfraud.exception.PredictionClientException;
import com.bankfraud.exception.PredictionServerException;
import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.stereotype.Service;

import java.io.BufferedReader;
import java.io.BufferedWriter;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.io.OutputStream;
import java.io.OutputStreamWriter;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.concurrent.CompletableFuture;
import java.util.concurrent.TimeUnit;
import java.util.stream.Collectors;

@Service
public class PythonPredictionService implements PredictionService {

    private static final Logger log = LoggerFactory.getLogger(PythonPredictionService.class);

    private final MlProperties mlProperties;
    private final ObjectMapper objectMapper;

    public PythonPredictionService(MlProperties mlProperties, ObjectMapper objectMapper) {
        this.mlProperties = mlProperties;
        this.objectMapper = objectMapper;
    }

    @Override
    public PredictionResponse predict(TransactionRequest request) {
        Path scriptPath = resolveScriptPath();
        if (!Files.exists(scriptPath)) {
            log.error("ML prediction script not found at resolved path: {}", scriptPath.toAbsolutePath());
            throw new PredictionServerException("Prediction script not found at: " + scriptPath.toAbsolutePath());
        }

        String jsonPayload;
        try {
            jsonPayload = objectMapper.writeValueAsString(request);
        } catch (Exception e) {
            throw new PredictionServerException("Failed to serialize transaction payload: " + e.getMessage());
        }

        Process process;
        try {
            ProcessBuilder pb = new ProcessBuilder(
                    mlProperties.getPythonCommand(),
                    scriptPath.toAbsolutePath().toString()
            );
            pb.directory(scriptPath.getParent().toFile());
            process = pb.start();
        } catch (Exception e) {
            log.error("Failed to start Python process: {}", e.getMessage(), e);
            throw new PredictionServerException("Failed to spawn Python process: " + e.getMessage());
        }

        try {
            // Write input payload to stdin and close
            try (OutputStream os = process.getOutputStream();
                 BufferedWriter writer = new BufferedWriter(new OutputStreamWriter(os, StandardCharsets.UTF_8))) {
                writer.write(jsonPayload);
                writer.flush();
            }

            // Read output asynchronously to prevent process deadlocks
            CompletableFuture<String> stdoutFuture = CompletableFuture.supplyAsync(() -> readStream(process.getInputStream()));
            CompletableFuture<String> stderrFuture = CompletableFuture.supplyAsync(() -> readStream(process.getErrorStream()));

            boolean finished = process.waitFor(mlProperties.getTimeoutSeconds(), TimeUnit.SECONDS);
            if (!finished) {
                process.destroyForcibly();
                throw new PredictionServerException("Prediction process timed out after " + mlProperties.getTimeoutSeconds() + "s.");
            }

            int exitCode = process.exitValue();
            String stdout = stdoutFuture.get(2, TimeUnit.SECONDS).trim();
            String stderr = stderrFuture.get(2, TimeUnit.SECONDS).trim();

            if (exitCode != 0) {
                log.warn("Python prediction exited with non-zero code {}. stderr: {}, stdout: {}", exitCode, stderr, stdout);
                checkAndThrowIfClientError(stdout);
                throw new PredictionServerException("Prediction script failed.", !stderr.isBlank() ? stderr : stdout);
            }

            checkAndThrowIfClientError(stdout);

            int jsonStartIndex = stdout.indexOf('{');
            if (jsonStartIndex < 0) {
                throw new PredictionServerException("Failed to parse prediction result. No JSON object in output.", stdout);
            }

            String jsonStr = stdout.substring(jsonStartIndex);
            return objectMapper.readValue(jsonStr, PredictionResponse.class);

        } catch (PredictionClientException | PredictionServerException e) {
            throw e;
        } catch (Exception e) {
            log.error("Error during prediction execution: {}", e.getMessage(), e);
            throw new PredictionServerException("Failed to execute prediction: " + e.getMessage());
        } finally {
            if (process.isAlive()) {
                process.destroyForcibly();
            }
        }
    }

    private void checkAndThrowIfClientError(String stdout) {
        if (stdout == null || stdout.isBlank()) {
            return;
        }
        int jsonStartIndex = stdout.indexOf('{');
        if (jsonStartIndex >= 0) {
            try {
                String jsonPart = stdout.substring(jsonStartIndex);
                JsonNode node = objectMapper.readTree(jsonPart);
                if (node.has("error")) {
                    throw new PredictionClientException(node.get("error").asText());
                }
            } catch (PredictionClientException pce) {
                throw pce;
            } catch (Exception ignored) {
                // Not valid JSON, ignore and continue
            }
        }
    }

    private String readStream(InputStream is) {
        try (BufferedReader reader = new BufferedReader(new InputStreamReader(is, StandardCharsets.UTF_8))) {
            return reader.lines().collect(Collectors.joining(System.lineSeparator()));
        } catch (Exception e) {
            return "";
        }
    }

    public Path resolveScriptPath() {
        Path configured = Paths.get(mlProperties.getScriptPath());
        if (configured.isAbsolute() && Files.exists(configured)) {
            return configured;
        }

        Path cwd = Paths.get(System.getProperty("user.dir", "."));
        Path c1 = cwd.resolve(configured).normalize();
        if (Files.exists(c1)) {
            return c1;
        }

        Path c2 = cwd.resolve("Backend").resolve(configured).normalize();
        if (Files.exists(c2)) {
            return c2;
        }

        Path c3 = cwd.resolve("ml_training").resolve("predict.py").normalize();
        if (Files.exists(c3)) {
            return c3;
        }

        Path c4 = cwd.resolve("Backend").resolve("ml_training").resolve("predict.py").normalize();
        if (Files.exists(c4)) {
            return c4;
        }

        return c1;
    }
}
