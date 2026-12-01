# PYTHON, DATA SCIENCE AND MACHINE LEARNING
## Consolidated Training Summary

---

## 1. Introduction

The training provided practical exposure to Python programming, data analysis, data visualization, Natural Language Processing (NLP), computer vision and machine learning. It focused on developing the technical knowledge required to process datasets, identify meaningful patterns, develop predictive models and apply computational techniques to real-world problems.

The learning process covered fundamental programming concepts, Python libraries, data preprocessing techniques, machine learning algorithms, model evaluation methods and practical applications.

---

## 2. Python Programming Fundamentals

Python is a high-level, interpreted, general-purpose programming language widely used in software development, automation, data science and artificial intelligence. Its simple syntax and extensive library support make it suitable for both beginners and advanced applications.

### 2.1 Core Concepts

- **Variables:** Used to store and manage data values.
- **Data Types:** Define the type of information stored, such as integers, floating-point numbers, strings and Boolean values.
- **Operators:** Perform arithmetic, comparison, logical and assignment operations.
- **Conditional Statements:** Control program execution using `if`, `elif` and `else`.
- **Loops:** Repeat instructions using `for` and `while` loops.
- **Functions:** Reusable blocks of code designed to perform specific tasks.
- **Recursion:** A programming technique in which a function calls itself to solve smaller instances of a problem.
- **Variable Scope:** Determines where variables can be accessed, including local and global scope.

### 2.2 Function Arguments

Python supports different types of function arguments:

| Type | Description |
|---|---|
| Positional Arguments | Values are assigned according to parameter position. |
| Keyword Arguments | Values are passed using parameter names. |
| Default Arguments | Parameters have predefined values. |
| `*args` | Accepts a variable number of positional arguments. |
| `**kwargs` | Accepts a variable number of keyword arguments. |

### 2.3 Python Data Structures

Python provides built-in data structures for organizing and managing information.

| Data Structure | Description | Characteristics |
|---|---|---|
| List | Ordered collection of elements | Mutable; allows duplicates |
| Tuple | Ordered collection of elements | Immutable; allows duplicates |
| Dictionary | Stores key-value pairs | Mutable; keys are unique |
| Set | Stores unique elements | Mutable; does not preserve a guaranteed order |

These structures are useful for data storage, retrieval, manipulation and problem-solving.

---

## 3. Numerical Computing with NumPy

NumPy (Numerical Python) is a fundamental library for numerical computing. It provides efficient multidimensional arrays and mathematical operations.

### 3.1 NumPy Arrays

A NumPy array is a collection of elements of the same data type arranged in one or more dimensions.

- **One-dimensional arrays:** Represent a sequence of values.
- **Two-dimensional arrays:** Represent tabular data with rows and columns.
- **Multidimensional arrays:** Represent data across multiple dimensions.

### 3.2 Important Array Properties

| Property | Purpose |
|---|---|
| `ndim` | Returns the number of dimensions. |
| `shape` | Returns the dimensions of an array. |
| `size` | Returns the total number of elements. |
| `dtype` | Identifies the data type of elements. |

### 3.3 Array Operations

NumPy supports:

- Array creation and initialization.
- Indexing and slicing.
- Reshaping and flattening.
- Joining and splitting arrays.
- Element-wise mathematical operations.
- Statistical calculations.
- Random number generation.
- Broadcasting between compatible arrays.

### 3.4 Applications

NumPy is widely used in scientific computing, numerical analysis, statistical calculations, data processing and machine learning.

---

## 4. Data Manipulation and Analysis with Pandas

Pandas is a Python library used for data manipulation, cleaning and analysis. It provides convenient structures for working with structured datasets.

### 4.1 Main Data Structures

- **Series:** A one-dimensional labeled data structure.
- **DataFrame:** A two-dimensional structure containing rows and columns.

### 4.2 Data Inspection

Important Pandas operations include:

| Function / Attribute | Purpose |
|---|---|
| `read_csv()` | Reads CSV files. |
| `head()` | Displays the first rows. |
| `tail()` | Displays the last rows. |
| `info()` | Provides information about columns and data types. |
| `describe()` | Generates descriptive statistics. |
| `shape` | Returns the number of rows and columns. |
| `isnull()` | Identifies missing values. |
| `dropna()` | Removes missing values. |
| `fillna()` | Replaces missing values. |
| `groupby()` | Groups data for aggregation. |

