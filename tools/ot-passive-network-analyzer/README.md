# OT Passive Network Communication Analyzer

A defensive, offline analytics prototype for reviewing exported OT network communication metadata.

## Scope
The tool consumes approved CSV exports and identifies communication patterns, zone crossings, and candidate review items. It does **not** scan networks, transmit packets, authenticate to devices, or modify industrial systems.

## Input fields
- timestamp
- source_asset
- source_zone
- destination_asset
- destination_zone
- protocol
- port
- bytes

## Analytics
- Communication volume by protocol
- IT/OT zone-crossing visibility
- Newly observed communication pairs relative to an optional baseline
- High-level review flags for unusual cross-zone paths

## Intended use
Use exported flow metadata, SIEM data, packet-analysis summaries, or other authorized offline datasets. Findings should be validated by OT operations and security teams before any change is made.
