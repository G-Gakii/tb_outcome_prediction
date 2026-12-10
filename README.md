# TB Treatment Failure Prediction

## 1. Project Overview

This project investigates factors associated with tuberculosis (TB) treatment outcomes and develops machine learning classification models to predict treatment failure. The analysis explores patient characteristics, clinical factors, and treatment-related variables to identify patterns associated with unsuccessful treatment outcomes.

The ultimate goal is to evaluate how machine learning can support the early identification of patients who may be at risk of treatment failure.

## 2. Problem Statement

TB treatment failure remains an important public health concern. Identifying patient characteristics and clinical factors associated with unsuccessful treatment outcomes could help healthcare providers recognize patients who may require closer monitoring and additional support.

This project addresses the problem by analyzing patient-level TB data and developing classification models to predict treatment failure.

## 3. Objectives

1. Identify patient and clinical factors associated with TB treatment outcomes.
2. Perform data cleaning and exploratory data analysis to understand the dataset.
3. Investigate relationships between patient characteristics and treatment outcomes.
4. Develop machine learning classification models to predict treatment failure.
5. Evaluate and compare model performance using appropriate classification metrics.
6. Identify the most influential features contributing to model predictions.

## 4. Dataset Description

The dataset contains information on 3,000 tuberculosis (TB) patients, with 15 columns covering demographic characteristics, clinical information, treatment details, and treatment outcomes.

Each row represents an individual patient, while each column represents a patient characteristic or treatment-related variable.

### Dataset Features

| Feature             | Description                                                                                             | Data Type       |
| ------------------- | ------------------------------------------------------------------------------------------------------- | --------------- |
| `patient_id`        | Unique identifier assigned to each patient.                                                             | Categorical     |
| `age`               | Age of the patient in years.                                                                            | Numerical       |
| `sex`               | Patient's sex.                                                                                          | Categorical     |
| `region`            | Geographical region where the patient is located.                                                       | Categorical     |
| `diagnosis_date`    | Date when the patient was diagnosed with TB.                                                            | Date            |
| `hiv_status`        | HIV status of the patient.                                                                              | Categorical     |
| `diabetes`          | Indicates whether the patient has diabetes.                                                             | Boolean         |
| `smear_result`      | Result of the patient's sputum smear test.                                                              | Categorical     |
| `drug_resistance`   | Indicates whether the TB strain is drug-resistant or drug-sensitive.                                    | Categorical     |
| `planned_months`    | Planned duration of TB treatment in months.                                                             | Numerical       |
| `weight_start_kg`   | Patient's weight at the beginning of treatment, measured in kilograms.                                  | Numerical       |
| `weight_end_kg`     | Patient's weight at the end of treatment, measured in kilograms.                                        | Numerical       |
| `adherence_pct`     | Percentage of prescribed TB medication doses taken by the patient.                                      | Numerical       |
| `outcome`           | Recorded treatment outcome.                                                                             | Categorical     |
| `treatment_success` | Binary representation of the treatment outcome: 1 for successful treatment and 0 for treatment failure. | Binary (Target) |

### Target Variable

The target variable for this classification problem is `treatment_success`.

It represents whether a patient successfully completed TB treatment or experienced treatment failure.

- **1:** Successful treatment.
- **0:** Treatment failure.

The project focuses on predicting treatment failure (class 0), making this a binary classification problem.

## 5. Tools and Technologies

The following tools and libraries were used throughout the project:

| Tool / Technology    | Purpose                                                                                               |
| -------------------- | ----------------------------------------------------------------------------------------------------- |
| **Python**           | Main programming language used for data analysis and model development.                               |
| **DuckDB**           | Initial data exploration, querying, and identification of data quality issues using SQL.              |
| **Pandas**           | Data cleaning, preprocessing, manipulation, and analysis.                                             |
| **Scikit-learn**     | Data preprocessing, feature engineering, model training, hyperparameter tuning, and model evaluation. |
| **Matplotlib**       | Creating visualizations to explore data distributions and model performance.                          |
| **Seaborn**          | Creating statistical visualizations to identify patterns and relationships in the data.               |
| **Jupyter Notebook** | Interactive environment for conducting analysis, developing models, and documenting findings.         |

## 6. Data Cleaning and Preprocessing

### 6.1 Initial Data Exploration

Initial data exploration was performed using DuckDB to examine the dataset structure, column data types, distinct values, missing values, and potential data quality issues.

The exploration identified several inconsistencies and invalid values that required cleaning before further analysis.

### 6.2 Data Quality Issues Identified

The following data quality issues were identified during initial exploration:

1. **Inconsistent HIV Status Values:** The `hiv_status` column contained different representations of the same categories, including `neg`, `Negative`, `HIV-`, `pos`, `Positive`, `HIV+`, `Not tested`, `Unknown`, and `?`.

2. **Inconsistent Date Formats:** The `diagnosis_date` column was stored as VARCHAR and contained dates in different formats, making it necessary to standardize the dates and convert the column into a proper date data type.

3. **Invalid Values:**
   - `adherence_pct` contained values greater than 100%, which are outside the valid percentage range.
   - `weight_start_kg` contained zero values, which were considered invalid patient weight measurements.

4. **Inconsistent Drug Resistance Categories:** The `drug_resistance` column contained categorical values (`MDR` and `Drug Sensitive`) that required standardization.

### 6.3 Data Cleaning

The following cleaning operations were performed:

- Standardized HIV status categories while preserving unknown and untested statuses.
- Standardized date formats and converted `diagnosis_date` into a DATE data type.
- Replaced invalid adherence percentages (greater than 100) with NULL.
- Replaced zero values in `weight_start_kg` with NULL.
- Converted drug resistance categories into Boolean values, with `MDR` represented as TRUE and `Drug Sensitive` as FALSE. Unknown values were preserved as NULL.

### 6.4 Data Preprocessing

Additional preprocessing steps were performed to prepare the dataset for machine learning:

- Encoding categorical variables.
- Scaling numerical features.
- Separating features and target variable.
- Splitting data into training and testing sets.
- Addressing class imbalance.

## 7. Exploratory Data Analysis (EDA)

## 8. Feature Engineering and Selection

## 9. Model Development

## 10. Model Evaluation

## 11. Results and Interpretation

## 12. Conclusion

## 13. Limitations

## 14. Future Improvements

## 15. Installation and Usage

## 16. Project Structure

## 17. Author