### 4.3 Data Manipulation

Pandas supports:

- Selecting and filtering rows and columns.
- Updating and deleting values.
- Sorting and grouping records.
- Handling missing and duplicate values.
- Merging and concatenating datasets.
- Converting data types.
- Performing statistical operations.

### 4.4 Importance

Pandas simplifies the process of converting raw datasets into structured and meaningful information, making it an essential tool for exploratory data analysis and machine learning.

---

## 5. Data Visualization with Matplotlib

Matplotlib is a Python library used to represent data graphically. It helps identify trends, distributions, comparisons and relationships within datasets.

### 5.1 Common Visualization Techniques

| Visualization | Purpose |
|---|---|
| Line Plot | Displays trends and changes over time. |
| Bar Chart | Compares values across categories. |
| Histogram | Represents the frequency distribution of numerical data. |
| Scatter Plot | Displays relationships between two numerical variables. |
| Pie Chart | Represents proportions of a whole. |
| Box Plot | Shows data distribution, spread and potential outliers. |

### 5.2 Visualization Components

- Title and axis labels.
- Legends and grid lines.
- Figure size and layout.
- Colors and markers.
- Axis limits and scales.

### 5.3 Applications

Data visualization is useful for exploratory analysis, identifying unusual observations, communicating findings and supporting data-driven decisions.

---

## 6. Data Preprocessing and Exploratory Data Analysis

### 6.1 Data Preprocessing

Data preprocessing involves preparing raw data for analysis and machine learning. It improves data quality and ensures that the dataset is suitable for model development.

Major preprocessing activities include:

- Handling missing values.
- Removing duplicate records.
- Correcting inconsistent data.
- Converting data types.
- Detecting and investigating outliers.
- Selecting relevant features.
- Encoding categorical variables.
- Scaling numerical features.

### 6.2 Feature Scaling

Feature scaling transforms numerical variables to comparable ranges.

**Normalization:** Scales values to a specified range, commonly between 0 and 1.

**Standardization:** Transforms data using its mean and standard deviation.

\[
z = \frac{x-\mu}{\sigma}
\]

Where \(x\) is the original value, \(\mu\) is the mean and \(\sigma\) is the standard deviation.

### 6.3 Exploratory Data Analysis (EDA)

EDA is the process of examining a dataset to understand its structure, characteristics and relationships before applying machine learning algorithms.

It involves:

- Understanding dataset dimensions and data types.
- Calculating descriptive statistics.
- Examining distributions.
- Identifying missing values and duplicates.
- Studying correlations between variables.
- Detecting potential outliers.
- Identifying patterns and trends.

### 6.4 Statistical Measures

| Measure | Description |
|---|---|
| Mean | Average of the observations. |
| Median | Middle value of an ordered dataset. |
| Mode | Most frequently occurring value. |
| Variance | Measures the dispersion of observations. |
| Standard Deviation | Measures spread around the mean. |
| Range | Difference between maximum and minimum values. |
| Correlation | Measures the strength and direction of a relationship. |

### 6.5 Interquartile Range (IQR)

The Interquartile Range is used to measure the spread of the middle 50% of observations and identify potential outliers.

\[
IQR = Q3-Q1
\]

Lower Bound:

\[
Q1-1.5(IQR)
\]

Upper Bound:

\[
Q3+1.5(IQR)
\]

Observations outside these boundaries are considered potential outliers and should be investigated.

---

## 7. Introduction to Machine Learning

Machine Learning is a branch of Artificial Intelligence that enables computer systems to learn patterns from data and make predictions or decisions without being explicitly programmed for every task.

### 7.1 Types of Machine Learning

**1. Supervised Learning**

Uses labeled datasets containing input features and known output values.

It includes:
- Regression
- Classification

**2. Unsupervised Learning**

Uses unlabeled data to discover hidden patterns, relationships and groups.

It includes:
- Clustering
- Dimensionality reduction

**3. Reinforcement Learning**

An agent learns by interacting with an environment and receiving rewards or penalties based on its actions.

### 7.2 Machine Learning Workflow

1. Problem identification.
2. Data collection.
3. Data exploration.
4. Data preprocessing.
5. Feature selection and engineering.
6. Training and testing data division.
7. Algorithm selection.
8. Model training.
9. Model evaluation.
10. Model improvement and deployment.

