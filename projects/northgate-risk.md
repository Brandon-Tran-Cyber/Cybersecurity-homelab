# Northgate — Cybersecurity Risk Assessment

Author: Brandon Tran | Term 2, Security Foundations, Module 7 | December 2026

Academic configuration audit, sensitive-data discovery and risk assessment. Weighted baseline score: 7/77 (9.09%); 10 of 12 configuration checks failed. Seven files were identified as containing sensitive data. These are worksheet results, not a formal compliance certification.

| Risk | Likelihood × impact | Rating |
|---|---|---|
| Public payment-card data | 5 × 4 = 20 | Critical |
| Payroll data | 3 × 5 = 15 | High |
| Privileged credential exposure | 4 × 5 = 20 | Critical |
| Weak password policy | 4 × 5 = 20 | Critical |
| SMBv1 | 4 × 5 = 20 | Critical |
| Domain firewall disabled | 4 × 5 = 20 | Critical |
| RDP without NLA | 4 × 4 = 16 | High |
| SMB signing not required | 3 × 4 = 12 | High |
| Payroll vendor | 3 × 5 = 15 | High |

## Quantitative scenario
Asset value $400,000 × exposure factor 50% = SLE $200,000. ARO 0.25 gives ALE $50,000; proposed ARO 0.05 gives ALE $10,000. Annual mitigation cost $12,000; estimated net annual benefit $28,000; derived ROSI 233.33%. These are scenario estimates, not realized savings.

Prioritize restricting exposed payment data and rotating privileged credentials. Review retention obligations before secure deletion; disable obsolete protocols, restore firewall protections, and review vendor controls. Temporary acceptance of SMB signing risk requires authorized approval and review. No fixes claimed implemented.

Evidence: Module-7-Tran.docx. Sensitive records and identifiers withheld.