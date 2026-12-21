# Spec Delta

## Purpose

Defines the application orchestration layer that manages the overall flow of the PyEst application, including main window management, file dialog integration, and coordination between Model, View, and ViewModel components.

## ADDED Requirements

### Requirement: Initialize application
The system SHALL create and show the main application window with appropriate initial layout and state.

#### Scenario: Application initialization
- **WHEN** the application starts
- **THEN** a main window is created with a central widget, menu bar, and status bar, and becomes visible

### Requirement: Manage file operations
The system SHALL provide functionality to open CSV files and save analysis results.

#### Scenario: Open CSV file
- **WHEN** user selects "Carregar Arquivo" from File menu
- **THEN** a file dialog opens, user selects a CSV file, and the file is loaded into the Model for analysis

### Requirement: Coordinate analysis workflow
The system SHALL coordinate the workflow between Model (statistical computations), ViewModel (state and signal handling), and View (display components).

#### Scenario: Workflow coordination
- **WHEN** user selects "Média" (Mean) from Central Tendency menu
- **THEN** ViewModel triggers Model computation, receives result via signal, and View displays the result in the output area

## REMOVED Requirements
None.

## RENAMED Requirements
None.