package com.bankfraud;

import com.bankfraud.config.MlProperties;
import com.bankfraud.dto.PredictionResponse;
import com.bankfraud.dto.TransactionRequest;
import com.bankfraud.exception.PredictionClientException;
import com.bankfraud.service.PythonPredictionService;
import com.fasterxml.jackson.databind.ObjectMapper;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;

import static org.junit.jupiter.api.Assertions.assertFalse;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertThrows;
import static org.junit.jupiter.api.Assertions.assertTrue;

@SpringBootTest
class PythonPredictionServiceIntegrationTest {

    @Autowired
    private PythonPredictionService predictionService;

    @Autowired
    private MlProperties mlProperties;

    @Autowired
    private ObjectMapper objectMapper;

    @Test
    @DisplayName("Python prediction service executes python script and returns valid probability")
    void testEndToEndPrediction() {
        TransactionRequest req = new TransactionRequest(
                10,
                5000.0,
                "PAYMENT",
                10000.0,
                5000.0,
                0.0,
                5000.0
        );

        PredictionResponse response = predictionService.predict(req);

        assertNotNull(response);
        assertNotNull(response.getFraudProbability());
        assertNotNull(response.getThreshold());
        assertNotNull(response.getIsFraud());
        assertTrue(response.getFraudProbability() >= 0.0 && response.getFraudProbability() <= 1.0);
        assertFalse(response.getIsFraud());
    }

    @Test
    @DisplayName("Python prediction service throws client exception when amount is unreasonably high")
    void testUnrealisticAmount() {
        TransactionRequest req = new TransactionRequest(
                10,
                1e13,
                "PAYMENT",
                1e13,
                0.0,
                0.0,
                1e13
        );

        PredictionClientException ex = assertThrows(PredictionClientException.class, () -> {
            predictionService.predict(req);
        });

        assertTrue(ex.getMessage().contains("Amount exceeds realistic bounds"));
    }
}
