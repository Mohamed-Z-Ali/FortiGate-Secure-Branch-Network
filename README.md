# 🛡️ FortiGate 7.6 | Secure Branch Network & Security Analysis

<p align="center">
  <strong>A hands-on enterprise network security lab built with FortiGate 7.6 and EVE-NG.</strong>
  <br />
  Secure connectivity • Firewall administration • Threat prevention • Log analysis
</p>

<p align="center">
  <img alt="Project status" src="https://img.shields.io/badge/Status-In%20Progress-orange?style=for-the-badge" />
  <img alt="Platform" src="https://img.shields.io/badge/Platform-FortiOS%207.6-red?style=for-the-badge" />
  <img alt="Lab" src="https://img.shields.io/badge/Lab-EVE--NG-blue?style=for-the-badge" />
  <img alt="Focus" src="https://img.shields.io/badge/Focus-Network%20Security%20%7C%20Blue%20Team-17365D?style=for-the-badge" />
</p>

<!-- 📸 PROJECT BANNER PLACEHOLDER
     Add your own final project banner here after implementation.
     Suggested path: screenshots/project-banner.png
     Example:
     <p align="center">
       <img src="screenshots/project-banner.png" alt="FortiGate Secure Branch Network project banner" width="900" />
     </p>
-->

---

## 📌 Project Overview

This project builds a **secure two-branch enterprise network** using two FortiGate firewalls in an EVE-NG virtual lab.

The simulated company has a **Head Office** and a **Branch Office**. Each site has its own local network protected by a FortiGate firewall. The two sites communicate over a WAN connection, with a **Site-to-Site IPsec VPN** used to protect traffic between the branch networks.

The work goes beyond basic device configuration. It also focuses on validating security controls, reviewing firewall logs, investigating controlled connection attempts, and documenting the evidence.

> 🎯 **Main goal:** Design, configure, test, and document a small enterprise network while demonstrating practical network security and Blue Team investigation skills.

## ✨ Project Highlights

- 🧱 Two-FortiGate enterprise network lab.
- 🌐 WAN connectivity and inter-branch routing.
- 🔐 Firewall policies and user authentication.
- 🛡️ Two configured and tested security profiles.
- 🔒 Site-to-Site IPsec VPN.
- 🔎 Firewall traffic-log review and security analysis.
- 🧪 Controlled security validation scenarios.
- 📋 Evidence-based testing and investigation reports.

*Highlights will be updated to reflect only features that have been implemented and verified.*

---

## 🗺️ Network Architecture

The logical design contains two protected LANs connected through a WAN network.

```mermaid
flowchart LR
    PC1["💻 PC-1<br/>Head Office LAN"] --> LAN1["Head Office LAN"]
    LAN1 --> FG1["🛡️ FortiGate 1"]
    FG1 <-->|"WAN / IPsec VPN"| WAN["🌐 WAN / ISP Network"]
    WAN <-->|"WAN / IPsec VPN"| FG2["🛡️ FortiGate 2"]
    FG2 --> LAN2["Branch Office LAN"]
    LAN2 --> PC2["💻 PC-2<br/>Branch Office"]
```

<!-- 📸 TOPOLOGY SCREENSHOT PLACEHOLDER
     Capture the completed EVE-NG topology and save it as:
     screenshots/topology/eve-ng-topology.png

     After adding the image, uncomment:
     ![EVE-NG network topology](screenshots/topology/eve-ng-topology.png)
-->

### IP Addressing Plan

| Device | Interface / Role | IP Address |
|---|---|---|
| FortiGate 1 | Head Office LAN | `192.168.10.1/24` |
| FortiGate 1 | WAN | To be finalized |
| FortiGate 2 | Branch Office LAN | `192.168.20.1/24` |
| FortiGate 2 | WAN | To be finalized |
| PC-1 | Head Office endpoint | `192.168.10.10/24` |
| PC-2 | Branch Office endpoint | `192.168.20.10/24` |

*WAN addressing will be documented after the final EVE-NG WAN/ISP topology is selected.*

---

## 🧰 Lab Environment

| Component | Planned Setup |
|---|---|
| Firewall | 2 × FortiGate virtual appliances |
| FortiOS | 7.6 |
| Network emulator | EVE-NG |
| End devices | 2 virtual PCs |
| WAN | Simulated WAN / ISP network |
| Secure branch connectivity | Site-to-Site IPsec VPN |
| Security focus | Access control, traffic inspection, logging, and investigation |

*Exact VM image build, EVE-NG version, and available FortiGuard/VM entitlements will be recorded during setup.*

---

## ✅ 1. Official Project Requirements

