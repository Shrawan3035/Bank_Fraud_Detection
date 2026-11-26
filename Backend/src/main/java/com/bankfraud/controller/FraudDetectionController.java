package com.bankfraud.controller;

import com.bankfraud.dto.HealthResponse;
import com.bankfraud.dto.PredictionResponse;
import com.bankfraud.dto.TransactionRequest;
import com.bankfraud.service.PredictionService;
import com.bankfraud.service.TransactionValidator;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

@RestController
public class FraudDetectionController {

    private final TransactionValidator validator;
    private final PredictionService predictionService;

    public FraudDetectionController(TransactionValidator validator, PredictionService predictionService) {
        this.validator = validator;
        this.predictionService = predictionService;
    }

    @GetMapping("/health")
    public ResponseEntity<HealthResponse> health() {
        return ResponseEntity.ok(new HealthResponse("ok", "Bank Fraud Detection API is running."));
    }

    @PostMapping("/api/predict")
    public ResponseEntity<?> predict(@RequestBody(required = false) TransactionRequest request) {
        List<String> errors = validator.validate(request);
        if (!errors.isEmpty()) {
            Map<String, Object> errorBody = new HashMap<>();
            errorBody.put("errors", errors);
            return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(errorBody);
        }

        PredictionResponse response = predictionService.predict(request);
        return ResponseEntity.ok(response);
    }
}
