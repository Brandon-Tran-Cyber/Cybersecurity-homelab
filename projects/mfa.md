# Enterprise MFA Design Proposal

Author: Brandon Tran

## Scope, findings and limitations

Academic collaborative case study, November 2026. Proposed MFA for 5,000 users using Cisco Duo and Microsoft Entra ID, with a nine-week target and estimated CAD 70,000 one-time implementation budget. Design includes staged rollout, testing, rollback and change approval. Validate licensing, integration compatibility, recovery procedures and phishing-resistant options before deployment. Estimates are planning assumptions, not actual costs. Source: MFA Solution Recommendations and CAB presentation, as recovered from prior coursework discussion. Not a deployed solution.

## Publication scope

Sanitized educational summary. No original IP addresses, credentials, raw logs or restricted coursework files are included.

## Proposed identity architecture
```mermaid
flowchart LR
 U[Employee] --> I[Identity provider]
 I --> M[MFA policy and verification]
 M --> A[Approved applications]
 I --> L[Sign-in logs]
```

| Proposed acceptance test | Expected result |
|---|---|
| Enrolled user | Access after required verification |
| Unenrolled user | Controlled enrollment or denial |
| Lost authenticator | Verified recovery process |
| Unexpected prompt | User rejects and reports |
| Pilot failure | Approved rollback with compensating controls |

Sequence: discovery, integration design, pilot, staged rollout, support handover. Confirm exact Duo/Entra integration and licensing before procurement.
