# Active Directory security lab — implementation plan

Author: Brandon Tran

Status: planned; not deployed or validated.

## Architecture
```mermaid
flowchart LR
 DC[Windows Server domain controller] --- N[Isolated virtual network]
 C[Windows client] --- N
```

Use a host-only VMware network and supported evaluation media. Use fictional accounts and an isolated lab domain such as ad.example.test. Keep DNS on the domain controller for domain clients. Do not expose the domain controller to the public internet.

## Milestones
1. Install server and client VMs; record versions and snapshots.
2. Install AD DS and DNS; create a new forest; join client.
3. Create separate test users, groups and OUs; delegate only required rights.
4. Configure password and lockout policy, audit policy and restricted administrative access.
5. Generate controlled successful and failed logons; inspect Security events 4624 and 4625, and account lockout 4740 where applicable.
6. Record observed outcomes, policy settings and troubleshooting; sanitize screenshots.

## Acceptance criteria
Domain join succeeds; ordinary user cannot perform administrative tasks; effective policy matches intent; relevant audit events are visible. These are expected results, not observed results.

## Safety
Use test credentials only; retain emergency administrative access and snapshots. Do not apply policies to school or production systems.