---

## 8. Regression Algorithms

Regression is a supervised machine learning technique used to predict continuous numerical values based on relationships between input variables and a target variable.

### 8.1 Linear Regression

Linear Regression is a supervised learning algorithm that models the relationship between independent variables and a dependent variable using a linear equation.

For simple linear regression:

\[
y = mx+c
\]

Where:

- \(y\) = Predicted output.
- \(x\) = Independent variable.
- \(m\) = Slope of the line.
- \(c\) = Intercept.

The algorithm determines the best-fitting line by minimizing the difference between actual and predicted values, commonly using the least squares method.

**Objective:** To identify a linear relationship between variables and predict continuous outcomes.

**Applications:**

- House price estimation.
- Sales forecasting.
- Demand prediction.
- Trend analysis.

### 8.2 Polynomial Regression

Polynomial Regression is an extension of Linear Regression that models nonlinear relationships by incorporating higher-degree terms of the independent variable.

General equation:

\[
y=b_0+b_1x+b_2x^2+\cdots+b_nx^n
\]

Where:

- \(b_0\) = Intercept.
- \(b_1,b_2,\ldots,b_n\) = Model coefficients.
- \(x\) = Independent variable.
- \(n\) = Polynomial degree.

It is useful when the relationship between input and output variables cannot be adequately represented by a straight line.

**Characteristics:**

- Models curved relationships.
- Uses polynomial features.
- Can capture more complex patterns.
- Higher polynomial degrees may increase the risk of overfitting.

**Applications:**

- Growth trend modelling.
- Price estimation.
- Scientific data analysis.
- Nonlinear trend prediction.

### 8.3 Ridge Regression

Ridge Regression is a regularized form of Linear Regression that introduces an L2 penalty to the loss function.

It reduces the magnitude of model coefficients to control overfitting and improve model stability, particularly when features are highly correlated.

### 8.4 Lasso Regression

Lasso Regression uses L1 regularization to penalize large coefficients.

It can reduce certain coefficients to zero, making it useful for feature selection and reducing model complexity.

### 8.5 Comparison of Regression Techniques

| Algorithm | Main Purpose | Key Characteristic |
|---|---|---|
| Linear Regression | Predicts continuous values | Fits a straight-line relationship |
| Polynomial Regression | Models nonlinear relationships | Uses higher-degree polynomial features |
| Ridge Regression | Controls overfitting | Applies L2 regularization |
| Lasso Regression | Controls complexity and selects features | Applies L1 regularization |

---

## 9. Classification Algorithms

Classification is a supervised learning technique used to predict discrete categories or class labels.

### 9.1 Logistic Regression

Logistic Regression is a classification algorithm that estimates the probability of an observation belonging to a particular class.

It uses the sigmoid function:

\[
\sigma(z)=\frac{1}{1+e^{-z}}
\]

The output lies between 0 and 1 and can be used to assign class labels based on a decision threshold.

**Applications:**

- Customer churn prediction.
- Spam detection.
- Medical diagnosis.
- Fraud detection.

### 9.2 Decision Trees

A Decision Tree is a supervised learning algorithm that makes predictions through a sequence of decision rules.

Its main components include:

- **Root Node:** Starting point of the decision process.
- **Decision Nodes:** Represent conditions or tests.
- **Branches:** Represent possible outcomes.
- **Leaf Nodes:** Represent final predictions.

Decision Trees support both classification and regression tasks.

### 9.3 Random Forest

Random Forest is an ensemble machine learning algorithm that combines multiple Decision Trees to improve prediction performance and reduce the limitations of an individual tree.

It can be used for both classification and regression.

**Working Principle:**

1. Multiple random samples are selected from the training dataset using bootstrap sampling.
2. A separate Decision Tree is trained on each sample.
3. Each tree makes an independent prediction.
4. The predictions are combined to produce the final result.

For classification, the final prediction is generally determined through majority voting.

For regression, the final prediction is generally calculated by averaging the predictions of individual trees.

**Important Characteristics:**

- Uses multiple Decision Trees.
- Introduces randomness during training.
- Reduces the variance associated with individual trees.
- Can model complex relationships.
- Supports feature importance analysis.
- Usually provides better generalization than a single unconstrained Decision Tree.

**Advantages:**

