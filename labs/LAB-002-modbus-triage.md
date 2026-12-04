# LAB-002 — Modbus Function-Code Triage

**Level:** Beginner  
**Mode:** Offline packet review  
**Objective:** Understand Modbus TCP traffic in context.

## Scenario
A fictional offline capture contains normal read requests and a small number of write-related messages. No live device is involved.

## Tasks
1. Identify client and server roles from the capture context.
2. Distinguish read-oriented and write-oriented function-code categories.
3. Record timestamps, peers and transaction context for notable messages.
4. Compare observations with the fictional asset and change records.
5. Explain why a write operation alone is insufficient to establish malicious activity.

## Deliverable
A short triage report using the analyst worksheet.

## Hints
- Confirm the expected role of each peer.
- Correlate with authorized engineering or maintenance activity.
- Record what the capture cannot prove.

## Answer guide
A sound analysis identifies the relevant messages, checks whether the source and timing align with documented activity, and requests owner validation where context is missing. Recommendations should focus on approved monitoring and access governance.
