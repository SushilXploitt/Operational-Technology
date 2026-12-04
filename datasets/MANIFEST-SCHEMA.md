# Dataset Manifest Schema

Use this YAML structure for every proposed dataset:

```yaml
id: OT-DATA-001
title: Synthetic Modbus TCP baseline
classification: synthetic # synthetic | sanitized | public-source
protocols:
  - Modbus TCP
scenario: Normalized training example for protocol recognition
file_name: example.pcap
file_size_bytes: 0
sha256: ""
license: CC0-1.0
provenance: Generated for OT CyberLab; no production data used
sanitization:
  reviewed: true
  notes: No real facility identifiers or credentials
learning_objectives:
  - Identify communicating roles
  - Establish an expected traffic baseline
difficulty: beginner
limitations:
  - Synthetic traffic does not represent every vendor implementation
```

Do not mark a dataset as sanitized unless a documented review has been completed. Do not use a license unless you have authority to apply it.
