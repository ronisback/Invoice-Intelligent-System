# InvoiceIQ 🚀
**Intelligent Machine Learning System for Freight Cost Prediction and Invoice Risk Detection**

[![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.25-orange?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

---

## Table of Contents
- [Overview](#overview)
- [Problem Statement](#problem-statement)
- [Key Features](#key-features)
- [Machine Learning Approach](#machine-learning-approach)
- [Tech Stack](#tech-stack)
- [Project Workflow](#project-workflow)
- [Screenshots](#screenshots)

---

## Overview
**InvoiceIQ** is an end-to-end machine learning system designed to assist finance teams in analyzing vendor invoices.  
It predicts expected freight costs and identifies potentially high-risk invoices that may require manual review.  

This project combines regression and classification models with an interactive **Streamlit dashboard** to simplify financial auditing processes.

---

## Problem Statement
Manual invoice verification is **time-consuming** and prone to **human error**.  
Finance teams often struggle to identify abnormal costs or suspicious invoices quickly.

InvoiceIQ automates this process by:
- Predicting expected freight costs  
- Detecting high-risk invoices automatically  

---

## Key Features
- Predicts **freight costs** for vendor invoices  
- Flags **high-risk invoices** for manual review  
- Model comparison and selection for optimal accuracy  
- Hyperparameter tuning using **GridSearchCV**  
- Interactive **Streamlit dashboard** for user-friendly visualization  

---

## Machine Learning Approach

### 1️⃣ Freight Cost Prediction
Regression models tested:
- Linear Regression ✅ (selected)  
- Decision Tree Regressor  
- Random Forest Regressor  

**Outcome:** Linear Regression gave the best accuracy.

### 2️⃣ Invoice Risk Detection
Classification models tested:
- Logistic Regression  
- Decision Tree Classifier  
- Random Forest Classifier ✅  

**Outcome:** Random Forest Classifier performed best after hyperparameter tuning with **GridSearchCV**.

---

## Tech Stack
- **Programming Language:** Python  
- **Database:** SQLite  
- **Libraries:** Pandas, NumPy, Scikit-Learn, Matplotlib, Seaborn, Plotly 
- **Deployment:** Streamlit  

---

## Project Workflow
1. Data extraction from **SQLite**  
2. Data preprocessing & feature engineering  
3. Model training & evaluation  
4. Model comparison  
5. Hyperparameter tuning with **GridSearchCV**  
6. Deployment using **Streamlit**  

---

## Screenshot
