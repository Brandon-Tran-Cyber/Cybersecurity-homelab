# FortiGate Firewall and Intrusion Prevention

Author: Brandon Tran

Academic networking security lab (COMP-1284), collaborative coursework. This is not a personal or production network.

## Platform and implementation
FortiGate 61F running FortiOS 7.4.8. Configuration backups demonstrate WAN, LAN and DMZ interfaces, hardware switching, FortiLink and a later wireless interface. Separate configuration snapshots represent different lab stages, not one simultaneous topology.

## IPS validation — March 23, 2026
| Signature | Severity | Logged action | Events |
|---|---|---|---:|
| Bash.Function.Definitions.Remote.Code.Execution | Critical | dropped | 3 |
| Apache.Expect.Header.XSS | Medium | detected | 2 |

All five events concern HTTP traffic from the lab WAN toward a DMZ endpoint. The three dropped events demonstrate IPS enforcement; the two detected events establish detection only, not blocking. Signature matches do not prove successful exploitation or endpoint vulnerability.

## Security recommendations
Review detection-only signatures before changing enforcement, restrict administrative access to trusted management networks, disable unnecessary plaintext management services, review firewall policies for least privilege, and retain sanitized logs for incident investigation.

## Evidence and scope
Sources: baseconfig.conf, module11.conf, module12 configuration backup, newswitchports.conf and intrusionprevention.log; COMP-1284 coursework. Raw backups and logs are deliberately not published. All original IP addresses, credentials, device identifiers and payloads are excluded. Nessus and antivirus results are not established by these files.
