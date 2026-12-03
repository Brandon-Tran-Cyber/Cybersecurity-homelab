# Cybersecurity Lab and Academic Portfolio

**Brandon Tran | Cybersecurity student | RRC Polytech**

This portfolio documents my hands-on learning in security engineering, infrastructure security, monitoring and risk management. Projects are developed in authorized lab environments.

## Featured technical projects

| Project | Technical focus |
|---|---|
| [Mini SOC](https://github.com/Brandon-Tran-Cyber/wazuh-siem-homelab) | Centralized telemetry, IDS, FIM and troubleshooting |
| [FortiGate](projects/fortigate-firewall.md) | Firewall and IPS analysis |
| [Nessus](projects/nessus.md) | Vulnerability assessment and remediation |
| [Northgate DFIR](projects/incident-investigation.md) | Incident reconstruction and forensic evidence |
| [Enterprise architecture](projects/enterprise-network.md) | Segmentation and cloud security design |

```mermaid
flowchart LR
 A[Infrastructure security] --> B[Monitoring and detection]
 B --> C[Investigation]
 C --> D[Remediation and governance]
 D --> A
```

This diagram represents the portfolio's learning themes, not a single integrated deployment.

## Project portfolio — 15 documented projects

| Project | Focus | Status |
|---|---|---|
| [Wazuh SIEM](https://github.com/Brandon-Tran-Cyber/wazuh-siem-homelab) | Endpoint monitoring and alert analysis | Completed |
| [Suricata IDS](https://github.com/Brandon-Tran-Cyber/wazuh-siem-homelab/blob/main/docs/suricata-ids.md) | Network detection | Completed |
| [Nessus](projects/nessus.md) | Vulnerability assessment | Completed lab |
| [FortiGate](projects/fortigate-firewall.md) | Firewall policy and IPS | Completed |
| [Sysmon](https://github.com/Brandon-Tran-Cyber/wazuh-siem-homelab/blob/main/docs/sysmon.md) | Windows telemetry | Completed |
| [Linux security administration](projects/linux-security.md) | Monitoring and security assessment | Completed scoped lab |
| [Network segmentation](projects/network-segmentation.md) | VLANs and access control | Completed |
| [Northgate DFIR](projects/incident-investigation.md) | Incident reconstruction | Documented investigation |
| [IT asset audit](projects/asset-audit.md) | Asset security risk | Completed case study |
| [CTF](projects/ctf.md) | Authorized penetration testing | Completed lab |
| [Enterprise MFA](projects/mfa.md) | Identity security | Completed proposal |
| [Asset lifecycle](projects/asset-lifecycle.md) | Risk-based replacement | Completed case study |
| [Security awareness](projects/security-awareness.md) | Employee guidance | Completed coursework |
| [Enterprise LAN and cloud](projects/enterprise-network.md) | Secure architecture | Completed proposal |
| [Apache](projects/apache.md) | Web infrastructure | Documented prototype |

Wazuh SIEM, Suricata IDS and Sysmon are complete within their documented lab scope and originate from the same collaborative Mini SOC project. Original screenshots and raw logs are not published.

FortiGate and network segmentation document a separate academic networking lab, not a personal network. Completion refers to the documented scope; unverified enforcement tests are identified in the project notes. Original school IPs and raw configurations are excluded.

## Evidence and reproducibility
Each project distinguishes documented findings from proposed tests or illustrative configurations. Diagrams are reconstructed from documented scope or explicitly labeled proposals. Raw screenshots and logs are withheld pending redaction and publication permission.

## Approach
- Define scope and architecture.
- Configure controls in an isolated lab.
- Validate expected behavior and record actual results.
- Document findings, limitations and remediation.
- Redact credentials, personal information and restricted coursework.

## Tools
VMware Workstation, Ubuntu, Windows, Kali Linux, Wazuh, Suricata, Nessus, FortiGate and Sysmon.

Completed documentation does not imply production deployment or verification of every recommended control. Several projects share underlying academic labs. Evidence limitations are recorded in each project.
