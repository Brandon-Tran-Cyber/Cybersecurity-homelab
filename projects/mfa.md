# Yarrow-Mullein Bank — Enterprise MFA Architecture

Author: Brandon Tran | Term 2 COMP-1309 | Collaborative academic proposal

Microsoft Entra ID was the preferred option; Cisco Duo and RSA SecurID were alternatives. My assigned contribution was implementation details and change effects. Scope: 5,000 employees and contractors across 120 branches; nine-week proposed rollout.

| Implementation estimate (CAD) | Cost |
|---|---:|
| Identity integration | $20,000 |
| Internal labour | $18,000 |
| Pilot | $8,000 |
| Training | $7,000 |
| Security review and documentation | $7,000 |
| Contingency | $10,000 |
| Total | $70,000 |

Annual internal support $12,000 is separate. Additional licenses, keys, taxes and vendor support excluded. Illustrative 5,000 × $9.50 × 12 = $570,000 annual licensing if all users need new licenses; not a current quote.

Weeks 1–2 requirements and approval; 3–4 integration and testing; 5 IT pilot; 6 expanded pilot; 7–8 phased rollout; 9 validation and handover. Test emergency access, MFA enforcement, recovery, VPN and application compatibility. Stop rollout for critical application outage, revert affected policies under approval while preserving existing VPN MFA, validate services and notify CAB. Proposed restoration target 30 minutes, not an SLA. No production deployment or realized savings claimed.

Sources: COMP-1309 Assignment 4 Business Case, MFA budget breakdown and downtime/rollback plan.