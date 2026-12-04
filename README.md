# OT CyberLab
### Industrial Cybersecurity Research, Detection & Defence

**Explore. Analyse. Detect. Defend.**

OT CyberLab is an open-source community initiative for industrial cybersecurity practitioners, OT/ICS defenders, researchers, students and security engineers. It brings together defensive research, protocol learning, offline investigation exercises, detection engineering resources and practical lab guides.

> **Safety-first scope:** This project is designed for passive, offline and authorized defensive learning. Do not connect exercises to live operational technology or production control systems. No active scanning, packet injection, exploit execution or device manipulation is required or authorized by this project.

## What you will find

| Workstream | Contents |
|---|---|
| OT/ICS learning | Purdue Model, zones and conduits, OT architecture and security fundamentals |
| Protocol field guide | Modbus TCP, DNP3, IEC 60870-5-104, OPC UA, EtherNet/IP, PROFINET, BACnet and MQTT |
| Defensive labs | Offline investigation scenarios, analyst tasks, hints and answer guides |
| PCAP catalogue | Dataset manifests, provenance, checksums and analysis objectives |
| Detection engineering | Defensive detection concepts, sample queries and triage guidance |
| Risk & governance | Asset criticality, exposure review, IEC 62443-aligned concepts and assessment workflows |
| Community | Contribution guides, issue templates and research collaboration |

## Existing OT analytics toolkit

The repository's original defensive analytics workstreams remain part of the project:
- OT Asset Risk Analyzer
- OT Security Maturity Analyzer
- Purdue Architecture Validator
- Executive Risk Dashboard

These are intended for offline analysis of approved inputs and decision support. Review each tool's implementation and documentation before use; do not treat illustrative scores as operational risk determinations.

## Start here

1. Read [the safety and lab rules](docs/SAFETY.md).
2. Follow the [getting started guide](docs/GETTING-STARTED.md).
3. Explore the [protocol field guide](docs/PROTOCOLS.md).
4. Choose a [defensive lab](labs/README.md).
5. Review the [challenge catalogue](challenges/CHALLENGE-CATALOGUE.md).
6. Submit improvements using [CONTRIBUTING.md](CONTRIBUTING.md).

## Lab catalogue

| ID | Lab | Level | Focus |
|---|---|---|---|
| LAB-001 | OT Network Baseline Review | Beginner | Establish expected communications |
| LAB-002 | Modbus Function-Code Triage | Beginner | Interpret authorized sample traffic |
| LAB-003 | DNP3 Event Review | Intermediate | Review master/outstation activity |
| LAB-004 | IEC-104 Command Context | Intermediate | Classify telecontrol message patterns |
| LAB-005 | OT Asset Inventory Risk | Beginner | Prioritize assets using offline data |
| LAB-006 | Purdue Segmentation Review | Intermediate | Review zones, conduits and flows |
| LAB-007 | OT Detection Engineering | Advanced | Develop and validate defensive detections |
| LAB-008 | OT Incident Timeline | Intermediate | Build an evidence-led incident timeline |

## Repository map

- `docs/` — learning guides, safety, protocols and methodology
- `labs/` — lab briefs, tasks and answer guides
- `challenges/` — bite-sized analyst challenges and progression catalogue
- `datasets/` — dataset index, manifest schema and sample metadata
- `detection-rules/` — defensive detection concepts and examples
- `tools/` — offline helper utilities and tool guidance
- `website/` — public-facing community landing page
- `.github/` — issue templates and contribution workflows

## Dataset policy

The repository prioritizes synthetic, sanitized or explicitly redistributable data. Large captures should be hosted through an appropriate dataset repository or object-storage service, with a manifest, license, provenance statement and SHA-256 checksum recorded here. Never commit production captures, credentials, personal data, customer information or sensitive network identifiers.

## Community participation

- Open an issue to suggest a lab, protocol guide or detection idea.
- Submit a pull request with reproducible steps and clear references.
- Include data provenance and licensing for every contributed dataset.
- Keep content vendor-neutral and focused on defensive learning.

## Maintainer

Created and maintained as an independent community research initiative by **Sushil Kumar Dash**.

## Disclaimer

This repository is provided for education, research and authorized defensive security work. Content is illustrative and does not constitute operational instructions for testing live industrial environments. Always obtain written authorization and follow site safety, change-management and process-safety requirements.

---
**OT CyberLab — Building practical knowledge for safer industrial environments.**
