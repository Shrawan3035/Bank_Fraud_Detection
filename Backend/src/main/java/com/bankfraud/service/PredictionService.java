package com.bankfraud.service;

import com.bankfraud.dto.PredictionResponse;
import com.bankfraud.dto.TransactionRequest;

public interface PredictionService {
    PredictionResponse predict(TransactionRequest request);
}