- Handles complex datasets.
- Can reduce overfitting compared with an individual Decision Tree.
- Works for classification and regression.
- Is relatively robust to variations in training data.

**Limitations:**

- Requires more computational resources than a single tree.
- Can be slower to train and predict.
- The combined model is less interpretable than an individual Decision Tree.

**Applications:**

- Customer churn prediction.
- Medical diagnosis support.
- Fraud detection.
- Credit risk assessment.
- Predictive analytics.

### 9.4 Comparison of Classification Algorithms

| Algorithm | Working Principle | Common Applications |
|---|---|---|
| Logistic Regression | Estimates class probabilities | Binary classification |
| Decision Tree | Uses rule-based decisions | Classification and regression |
| Random Forest | Combines multiple Decision Trees | Classification and regression |

---

## 10. Clustering and Unsupervised Learning

Clustering is an unsupervised learning technique that groups similar data points based on their characteristics without requiring predefined class labels.

The objective is to identify natural groupings and hidden patterns within a dataset.

### 10.1 K-Means Clustering

K-Means is a popular clustering algorithm that divides a dataset into a predefined number of clusters, represented by K.

**Working Principle:**

1. Select the number of clusters.
2. Initialize cluster centroids.
3. Assign each data point to its nearest centroid.
4. Calculate new centroids based on assigned data points.
5. Repeat the assignment and centroid-update steps until the clusters stabilize.

The algorithm attempts to minimize the within-cluster sum of squared distances.

\[
WCSS=\sum_{j=1}^{K}\sum_{x_i\in C_j}
\|x_i-\mu_j\|^2
\]

Where:

- \(K\) = Number of clusters.
- \(C_j\) = Set of observations in cluster \(j\).
- \(x_i\) = Data point.
- \(\mu_j\) = Centroid of cluster \(j\).

### 10.2 Elbow Method

The Elbow Method helps determine an appropriate number of clusters.

It involves calculating WCSS for different values of K and plotting the results. The point where the decrease in WCSS begins to slow considerably is considered a possible choice for K.

### 10.3 Advantages and Limitations

**Advantages:**

- Simple and computationally efficient.
- Suitable for grouping numerical data.
- Useful for discovering patterns.
- Easy to interpret for well-separated clusters.

**Limitations:**

- Requires the number of clusters in advance.
- Sensitive to initial centroid selection.
- Can be affected by outliers.
- Works best when clusters are reasonably compact and separated.

### 10.4 Applications

- Customer segmentation.
- Market research.
- Grouping similar products.
- Pattern recognition.
- Data exploration.

---

## 11. Natural Language Processing (NLP)

Natural Language Processing is a branch of Artificial Intelligence that enables computers to process, understand and analyze human language.

It is used in applications involving text and speech, such as chatbots, spam detection, sentiment analysis and document classification.

### 11.1 Text Preprocessing

Text preprocessing prepares unstructured text for further analysis.

Important techniques include:

- **Tokenization:** Dividing text into smaller units called tokens.
- **Lowercasing:** Converting text into lowercase.
- **Stop Word Removal:** Removing frequently occurring words that contribute limited information to a particular task.
- **Stemming:** Reducing words to a root-like form.
- **Lemmatization:** Converting words into their meaningful dictionary base forms.
- **Punctuation Removal:** Removing unnecessary punctuation.
- **Text Cleaning:** Removing unwanted characters and noise.

### 11.2 TF-IDF

TF-IDF stands for Term Frequency-Inverse Document Frequency. It is a numerical representation technique that measures the importance of a word in a document relative to a collection of documents.

\[
TF\text{-}IDF = TF \times IDF
\]

- **Term Frequency (TF):** Measures how frequently a term occurs in a document.
- **Inverse Document Frequency (IDF):** Reduces the importance of terms that appear frequently across many documents.

TF-IDF is commonly used in text classification and information retrieval.

### 11.3 Applications of NLP

- Spam email detection.
- Sentiment analysis.
- Text classification.
- Chatbots.
- Language translation.
- Document analysis.

---

## 12. Computer Vision and OpenCV Basics

Computer Vision is a field of Artificial Intelligence that enables computers to interpret and analyze visual information such as images and videos.

OpenCV (Open Source Computer Vision Library) is a widely used library for image processing and computer vision applications.

### 12.1 Digital Image Fundamentals

