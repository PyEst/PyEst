# Spec Delta

## Purpose

Defines the MVVM bridge layer that connects the statistical Model to the View through signal/slot mechanisms and property bindings. This layer handles data transformation, result presentation, and state management between Model and View components.

## ADDED Requirements

### Requirement: Connect model computations to view
The system SHALL establish bidirectional communication between statistical Model functions and View widgets through PyQt signals and properties.

#### Scenario: Model-View communication
- **WHEN** a statistical computation completes in the Model layer
- **THEN** the ViewModel emits a signal with the result that the View connects to and displays in the appropriate widget

### Requirement: Maintain application state
The system SHALL maintain the current CSV file path, selected variables, and active operations in application state variables.

#### Scenario: State management
- **WHEN** user selects a CSV file
- **THEN** the ViewModel updates the application state with the new file path and available variable names

### Requirement: Handle chart rendering requests
The system SHALL interpret graph type and variable selections from the View and pass them to the Model for data preparation and chart generation.

#### Scenario: Chart request handling
- **WHEN** user selects "Bar" graph type and chooses "Age" variable
- **THEN** ViewModel triggers the Model to prepare data for a bar chart of Age values

## REMOVED Requirements
None.

## RENAMED Requirements
None.