# Design

## Context

PyEst currently consists of a single 538-line Python file (`source/PyEst.py`) using Tkinter for its GUI. The code has no separation of concerns: global variables (`arquivoTratamento`), monolithic functions handling both UI and computation, and no testable units. The goal is to restructure into a modern, maintainable application using PyQt6 with MVVM architecture.

Key constraints and decisions:
- Must preserve all existing statistical functionality (central tendency, dispersion, correlation, regression, 8 chart types)
- Must use PyQt6 (version 6.12+) for GUI toolkit
- Must apply MVVM pattern for testability and modularity
- Must support offline desktop use without network dependencies
- Must maintain or improve current user experience (academic-tool style)

The MVVM decomposition:
- **Model**: Pure Python statistical functions operating on CSV data (see specs/statistics/model/spec.md)
- **View**: PyQt6 widgets and windows for user interaction and chart rendering (see specs/statistics/view/spec.md)
- **ViewModel**: Signal/slot bindings and state management connecting Model to View (see specs/statistics/viewmodel/spec.md)
- **Application**: Main window, file dialog integration, and workflow coordination (see specs/application/orchestration/spec.md)

Existing modules will be split:
- `statistics/` — pure computation functions
- `ui/` — PyQt6-based View components
- `core/` — ViewModel orchestration
- `app.py` — entry point, QApplication setup, main window

New dependencies added: PyQt6, PyQt6-qt6 (runtime). Existing dependencies retained: pandas, numpy, matplotlib, python-dateutil.

## Goals / Non-Goals

**Goals:**
- Migrate all current statistical operations to the new architecture
- Create a testable Model layer with no GUI dependencies
- Provide a modern, responsive GUI using PyQt6 layouts and styling
- Enable unit testing of statistical functions using pytest
- Structure code for easy addition of new features (charts, statistical measures)

**Non-Goals (for Phase 1):**
- Complete redesign of statistical methods or algorithms
- Integration with cloud services or remote data sources
- Web-based interface or browser deployment
- Full data visualization customization beyond the 8 supported chart types
- Migration of existing Tkinter-specific customizations that have no PyQt6 equivalent

## Decisions

### Decision: MVVM over MVC
Chose MVVM because PyQt6's signal/slot mechanism maps naturally to the View-ViewModel boundary, and the Model-ViewModel separation enables unit testing of statistical functions without Qt event loop requirements. MVC's Controller would duplicate much of the signal-handling logic.

### Decision: PyQt6 over other Qt bindings
PyQt6 (6.12.1) is the most recent stable release with full feature coverage, active maintenance, and compatible licensing. PySide6 is a viable alternative but PyQt6 has slightly better documentation for the specific version used in testing.

### Decision: Pure Python Model layer
Statistical functions will not import PyQt6 or any GUI library. This enables testing with plain `pytest` without QApplication initialization. All data transformations operate on pandas DataFrames or plain Python lists.

### Decision: Preserve existing statistical methods
All 8 chart types (cumsum, bar, bar-stacked, barh-stacked, hist, box, scatter, kde) and all statistical measures (mean, median, mode, variance, std dev, quantiles, covariance, correlation, regression) will be preserved from the current implementation. No new methods are added in this phase.

### Decision: uv-based dependency management
All Python dependencies will be managed through uv's virtual environment, replacing the previous system-wide pip approach. This ensures reproducible installations and offline capability.

## Risks / Trade-offs

- [Risk] GUI migration may change layout/positioning of controls; users familiar with the Tkinter interface may notice repositioned elements.
  - [Mitigation] Design the PyQt6 layout to follow the same logical flow; provide a compatibility shim if needed.

- [Risk] PyQt6 licensing may be a concern for some distribution channels (GPL vs LGPL considerations).
  - [Mitigation] Evaluate PySide6 as fallback if licensing becomes an issue; both bindings are functionally equivalent for this use case.

- [Risk] Splitting one 538-line file into multiple modules may introduce import errors or circular dependencies.
  - [Mitigation] Run `pytest` after each module addition; keep dependency direction Model → ViewModel → View strictly unidirectional.

- [Risk] Chart rendering via matplotlib from within PyQt6 may have event loop conflicts.
  - [Mitigation] Use matplotlib's `FigureCanvasQTAgg` backend which is designed for Qt integration; test extensively.

- [Risk] MVVM overhead may make simple operations feel more complex than the original Tkinter code.
  - [Mitigation] Keep ViewModel thin; most signal/slot connections are one-liners. The benefit is testability and extensibility.

## Open Questions

- Should the output area use a `QTextEdit` or `QPlainTextEdit` for results display? (Decide during implementation based on performance with large datasets)
- Should chart windows be modeless dialogs or integrated into the main window as tabs? (Decide based on screen real estate considerations)
- What is the preferred layout manager: `QGridLayout` for precise control or `QVBoxLayout/QHBoxLayout` for simpler arrangements? (Depends on specific widget arrangements)
