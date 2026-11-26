package com.bankfraud.dto;

import com.fasterxml.jackson.annotation.JsonProperty;

public class TransactionRequest {

    private Integer step;
    private Double amount;
    private String type;

    @JsonProperty("oldbalanceOrg")
    private Double oldbalanceOrg;

    @JsonProperty("newbalanceOrig")
    private Double newbalanceOrig;

    @JsonProperty("oldbalanceDest")
    private Double oldbalanceDest;

    @JsonProperty("newbalanceDest")
    private Double newbalanceDest;

    public TransactionRequest() {
    }

    public TransactionRequest(Integer step, Double amount, String type,
                              Double oldbalanceOrg, Double newbalanceOrig,
                              Double oldbalanceDest, Double newbalanceDest) {
        this.step = step;
        this.amount = amount;
        this.type = type;
        this.oldbalanceOrg = oldbalanceOrg;
        this.newbalanceOrig = newbalanceOrig;
        this.oldbalanceDest = oldbalanceDest;
        this.newbalanceDest = newbalanceDest;
    }

    public Integer getStep() {
        return step;
    }

    public void setStep(Integer step) {
        this.step = step;
    }

    public Double getAmount() {
        return amount;
    }

    public void setAmount(Double amount) {
        this.amount = amount;
    }

    public String getType() {
        return type;
    }

    public void setType(String type) {
        this.type = type;
    }

    public Double getOldbalanceOrg() {
        return oldbalanceOrg;
    }

    public void setOldbalanceOrg(Double oldbalanceOrg) {
        this.oldbalanceOrg = oldbalanceOrg;
    }

    public Double getNewbalanceOrig() {
        return newbalanceOrig;
    }

    public void setNewbalanceOrig(Double newbalanceOrig) {
        this.newbalanceOrig = newbalanceOrig;
    }

    public Double getOldbalanceDest() {
        return oldbalanceDest;
    }

    public void setOldbalanceDest(Double oldbalanceDest) {
        this.oldbalanceDest = oldbalanceDest;
    }

    public Double getNewbalanceDest() {
        return newbalanceDest;
    }

    public void setNewbalanceDest(Double newbalanceDest) {
        this.newbalanceDest = newbalanceDest;
    }
}
