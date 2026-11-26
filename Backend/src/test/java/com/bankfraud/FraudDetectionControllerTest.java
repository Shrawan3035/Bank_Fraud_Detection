package com.bankfraud;

import com.bankfraud.controller.FraudDetectionController;
import com.bankfraud.dto.PredictionResponse;
import com.bankfraud.service.PredictionService;
import com.bankfraud.service.TransactionValidator;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.autoconfigure.web.servlet.WebMvcTest;
import org.springframework.boot.test.mock.mockito.MockBean;
import org.springframework.context.annotation.Import;
import org.springframework.http.MediaType;
import org.springframework.test.web.servlet.MockMvc;

import static org.hamcrest.Matchers.hasItem;
import static org.hamcrest.Matchers.is;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.Mockito.when;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.get;
import static org.springframework.test.web.servlet.request.MockMvcRequestBuilders.post;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.jsonPath;
import static org.springframework.test.web.servlet.result.MockMvcResultMatchers.status;

@WebMvcTest(FraudDetectionController.class)
@Import(TransactionValidator.class)
class FraudDetectionControllerTest {

    @Autowired
    private MockMvc mockMvc;

    @MockBean
    private PredictionService predictionService;

    @Test
    @DisplayName("GET /health should return 200 OK with status message")
    void testHealthEndpoint() throws Exception {
        mockMvc.perform(get("/health"))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.status", is("ok")))
                .andExpect(jsonPath("$.message", is("Bank Fraud Detection API is running.")));
    }

    @Test
    @DisplayName("POST /api/predict with empty payload returns 400 with validation errors")
    void testPredictMissingFields() throws Exception {
        mockMvc.perform(post("/api/predict")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content("{}"))
                .andExpect(status().isBadRequest())
                .andExpect(jsonPath("$.errors", hasItem("Transaction Hour is required.")))
                .andExpect(jsonPath("$.errors", hasItem("Transaction Amount is required.")))
                .andExpect(jsonPath("$.errors", hasItem("Sender Balance Before is required.")));
    }

    @Test
    @DisplayName("POST /api/predict with invalid hour (> 23) and negative amount returns 400")
    void testPredictInvalidBounds() throws Exception {
        String invalidJson = """
                {
                  "step": 25,
                  "amount": -50.0,
                  "type": "INVALID_TYPE",
                  "oldbalanceOrg": 100.0,
                  "newbalanceOrig": 50.0,
                  "oldbalanceDest": 0.0,
                  "newbalanceDest": 50.0
                }
                """;

        mockMvc.perform(post("/api/predict")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(invalidJson))
                .andExpect(status().isBadRequest())
                .andExpect(jsonPath("$.errors", hasItem("Transaction Hour must be an integer between 0 and 23.")))
                .andExpect(jsonPath("$.errors", hasItem("Transaction Amount must be a non-negative number.")))
                .andExpect(jsonPath("$.errors", hasItem("Transaction Type must be one of: CASH_IN, CASH_OUT, DEBIT, PAYMENT, TRANSFER.")));
    }

    @Test
    @DisplayName("POST /api/predict with valid data returns prediction response")
    void testPredictValid() throws Exception {
        when(predictionService.predict(any())).thenReturn(new PredictionResponse(0.003487, false, 0.900752));

        String validJson = """
                {
                  "step": 10,
                  "amount": 5000.0,
                  "type": "PAYMENT",
                  "oldbalanceOrg": 10000.0,
                  "newbalanceOrig": 5000.0,
                  "oldbalanceDest": 0.0,
                  "newbalanceDest": 5000.0
                }
                """;

        mockMvc.perform(post("/api/predict")
                        .contentType(MediaType.APPLICATION_JSON)
                        .content(validJson))
                .andExpect(status().isOk())
                .andExpect(jsonPath("$.fraud_probability", is(0.003487)))
                .andExpect(jsonPath("$.is_fraud", is(false)))
                .andExpect(jsonPath("$.threshold", is(0.900752)));
    }
}
