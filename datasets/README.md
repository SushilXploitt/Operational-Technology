# Dataset Library

This directory is the index for OT CyberLab datasets. The initial release intentionally contains metadata and lab briefs rather than real industrial captures.

## Contribution requirements
Every dataset must include:
- Unique ID and descriptive title
- Protocols and scenario summary
- Synthetic / sanitized / public-source classification
- Provenance and redistribution license
- File size and SHA-256 checksum
- Sanitization statement and known limitations
- Analysis objectives and expected tools

See [manifest schema](MANIFEST-SCHEMA.md). Large files should be hosted externally with stable links; keep manifests and checksums in Git.

**Never upload production traffic, credentials, customer data, facility identifiers or confidential process information.**
