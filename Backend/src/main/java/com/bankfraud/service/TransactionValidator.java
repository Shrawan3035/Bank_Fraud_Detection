package com.bankfraud.service;

import com.bankfraud.dto.TransactionRequest;
import org.springframework.stereotype.Component;

import java.util.ArrayList;
import java.util.List;
import java.util.Set;

@Component
public class TransactionValidator {

    private static final List<String> VALID_TYPES = List.of(
            "CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"
    );

    public List<String> validate(TransactionRequest req) {
        List<String> errors = new ArrayList<>();

        if (req == null) {
            errors.add("Request body is required.");
            return errors;
        }

        if (req.getStep() == null) {
            errors.add("Transaction Hour is required.");
        } else if (req.getStep() < 0 || req.getStep() > 23) {
            errors.add("Transaction Hour must be an integer between 0 and 23.");
        }

        if (req.getAmount() == null) {
            errors.add("Transaction Amount is required.");
        } else if (req.getAmount() < 0) {
            errors.add("Transaction Amount must be a non-negative number.");
        }

        if (req.getType() == null || !VALID_TYPES.contains(req.getType())) {
            errors.add("Transaction Type must be one of: " + String.join(", ", VALID_TYPES) + ".");
        }

        validateBalance(req.getOldbalanceOrg(), "Sender Balance Before", errors);
        validateBalance(req.getNewbalanceOrig(), "Sender Balance After", errors);
        validateBalance(req.getOldbalanceDest(), "Receiver Balance Before", errors);
        validateBalance(req.getNewbalanceDest(), "Receiver Balance After", errors);

        return errors;
    }

    private void validateBalance(Double val, String label, List<String> errors) {
        if (val == null) {
            errors.add(label + " is required.");
        } else if (val < 0) {
            errors.add(label + " must be a non-negative number.");
        }
    }
}
