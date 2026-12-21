# Spec Delta

## Purpose

Provides pure-Python statistical computation functions that operate on CSV data without any GUI or external dependencies. This layer forms the Model of the MVVM application and exposes all statistical measures previously available in PyEst's main script.

## ADDED Requirements

### Requirement: Compute mean
The system SHALL return the arithmetic mean of a numeric column when given a CSV file containing at least two rows.

#### Scenario: Successful mean calculation
- **WHEN** user selects "Média" (Mean) from the Central Tendency menu and provides a valid CSV path
- **THEN** system reads the CSV, computes the mean of the selected variable, and displays it in the output area

### Requirement: Compute median
The system SHALL return the median value of a numeric column when given a CSV file containing an odd number of observations.

#### Scenario: Successful median calculation
- **WHEN** user selects "Mediana" (Median) and provides a valid CSV path
- **THEN** system reads the CSV, computes the median, and displays it in the output area

### Requirement: Compute mode
The system SHALL identify the most frequent value(s) in a numeric column when given a CSV file.

#### Scenario: Successful mode calculation
- **WHEN** user selects "Moda" (Mode) and provides a valid CSV path
- **THEN** system reads the CSV, determines the mode, and displays it in the output area

### Requirement: Compute variance
The system SHALL return the sample variance of a numeric column when given a CSV file.

#### Scenario: Successful variance calculation
- **WHEN** user selects "Variância" (Variance) and provides a valid CSV path
- **THEN** system reads the CSV, computes the variance, and displays it in the output area

### Requirement: Compute standard deviation
The system SHALL return the sample standard deviation of a numeric column when given a CSV file.

#### Scenario: Successful standard deviation calculation
- **WHEN** user selects "Desvio Padrão" (Standard Deviation) and provides a valid CSV path
- **THEN** system reads the CSV, computes the standard deviation, and displays it in the output area

### Requirement: Compute quantile
The system SHALL return the specified quantile (e.g., 25th, 50th, 75th) of a numeric column when given a CSV file.

#### Scenario: Successful quantile calculation
- **WHEN** user selects "Quantil" (Quantile) and specifies a percentile value
- **THEN** system reads the CSV, computes the requested quantile, and displays it in the output area

### Requirement: Perform linear regression
The system SHALL fit a simple linear regression model (y = f(x)) using ordinary least squares when given a CSV file with columns for x and y.

#### Scenario: Successful regression generation
- **WHEN** user selects "Regressão Linear" and provides a CSV file with x and y columns
- **THEN** system loads the data into a DataFrame, fits OLS model, and displays the model equation and coefficients in the output area
