# IT Asset Lifecycle Decisions

Author: Brandon Tran

## Scope, findings and limitations

Academic financial institution case study. Recommended replacing Server A and Desktop C, maintaining Laptop B, upgrading Firewall D and retiring Laptop E. Considered critical vulnerabilities, support expiry, maintenance costs, business continuity and former-employee assignment. Recommended controlled migration, firmware testing, access revocation and secure disposal. Source: IT_Asset_Lifecycle_Completed_Assignment.docx. Decisions are recommendations, not executed changes.

## Publication scope

Sanitized educational summary. No original IP addresses, credentials, raw logs or restricted coursework files are included.

## Decision workflow
```mermaid
flowchart TD
 A[Review asset] --> B[Assess security and support]
 B --> C[Assess business impact and cost]
 C --> D[Select maintain upgrade replace or retire]
 D --> E[Approve and validate change]
```

| Asset | Proposed acceptance criterion |
|---|---|
| Server A | Supported replacement; database availability and recovery tested |
| Laptop B | Continued patch and protection compliance |
| Desktop C | Reporting workload and patch compliance validated |
| Firewall D | Supported firmware; policies and connectivity retested |
| Laptop E | Access revoked; custody and secure disposal recorded |

These are proposed acceptance criteria, not executed tests.
