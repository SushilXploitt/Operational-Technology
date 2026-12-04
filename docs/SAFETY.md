# Safety, Ethics and Dataset Handling

OT CyberLab is strictly focused on safe, authorized, defensive education.

## Non-negotiable rules
- Do not connect lab exercises to live production control systems.
- Do not scan, probe, fuzz, exploit, modify or send test traffic to real PLCs, RTUs, HMIs, DCS, SIS or other OT assets.
- Do not perform packet injection or replay against operational networks.
- Do not bypass safety interlocks or process controls.
- Obtain written authorization and site approvals for any real-world assessment outside this repository.

## Dataset hygiene
Before sharing a dataset:
1. Confirm ownership and redistribution permission.
2. Remove credentials, tokens, personal data and customer identifiers.
3. Review IP addresses, hostnames, MAC addresses, DNS names and embedded metadata for sensitive information.
4. Confirm that the file contains no confidential process or facility information.
5. Record provenance, license, capture context, limitations and SHA-256 checksum.
6. Prefer synthetic traffic when the original data cannot be safely shared.

## Lab environment
Use synthetic files, offline analysis and isolated training environments. A lab is not a safe environment merely because it is called a cyber range; verify isolation and authorization.

## Responsible disclosure
Never publish details that expose a real facility. Report concerns privately to the affected owner or maintainer.
