# Spec Delta

## Purpose

Defines the PyQt6-based View layer of the MVVM application: all window, widget, menu, and dialog components that render statistical results and chart selections to the user.

## ADDED Requirements

### Requirement: Provide menu-driven interface
The system SHALL provide a main window with menu items for file operations (load CSV, save output) and analysis categories (central tendency, dispersion, inference, graphs).

#### Scenario: Main window with menus
- **WHEN** the application starts
- **THEN** a main window is displayed with menu bar containing File, Central Tendency, Dispersion, Inference, and Graphs menus

### Requirement: Display analysis results
The system SHALL display computed statistical results in a scrollable output area in the main window.

#### Scenario: Results display
- **WHEN** a statistical operation completes
- **THEN** the result text is appended to the output area

### Requirement: Provide graph controls
The system SHALL provide controls to select a graph type (bar, bar-stacked, barh-stacked, hist, box, scatter, kde) and variables before plotting.

#### Scenario: Graph configuration controls
- **WHEN** user selects a graph type from a dropdown
- **THEN** corresponding plot options are shown or disabled based on the selection

### Requirement: Support CSV file loading
The system SHALL allow the user to load a CSV file via a file dialog.

#### Scenario: Load CSV
- **WHEN** user selects "Carregar Arquivo" from the File menu and picks a CSV file
- **THEN** the file path is stored and the file content is displayed in the output area
