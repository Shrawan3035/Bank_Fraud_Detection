package com.bankfraud.dto;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonProperty;

@JsonIgnoreProperties(ignoreUnknown = true)
public class PredictionResponse {

    @JsonProperty("fraud_probability")
    private Double fraudProbability;

    @JsonProperty("is_fraud")
    private Boolean isFraud;

    private Double threshold;

    public PredictionResponse() {
    }

    public PredictionResponse(Double fraudProbability, Boolean isFraud, Double threshold) {
        this.fraudProbability = fraudProbability;
        this.isFraud = isFraud;
        this.threshold = threshold;
    }

    public Double getFraudProbability() {
        return fraudProbability;
    }

    public void setFraudProbability(Double fraudProbability) {
        this.fraudProbability = fraudProbability;
    }

    public Boolean getIsFraud() {
        return isFraud;
    }

    public void setIsFraud(Boolean isFraud) {
        this.isFraud = isFraud;
    }

    public Double getThreshold() {
        return threshold;
    }

    public void setThreshold(Double threshold) {
        this.threshold = threshold;
    }
}
