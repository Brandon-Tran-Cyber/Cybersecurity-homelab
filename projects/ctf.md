# Authorized CTF Security Assessment

Author: Brandon Tran

## Scope, findings and limitations

Academic controlled exercise, October 2026. Documented eight flags across five phases: discovery, web enumeration, SSH access, filesystem investigation and privileged file access through an unsafe SUID program. Findings included exposed backups, credentials in web-accessible content and excessive privileges. Recommended removing exposed backups, rotating credentials, restricting privileged programs and reviewing logs. Elevated file access did not establish an interactive root shell. Source: Brandon_Tran_CTF_Lab_Learning_Guide.docx. Challenge solutions, credentials and flags omitted.

## Publication scope

Sanitized educational summary. No original IP addresses, credentials, raw logs or restricted coursework files are included.

## Attack-path analysis
```mermaid
flowchart LR
 A[Service discovery] --> B[Exposed backup]
 B --> C[Credential exposure]
 C --> D[SSH session]
 D --> E[Local evidence]
 E --> F[Privileged file access]
```

| Control failure | Defensive action | Proposed retest |
|---|---|---|
| Public backup | Store outside web root | Confirm unauthorized request denied |
| Exposed credentials | Rotate and remove secrets | Confirm old credentials rejected |
| Unsafe privileged reader | Remove unnecessary SUID and restrict paths | Confirm ordinary user cannot read protected file |

Eight flags were documented; actual flag values are withheld.
