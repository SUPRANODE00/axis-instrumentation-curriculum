# Module 5: Kinetic Islanding Response Analysis

## Objective
Identify the signature of galvanic detachment in your telemetry data by analyzing the Kinetic Modulation Coefficient ($\kappa$).

## Theoretical Basis
Galvanic detachment occurs when the system's ground reference is removed. In our Axis-Instrumentation model, this transition creates a distinct spike in $\kappa$ as the system shifts from a common-grounded state to an isolated medium-source state.

## Interpreting kappa_fluctuation.png
Your generated graph maps $\kappa$ over time. Analyze the following phases:
1. **Baseline Phase:** The period before detachment. Expect a stable, low-$\kappa$ value representing the system's noise floor.
2. **The "Islanding" Signature:** A sharp transient spike in $\kappa$. This is the moment of galvanic detachment.
3. **Settling Period:** The post-spike region where the medium-source model re-establishes equilibrium.

## Analysis Task
Using your `master_telemetry.log`, identify the timestamp where $\kappa$ exceeds 1.2x your baseline average. This timestamp represents the "Zero-Ground" coordinate for your capstone thesis.
