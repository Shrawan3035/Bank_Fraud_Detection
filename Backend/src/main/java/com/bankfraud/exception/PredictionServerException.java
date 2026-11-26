package com.bankfraud.exception;

public class PredictionServerException extends RuntimeException {

    private final String detail;

    public PredictionServerException(String message) {
        super(message);
        this.detail = null;
    }

    public PredictionServerException(String message, String detail) {
        super(message);
        this.detail = detail;
    }

    public String getDetail() {
        return detail;
    }
}