The following items are specified in the project brief and form the core implementation scope.

| Requirement | What We Will Configure | What We Will Demonstrate |
|---|---|---|
| Two FortiGate devices | Deploy and configure both firewalls | The role of each security gateway |
| WAN connection | Connect the two sites through a WAN network | Inter-site connectivity |
| Two end devices | Add at least one endpoint at each site | End-to-end communication tests |
| Account configuration | Configure firewall administrator accounts | Admin access and privilege levels |
| Interface configuration | Configure LAN/WAN interfaces and IP addresses | Interface roles and status |
| Firewall policy | Create traffic-control policies | Allowed and denied traffic |
| Routing | Configure the required routes | How traffic reaches remote networks |
| Authentication | Configure user authentication | Access based on user identity |
| Two security profiles | Configure and apply two supported profiles | Their purpose and observed test results |
| VPN | Configure Site-to-Site IPsec VPN | Encrypted communication between branches |

---

## 🚀 2. Our Security-Focused Enhancements

These additions are intended to make the lab more practical and relevant to Network Security and Blue Team work. They are **additional work**, not replacements for the official requirements.

### 🧭 A. Network Security Design

- Document the network topology and IP addressing plan.
- Explain the purpose of each network segment and interface.
- Apply the **least-privilege** approach when designing firewall policies.
- Explain why each important policy is required.

**Evidence:** topology diagram, IP plan, and security-design notes.

### 🧪 B. Firewall Policy Validation

We will run controlled tests to verify that firewall policies behave as intended.

| Test Scenario | What We Will Check |
|---|---|
| Permitted connection | The intended traffic is allowed |
| Denied connection | The restricted traffic is blocked |
| Unauthorized access attempt | Access is denied where the policy requires it |
| Policy verification | The expected policy handles the test traffic |

**Evidence:** test procedure, actual result, matched policy where visible, and relevant log entry.

### 🛡️ C. Security Profile Testing

We will configure and test **two security profiles**, as required by the project brief.

Our initial candidates are:

- **Intrusion Prevention System (IPS)**
- **Web Filter**

The final selection depends on the available FortiGate VM features, FortiGuard services, and lab entitlements. If a candidate cannot be tested in this environment, we will select another supported profile and document the limitation.

For each selected profile, we will document:

1. Security purpose.
2. Configuration and related firewall policy.
3. Controlled test method.
4. Actual observed result.
5. Relevant logs or evidence.
6. Limitations, if any.

**Evidence:** profile settings, policy attachment, test output, and logs.

### 🔎 D. Firewall Log Analysis

We will enable appropriate logging and review the records generated by our test traffic.

The analysis will focus on fields available in the generated logs, such as:

- Source and destination IP addresses.
- Service or protocol.
- Firewall action (accept/deny).
- Matched policy, when recorded.
- Timestamp.
- Security-related event details, when available.

**Evidence:** sanitized log screenshots and written analysis.

### 🕵️ E. Simulated Security Investigation

We will create a controlled lab scenario based on an unauthorized connection attempt.

**Investigation workflow:**

1. Generate a safe, controlled connection attempt inside the virtual lab.
2. Review the relevant FortiGate logs.
3. Identify the source, destination, service, and recorded action.
4. Determine which policy handled the traffic, where available.
5. Explain why the traffic was allowed or denied.
6. Record the findings and recommend improvements.

The case will be clearly labelled as a **simulated lab investigation**, not a real-world incident.

**Evidence:** investigation case report and related sanitized logs.

### 📋 F. Testing, Troubleshooting & Documentation

For each major feature, we will record:

- Test objective.
- Test procedure.
- Expected result.
- Actual result.
- Evidence (screenshot or sanitized output).
- Conclusion and troubleshooting notes.

This makes the repository reproducible and shows how each security control was validated.

---

## 🧩 3. How This Connects to Blue Team & SOC Work

This project is a **network security lab with SOC-oriented analysis**. It is not a complete SOC platform or SIEM deployment.

| Security Operations Area | Project Activity | Practical Value |
|---|---|---|
| 🛡️ Prevention | Firewall policies, authentication, security profiles, IPsec VPN | Implement and understand security controls |
| 👀 Monitoring | Review firewall traffic and security logs | Understand recorded network activity |
| 🔎 Investigation | Analyze controlled connection attempts and policy decisions | Build evidence-based investigation habits |
| 🧰 Validation | Test permitted and denied traffic | Verify that security controls work as designed |
| 📝 Reporting | Document findings, evidence, and recommendations | Communicate technical results clearly |

### Optional SIEM Extension — Wazuh