A digital image consists of pixels arranged in rows and columns. Each pixel contains information representing the visual content at a particular location.

Common image representations include:

- **Grayscale Image:** Uses one channel to represent intensity.
- **Color Image:** Commonly uses three channels to represent color.
- **Image Dimensions:** Represent height, width and, where applicable, the number of channels.

OpenCV commonly uses the BGR channel ordering for color images.

### 12.2 Basic OpenCV Operations

| Operation | Purpose |
|---|---|
| Image Reading | Loads an image into memory. |
| Image Display | Displays the loaded image. |
| Image Resizing | Changes image dimensions. |
| Cropping | Extracts a selected image region. |
| Color Conversion | Converts between color representations. |
| Image Rotation | Rotates an image by a specified angle. |
| Image Flipping | Reverses an image horizontally or vertically. |
| Image Filtering | Applies operations to reduce noise or modify image appearance. |

### 12.3 Image Processing Concepts

**Pixel:** The smallest individual unit of a digital image.

**Resolution:** The number of pixels in an image, commonly expressed as width × height.

**Image Channels:** Separate components representing image information, such as the color channels of an RGB or BGR image.

**Thresholding:** A technique that converts image intensity values into different regions based on a threshold.

**Blurring:** Reduces image details and noise through filtering.

### 12.4 Applications of OpenCV

- Image processing.
- Face detection.
- Object recognition.
- Medical image analysis.
- Image classification.
- Video analysis.
- Automated inspection.

---

## 13. Model Evaluation and Performance Metrics

Model evaluation determines how effectively a machine learning model performs on unseen data.

The selection of evaluation metrics depends on the type of problem and the consequences of incorrect predictions.

### 13.1 Confusion Matrix

A confusion matrix compares actual class labels with predicted class labels.

| Term | Meaning |
|---|---|
| True Positive (TP) | Positive cases correctly predicted as positive. |
| True Negative (TN) | Negative cases correctly predicted as negative. |
| False Positive (FP) | Negative cases incorrectly predicted as positive. |
| False Negative (FN) | Positive cases incorrectly predicted as negative. |

### 13.2 Classification Metrics

**Accuracy:** Measures the proportion of correct predictions.

\[
Accuracy=\frac{TP+TN}{TP+TN+FP+FN}
\]

**Precision:** Measures the proportion of predicted positive cases that are actually positive.

\[
Precision=\frac{TP}{TP+FP}
\]

**Recall:** Measures the proportion of actual positive cases correctly identified.

\[
Recall=\frac{TP}{TP+FN}
\]

**F1-Score:** Represents the harmonic mean of precision and recall.

\[
F1=2\times\frac{Precision\times Recall}{Precision+Recall}
\]

### 13.3 Regression Metrics

| Metric | Description |
|---|---|
| MAE | Average absolute difference between actual and predicted values. |
| MSE | Average squared difference between actual and predicted values. |
| RMSE | Square root of MSE, expressed in the target variable's units. |
| R² Score | Measures the proportion of target variance explained by the model. |

### 13.4 Jaccard Similarity

Jaccard Similarity measures the similarity between two sets by comparing their intersection with their union.

\[
J(A,B)=\frac{|A\cap B|}{|A\cup B|}
\]

Its value ranges from 0 to 1. A higher value indicates greater similarity.

### 13.5 Importance of Model Evaluation

Evaluation helps identify model limitations, compare algorithms, detect overfitting and determine whether a model is suitable for its intended application.

For example, recall can be especially important in medical diagnosis because false negatives may result in missed disease cases.

---

## 14. Practical Projects and Applications

The training concepts were applied to practical problems involving predictive analytics, customer behaviour, healthcare data and text processing.

### 14.1 Customer Churn Prediction

Customer churn prediction involves identifying customers who are likely to discontinue a company's products or services.

**Key Concepts:**

- Dataset exploration and preprocessing.
- Feature selection.
- Classification algorithms.
- Model training and testing.
- Model evaluation.
- Prediction of customer churn.

**Application:** Helps organizations identify customers at risk of leaving and develop customer retention strategies.

### 14.2 Customer Churn Prediction Using NLP

This application involves using textual customer information to identify patterns related to customer dissatisfaction and potential churn.

**Key Concepts:**

- Text preprocessing.
- TF-IDF vectorization.
- Text feature extraction.
- Classification.
- Model persistence.

