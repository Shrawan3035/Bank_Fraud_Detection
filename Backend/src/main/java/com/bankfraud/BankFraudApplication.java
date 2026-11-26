package com.bankfraud;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.boot.context.properties.ConfigurationPropertiesScan;

@SpringBootApplication
@ConfigurationPropertiesScan
public class BankFraudApplication {

    public static void main(String[] args) {
        SpringApplication.run(BankFraudApplication.class, args);
    }
}
