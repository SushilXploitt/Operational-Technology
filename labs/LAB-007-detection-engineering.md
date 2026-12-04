# LAB-007 — OT Detection Engineering

**Level:** Advanced  
**Mode:** Offline rule-design exercise  
**Objective:** Design a defensible analytic for an OT monitoring use case.

## Scenario
The team has an approved, sanitized set of network metadata and wants to identify communication patterns that deviate from an established baseline.

## Tasks
1. State the detection hypothesis and intended coverage.
2. Define required telemetry and data-quality assumptions.
3. Describe benign explanations and likely false positives.
4. Specify severity, triage steps and escalation owner.
5. Define a safe validation plan using synthetic replay-free test records or unit tests.

## Deliverable
A detection specification containing logic description, data dependencies, test cases, false-positive considerations and response guidance.

## Answer guide
A mature analytic is explainable, testable and tied to asset context. It should not trigger automatic blocking or changes to control traffic.