**Application:** Helps businesses analyze customer feedback and textual information to support customer retention decisions.

### 14.3 Medical Diagnosis

Machine learning can analyze patient-related data to identify patterns associated with possible medical conditions.

**Key Concepts:**

- Medical dataset analysis.
- Data preprocessing.
- Feature selection.
- Classification.
- Model evaluation.

**Application:** Supports healthcare professionals by providing data-driven predictions. Such systems are intended to assist clinical decision-making rather than replace medical professionals.

### 14.4 House Price Prediction

House price prediction is a regression problem that estimates property prices based on relevant characteristics.

**Key Concepts:**

- Housing dataset analysis.
- Data cleaning and preprocessing.
- Feature selection.
- Linear Regression.
- Polynomial Regression.
- Ridge and Lasso Regression.
- Regression evaluation metrics.

**Application:** Supports property valuation and real estate analysis.

### 14.5 Customer Segmentation

Customer segmentation divides customers into groups based on shared characteristics and behaviour.

**Key Concepts:**

- Customer data analysis.
- Feature preparation.
- Clustering.
- K-Means algorithm.
- Cluster interpretation.

**Application:** Helps businesses develop targeted marketing strategies and personalized services.

### 14.6 Spam Detection

Spam detection classifies messages or emails as spam or non-spam using text analysis and machine learning.

**Key Concepts:**

- Text cleaning.
- Tokenization.
- TF-IDF.
- Classification.
- Model evaluation.

**Application:** Helps email systems identify and filter unwanted messages.

---

## 15. Tools, Libraries and Development Environment

The training involved working with Python libraries, interactive development environments and project-related tools.

| Tool / Library | Application |
|---|---|
| Python | Programming and application development |
| NumPy | Numerical computing |
| Pandas | Data manipulation and analysis |
| Matplotlib | Data visualization |
| Scikit-learn | Machine learning and model evaluation |
| OpenCV | Image processing and computer vision |
| Jupyter Notebook | Interactive coding and experimentation |
| TF-IDF Vectorizer | Text feature extraction |
| Virtual Environment (`venv`) | Isolated dependency management |
| Pickle / Joblib | Saving and loading trained model objects |

### 15.1 Jupyter Notebook

Jupyter Notebook provides an interactive environment for writing, executing and documenting Python code. It is useful for experimentation, data analysis and machine learning development.

### 15.2 Virtual Environment

A virtual environment provides an isolated Python environment for a project. It helps manage dependencies and prevents package conflicts between different projects.

### 15.3 Model Persistence

Model persistence involves saving trained machine learning models and loading them later for prediction.

Supporting objects such as feature names and TF-IDF vectorizers may also need to be saved to ensure that new input data is processed consistently with the training data.

### 15.4 Application Integration

A trained model can be integrated into an application to accept user input, perform necessary preprocessing and generate predictions. This connects machine learning development with practical software applications.

---

## 16. Overall Training Summary

The training provided a comprehensive introduction to Python programming, data science and machine learning through theoretical concepts and practical applications.

It began with Python fundamentals, including variables, data types, operators, conditional statements, loops, functions, recursion and data structures. Numerical computing and data manipulation were then explored using NumPy and Pandas, while Matplotlib provided the foundation for data visualization.

The training introduced data preprocessing and exploratory data analysis, emphasizing the importance of understanding, cleaning and preparing datasets before developing predictive models.

Different machine learning techniques were studied, including Linear Regression, Polynomial Regression, Ridge Regression, Lasso Regression, Logistic Regression, Decision Trees, Random Forest and K-Means Clustering. These algorithms provided an understanding of regression, classification, ensemble learning and unsupervised learning.

Additional exposure to Natural Language Processing introduced text preprocessing and TF-IDF, while OpenCV provided an introduction to image processing and computer vision. Model evaluation techniques such as accuracy, precision, recall, F1-score, regression metrics and Jaccard similarity helped establish the importance of measuring model performance.

Practical applications involving customer churn prediction, medical diagnosis, house price prediction, customer segmentation and spam detection demonstrated how these concepts can address real-world problems.

Overall, the training strengthened programming, analytical and problem-solving skills while providing practical understanding of the machine learning development process, from data preparation and feature extraction to model training, evaluation and application. It also established a foundation for further learning and development in Artificial Intelligence, Data Science and Machine Learning.
