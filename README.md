# Axis Instrumentation Curriculum

<img src="blob:chrome-untrusted://media-app/10483be1-2f91-4201-a407-79385d2886a6" alt="Gemini_Generated_Image_nbzudunbzudunbzu.png"/>


## Overview
This repository provides a high-fidelity environment for experimentation with the **Medium-Source Model**. It includes automated telemetry aggregation, kinetic modulation calculation, and visual transient response analysis.

## Pipeline Automation
The project is orchestrated via a `Makefile`. To run the full validation and analysis suite, simply use:

```bash
make
```

## Module Structure
- `/labs/lab_02_kinetic_throughput_bench/`: Core analysis scripts.
- `/assets/data_logs/`: Telemetry inputs and generated graph outputs.
- `/docs/`: Pedagogical modules for thesis analysis.
- `/tests/`: Automated unit tests for mathematical verification.

## Grading & Analysis
Students are expected to identify the "Islanding" signature in `kappa_fluctuation.png`. Refer to `/docs/module_5_kinetic_islanding_response.md` for specific criteria.
