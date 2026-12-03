# IT Asset Security Audit

Author: Brandon Tran

## Scope, findings and limitations

Academic simulated inventory assessment. Identified unsupported operating systems, disabled encryption, inactive endpoint protection, overdue updates and missing or former-employee assignments. Prioritized devices with overlapping control failures; recommended verifying custody, patching, encryption and endpoint protection, and centralized ITAM for a scenario of 500 computers. Source: Brandon_Tran_IT_Asset_Inventory_and_Audit.docx. No real institutional assets audited.

## Publication scope

Sanitized educational summary. No original IP addresses, credentials, raw logs or restricted coursework files are included.

## Risk triage
| Scenario asset | Documented issue | Recommended action |
|---|---|---|
| PC-002 | Unsupported updates; encryption disabled | Isolate or restrict pending supported OS and encryption |
| PC-007 | Same issues plus inactive endpoint protection | Highest priority investigation |
| PC-004 | Inactive endpoint protection; under repair | Validate protection before return |
| PC-005 | Former employee assignment | Verify custody and revoke stale access |
| PC-009 | Updates overdue | Patch and verify |

Suggested inventory schema: asset ID, owner, location, OS support, patch status, encryption, endpoint protection, last verification, lifecycle status. Proposed validation: reconcile inventory against endpoint management and physical custody.
