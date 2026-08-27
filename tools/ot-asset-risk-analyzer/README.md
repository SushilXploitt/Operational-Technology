# OT Asset Risk Analyzer

A lightweight passive analytics utility for prioritizing assets from an approved inventory export.

## Input
CSV fields:
- asset_name
- asset_type
- purdue_level
- criticality (1–5)
- exposure (1–5)
- lifecycle_risk (1–5)

## Scoring
The default model is transparent and configurable:

`Risk Score = (Criticality × 0.5 + Exposure × 0.3 + Lifecycle Risk × 0.2) × 20`

## Use
```bash
python analyzer.py
```

This prototype performs offline analysis only and does not scan, probe, authenticate to, or communicate with OT devices.