A future extension may forward FortiGate logs to **Wazuh through Syslog**, then validate log reception and explore dashboards or detection rules.

This integration is **not part of the confirmed baseline scope**. It will only be listed as implemented if log forwarding, ingestion, and analysis are successfully tested and documented.

---

## 🛠️ 4. Implementation Roadmap

| Phase | Work | Scope |
|---|---|---|
| 01 | EVE-NG topology and device deployment | Core |
| 02 | FortiGate accounts, interfaces, and basic setup | Official requirement |
| 03 | Routing and firewall policies | Official requirement |
| 04 | User authentication | Official requirement |
| 05 | Two security profiles and validation | Official requirement |
| 06 | Site-to-Site IPsec VPN | Official requirement |
| 07 | SD-WAN and High Availability | Optional project-brief additions |
| 08 | Log analysis, simulated investigation, testing, and documentation | Our security-focused enhancements |
| 09 | Wazuh Syslog integration | Optional future extension |

---

## 📸 5. Lab Evidence & Screenshots

Screenshots will be added from our **own EVE-NG and FortiGate implementation** as each phase is completed.

<!-- SCREENSHOT PLACEHOLDERS
     Save your screenshots using the suggested paths below.
     Uncomment the matching Markdown image line after adding each screenshot.
-->

### 🗺️ Network Topology
<!-- ![Completed EVE-NG topology](screenshots/topology/eve-ng-topology.png) -->

### ⚙️ Interfaces & Basic Configuration
<!-- ![FortiGate interface configuration](screenshots/interfaces/fortigate-interfaces.png) -->

### 🚦 Firewall Policies
<!-- ![Firewall policy configuration](screenshots/policies/firewall-policies.png) -->

### 👤 User Authentication
<!-- ![User and authentication configuration](screenshots/authentication/user-authentication.png) -->

### 🛡️ Security Profiles
<!-- ![Security profile configuration](screenshots/security-profiles/security-profiles.png) -->

### 🔐 IPsec VPN
<!-- ![IPsec VPN tunnel status](screenshots/vpn/ipsec-vpn-status.png) -->

### 🔎 Firewall Logs
<!-- ![FortiGate traffic logs](screenshots/logs/firewall-traffic-logs.png) -->

### 🧪 Testing & Validation
<!-- ![Network and security test results](screenshots/testing/test-results.png) -->

---

## 📊 6. Test Results

The table below is a tracking area. Results will be changed only after the corresponding tests are performed.

| Test | Expected Result | Status |
|---|---|---|
| LAN connectivity | Local endpoint reaches its gateway | Not tested |
| Routing | Correct route to the remote network | Not tested |
| Permitted traffic | Allowed by the intended policy | Not tested |
| Denied traffic | Blocked by the intended policy | Not tested |
| Authentication | Access follows configured authentication | Not tested |
| Security Profile 1 | Result verified and documented | Not tested |
| Security Profile 2 | Result verified and documented | Not tested |
| IPsec VPN | Tunnel establishes successfully | Not tested |
| Inter-branch connectivity | Approved traffic crosses the VPN | Not tested |
| Log review | Relevant test activity is recorded and reviewed | Not tested |

---

## 🗂️ 7. Repository Structure

```text
FortiGate-Secure-Branch-Network/
│
├── README.md
├── docs/
│   ├── network-topology.md
│   ├── ip-addressing-plan.md
│   ├── security-design.md
│   └── testing-and-validation.md
│
├── topology/
│
├── configurations/
│   ├── fortigate-1/
│   └── fortigate-2/
│
├── security-analysis/
│   ├── firewall-policy-analysis.md
│   ├── security-profile-testing.md
│   ├── log-analysis.md
│   └── investigation-case-001.md
│
├── screenshots/
│   ├── topology/
│   ├── interfaces/
│   ├── policies/
│   ├── authentication/
│   ├── security-profiles/
│   ├── vpn/
│   ├── logs/
│   └── testing/
│
└── tests/
    └── test-results.md
```

---

## 🔐 8. Security & Lab Disclaimer

- This project is for educational purposes and is performed in a controlled virtual lab.
- Security testing is limited to systems and traffic inside the lab.
- No real organization or production network is targeted.
- Configuration files and screenshots must be reviewed and sanitized before publication.
- Passwords, VPN pre-shared keys, tokens, private keys, and other secrets must **never** be committed to this repository.

---

## 👨‍💻 Author

**Yusuf Yasser**  
Blue Team | Incident Response | Security Operations

---

<p align="center">
  <strong>Learn • Configure • Validate • Investigate</strong>
  <br />
  <sub>Building practical network security skills, one lab at a time.</sub>
</p>
