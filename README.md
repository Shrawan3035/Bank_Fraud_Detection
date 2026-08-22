# Bank Fraud Detection

A machine learning project for detecting fraudulent financial transactions using transaction details such as amount, transaction type, time, and account balance changes.

## Project Overview

The project uses a dataset containing more than **6.3 million financial transactions**.  
The goal is to classify each transaction as:

- **0 - Not Fraud**
- **1 - Fraud**

The dataset is highly imbalanced because fraudulent transactions are very rare compared with normal transactions.

## Tools Used

- Python
- Pandas
- Scikit-learn
- XGBoost
- Matplotlib
- Seaborn

## Project Workflow

1. Load and understand the transaction dataset
2. Perform data cleaning and exploratory data analysis
3. Check missing values and transaction patterns
4. Create useful features from the existing data
5. Handle the imbalanced fraud dataset using class weighting
6. Split the data into training and testing sets
7. Train multiple classification models
8. Compare the models and select the final model

## Feature Engineering

Some useful features created during the project include:

- **Sender balance change** - difference between the sender's balance before and after a transaction
- **Receiver balance change** - difference between the receiver's balance before and after a transaction
- **Transaction hour** - derived from the transaction time step
- **Night transaction flag** - identifies transactions occurring during selected night hours
- **High-amount transaction flag** - identifies transactions in the top 1% by amount
- **Log-transformed amount** - reduces the effect of very large transaction values
- **Encoded transaction type** - converts transaction categories into numerical form for model training

## Handling Class Imbalance

Fraud cases are much fewer than normal transactions.

Instead of creating additional fraud records, the project gives the fraud class more importance during model training:

- Logistic Regression - `class_weight='balanced'`
- Random Forest - `class_weight='balanced'`
- XGBoost - `scale_pos_weight`

A stratified train-test split is also used so that the fraud ratio remains similar in both training and testing data.

## Models Compared

The following classification models were trained and compared:

- Logistic Regression
- Random Forest
- XGBoost

**XGBoost** was selected as the final model for fraud prediction.

## Dataset

The project uses a large financial transaction dataset with more than **6.3 million records**.

The dataset file is not included in this repository because of its large size.  
Use the dataset source referenced in the project notebook or assignment document.

## Repository Structure

```text
Bank-Fraud-Prediction/
│
├── Analysis.ipynb       # Complete data analysis and machine learning workflow
├── README.md            # Project documentation
├── requirements.txt     # Python dependencies (recommended)
└── .gitignore           # Files that should not be uploaded to GitHub (recommended)
```

## How to Run

1. Clone the repository.
2. Install the required Python libraries.
3. Download the dataset and place it in the expected location.
4. Open `Analysis.ipynb` in Jupyter Notebook or VS Code.
5. Run the notebook cells in order.

## Key Learning

This project demonstrates an end-to-end machine learning workflow including:

- Data cleaning
- Exploratory data analysis
- Feature engineering
- Handling class imbalance
- Training classification models
- Comparing multiple machine learning models
- Fraud prediction using XGBoost

## Final Outcome

The project builds a machine learning-based fraud detection system and selects **XGBoost** as the final model after comparing it with Logistic Regression and Random Forest.
