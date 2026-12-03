# Nessus Vulnerability Assessment

Author: Brandon Tran

## Scope, findings and limitations

Academic collaborative lab, April 2026. Nessus scans covered LAN, DMZ and wireless segments. Coursework reports no critical or high findings; low and informational findings included ICMP timestamp disclosure and SSL/TLS configuration concerns. Authentication failed, limiting local patch and configuration visibility. Recommended restricting timestamp responses, reviewing TLS settings, restoring FortiGuard connectivity and tightening firewall policies. Credentialed rescanning and remediation verification remain recommended, not performed here. Source: FINAL_COMPLETE_Module14.docx and FINAL_Module14_Documentation.docx. Raw scan exports unavailable.

## Publication scope

Sanitized educational summary. No original IP addresses, credentials, raw logs or restricted coursework files are included.

## Assessment workflow
```mermaid
flowchart LR
 S[Nessus scanner] --> L[LAN]
 S --> D[DMZ]
 S --> W[Wireless]
 L --> R[Findings review]
 D --> R
 W --> R
 R --> P[Remediation plan]
```

| Finding | Risk | Recommended validation |
|---|---|---|
| ICMP timestamp disclosure | Reconnaissance information | Restrict timestamp requests and rescan |
| TLS configuration concerns | Potential weak transport settings | Inspect supported protocols and certificates |
| Authentication failure | Incomplete host visibility | Configure approved scan credentials and verify successful authentication |

No exact plugin IDs, counts or CVEs are available. Zero reported high findings is not proof of a secure network.
