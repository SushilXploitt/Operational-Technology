# OT/ICS Protocol Field Guide

This guide is an introduction for defensive analysts. It is not a protocol implementation or an instruction to interact with live devices.

| Protocol | Common context | Defensive review themes |
|---|---|---|
| Modbus TCP | PLC and supervisory communications | Expected peers, function-code context, unusual write activity |
| DNP3 | Utilities and telemetry | Master/outstation roles, event context, expected control paths |
| IEC 60870-5-104 | Power and telecontrol systems | ASDU context, peer relationships, command authorization evidence |
| OPC UA | Industrial interoperability | Endpoint identity, certificate hygiene, authentication and encryption configuration |
| EtherNet/IP | Industrial automation | Expected controllers, device inventory and communication paths |
| PROFINET | Industrial Ethernet | Asset roles, topology and expected cyclic communication |
| BACnet | Building automation | Device inventory, network boundaries and service exposure |
| MQTT | IIoT and telemetry | Broker identity, topic governance, authentication and TLS posture |
| S7 communication | Siemens automation environments | Asset context, approved engineering paths and monitoring coverage |
| CAN Bus | Embedded and automotive systems | Message ownership, gateway boundaries and anomaly context |

## Analysis discipline
- Establish asset roles before interpreting traffic.
- Distinguish observed facts from hypotheses.
- Understand that protocol visibility varies with encryption, capture location and network architecture.
- Do not infer malicious intent from a function code or message type alone.
- Validate findings with system owners and process context.

## Further study
Consult the relevant protocol specifications, vendor documentation, IEC 62443 publications and NIST SP 800-82. Respect licensing and access restrictions for standards.
