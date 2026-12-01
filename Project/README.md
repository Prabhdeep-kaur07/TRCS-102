# Airbnb Price Prediction

## Project Overview

Airbnb Price Prediction is a Machine Learning project developed to estimate the rental prices of Airbnb listings based on various property-related features.

The project uses historical Airbnb listing data to understand the factors influencing rental prices and build a predictive model. It applies data preprocessing, exploratory data analysis, feature engineering, and Random Forest Regression to predict listing prices.

The project also includes a Streamlit-based web application to provide an interactive interface for making price predictions.

## Objectives

- Understand and analyze Airbnb listing data.
- Perform data cleaning and preprocessing.
- Explore the relationship between listing features and rental prices.
- Apply Machine Learning techniques for price prediction.
- Develop a predictive model using Random Forest Regression.
- Deploy the model through a Streamlit application.

## Dataset

The project uses the **New York City Airbnb Open Data (2019)** dataset.

The dataset contains information about Airbnb listings, including:

- Listing name
- Host information
- Neighbourhood and location
- Room type
- Price
- Minimum nights
- Number of reviews
- Availability

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Scikit-learn | Machine Learning |
| Random Forest Regressor | Price prediction |
| Streamlit | Web application development |
| Jupyter Notebook | Model development and experimentation |

## Project Workflow

### 1. Data Collection
Obtaining the Airbnb 2019 dataset for analysis and model development.

### 2. Data Preprocessing
- Handling missing values.
- Removing irrelevant information.
- Preparing features for model training.
- Converting categorical data into numerical representations where required.

### 3. Exploratory Data Analysis
- Understanding dataset characteristics.
- Analyzing price distributions.
- Exploring location-based price variations.
- Studying the relationship between listing features and prices.

### 4. Model Development
A Random Forest Regression model is used to learn patterns from the dataset and estimate Airbnb listing prices.

### 5. Model Evaluation
The trained model is evaluated using appropriate regression evaluation metrics to understand its prediction performance.

### 6. Deployment
A Streamlit application provides an interface through which users can enter listing details and obtain predicted prices.

## Machine Learning Algorithm

### Random Forest Regression

Random Forest Regression is an ensemble learning algorithm that combines multiple Decision Trees to generate predictions.

Each tree produces an individual prediction, and the final regression output is calculated by averaging the predictions of the trees.

**Advantages:**
- Captures nonlinear relationships.
- Handles complex datasets.
- Reduces overfitting compared with a single Decision Tree in many cases.
- Can model interactions between different features.

## Key Learning Outcomes

- Understanding the Machine Learning workflow.
- Working with real-world datasets.
- Performing data cleaning and exploratory analysis.
- Understanding regression algorithms.
- Implementing Random Forest Regression.
- Evaluating Machine Learning models.
- Integrating a trained model with a Streamlit application.

## Conclusion

The Airbnb Price Prediction project demonstrates the application of Machine Learning to a real-world price estimation problem.

Through data preprocessing, exploratory analysis, model development, and deployment, the project provides practical experience in building a complete Machine Learning application.

---

**Project Title:** Airbnb Price Prediction  
**Domain:** Artificial Intelligence and Machine Learning  
**Algorithm:** Random Forest Regression  
**Application:** Streamlit
