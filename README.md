# Simplified README


# Customer Churn Prediction on AWS

Predicts which telecom customers will cancel their plan 
using Machine Learning on AWS.

---

## What This Project Does

- Predicts customer churn before it happens
- Provides real-time predictions via REST API
- Monitors the model automatically
- Sends email alerts when something goes wrong

---

## Dataset

- Telco Customer Churn (Kaggle)
- 7,043 customers
- 21 features
- 26.5% churn rate

---

## Tools Used

- AWS SageMaker
- AWS Lambda
- AWS API Gateway
- AWS S3
- AWS CloudWatch
- Python

---

## What We Built

### Step 1 - Data Preparation
- Uploaded raw data to S3
- Cleaned and processed the data
- Validated data quality using Great Expectations
- Stored features in SageMaker Feature Store

### Step 2 - Model Training
- Trained 3 models and compared them
- XGBoost won with 85% AUC score
- Registered model in SageMaker Model Registry
- Checked for bias using SageMaker Clarify

### Step 3 - Deployment
- Deployed model as live API endpoint
- Added auto-scaling (1 to 3 servers)
- Built REST API using Lambda + API Gateway
- Created simple web interface for testing

### Step 4 - Monitoring
- CloudWatch Dashboard showing live stats
- Email alerts via SNS when errors happen

---

## Model Results

| Model | AUC Score | Accuracy |
|-------|-----------|----------|
| XGBoost | 0.852 | 80.1% |
| Random Forest | 0.840 | 79.6% |
| Logistic Regression | 0.823 | 78.3% |

Winner: XGBoost 

---

## How to Use the API

Send a POST request to:

https://3twh0h7n1g.execute-api.us-east-1.amazonaws.com/prod/predict


You get back:
json
{
  "prediction": 0.78,
  "will_churn": true,
  "confidence": "High"
}




## How to Run


1. Run 01_eda_preprocessing.ipynb
2. Run 02_processing_job.ipynb
3. Run 03_feature_store.ipynb
4. Run 04_train_deploy.ipynb
5. Open churn_api_test.html in browser




 ##Project Structure


├── notebooks/
│   ├── 01_eda_preprocessing.ipynb
│   ├── 02_processing_job.ipynb
│   ├── 03_feature_store.ipynb
│   └── 04_train_deploy.ipynb
├── code/
│   ├── inference.py
│   └── requirements.txt
├── lambda_function.py
├── churn_api_test.html
└── README.md
```

---

## Cost

- Lambda: Free (1M requests/month free)
- API Gateway: Free (1M calls/month free)
- SageMaker: Delete endpoint when done!


# Stop charges!
predictor.delete_endpoint()
```
````

