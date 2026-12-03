# Northgate Digital Forensics and Incident Response

Author: Brandon Tran

## Scope, findings and limitations

Academic simulated investigation, November 2026. Recovered conversation notes describe 47 failed authentication attempts, subsequent successful service-account login (4624), file share access, suspicious batch execution, security log clearing (1102) and logoff. Notes also describe Wireshark analysis of cleartext HTTP credentials and recovery of a deleted batch file. Recommended credential rotation, encrypted transport, centralized logging and preservation of forensic evidence. Original forensic exports not recovered; findings are reported from prior investigation notes, not independently revalidated. Identifiers and credentials omitted.

## Publication scope

Sanitized educational summary. No original IP addresses, credentials, raw logs or restricted coursework files are included.

## Reconstructed sequence (prior notes)
```mermaid
flowchart LR
 A[Failed logins] --> B[Successful logon]
 B --> C[Share access]
 C --> D[Batch execution]
 D --> E[Security log cleared]
 E --> F[Logoff]
```

| Evidence source | Analytical purpose |
|---|---|
| Windows security events | Correlate authentication and log clearing |
| Packet capture | Inspect transport security |
| Forensic disk image | Recover deleted artifact |

Recommended revalidation: hash original evidence, record timezone, correlate account and host identifiers, verify event records and preserve chain of custody. A successful login following failures is suspicious but alone does not establish attribution. No original exports available for independent confirmation.
