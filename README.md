# FortiGate 7.6 – Secure Branch Network Deployment & Security Analysis

A practical network security lab built using FortiGate 7.6 and EVE-NG to implement firewall security, secure branch connectivity, access control, traffic inspection, and security analysis.

---

## Project Overview

This project simulates a secure enterprise network consisting of two branches connected through a WAN network.

Each branch is protected by a FortiGate firewall responsible for controlling network access, enforcing security policies, inspecting traffic, and securing communication between the two branches.

The project focuses on practical FortiGate administration, network security implementation, security testing, log analysis, and troubleshooting.

The lab is designed to demonstrate how firewall technologies can be applied to protect enterprise networks and support security investigation and monitoring activities.

---

## Objectives

- Deploy two FortiGate firewalls in a simulated enterprise network.
- Configure network interfaces and IP addressing.
- Implement firewall policies and access control.
- Configure routing between network segments.
- Implement user authentication.
- Apply and test security profiles.
- Establish a Site-to-Site IPsec VPN.
- Analyze firewall logs and security events.
- Perform security validation and troubleshooting.
- Document the configuration and testing results.

---

## Lab Environment

| Component | Description |
|---|---|
| Firewall | 2 FortiGate virtual firewalls |
| Network Emulator | EVE-NG |
| End Devices | 2 virtual PCs |
| WAN | Simulated WAN network |
| VPN | Site-to-Site IPsec VPN |
| Security Features | Firewall policies, authentication, security profiles, logging |

---

## Network Architecture

The lab represents a company with two branches:

- Head Office
- Branch Office

Each branch has its own local network protected by a FortiGate firewall.

The two branches communicate through a WAN connection, with a Site-to-Site IPsec VPN used to secure traffic between the internal networks.

### Network Topology

<!-- INSERT NETWORK TOPOLOGY IMAGE HERE -->

![Network Topology](screenshots/topology/topology-placeholder.png)

*Network topology will be added after lab deployment.*

---

## IP Addressing Plan

| Device | Interface | IP Address |
|---|---|---|
| FortiGate 1 | LAN | 192.168.10.1/24 |
| FortiGate 1 | WAN | TBD |
| FortiGate 2 | LAN | 192.168.20.1/24 |
| FortiGate 2 | WAN | TBD |
| PC-1 | LAN | 192.168.10.10/24 |
| PC-2 | LAN | 192.168.20.10/24 |

*WAN addressing will be finalized according to the implemented topology.*

---

## Project Implementation

### Phase 1 – Lab Deployment

- Build the network topology in EVE-NG.
- Deploy two FortiGate virtual firewalls.
- Add end devices.
- Establish the WAN connectivity.

<!-- INSERT EVE-NG TOPOLOGY SCREENSHOT HERE -->

### Phase 2 – Basic FortiGate Configuration

- Configure administrator accounts.
- Configure device hostnames.
- Configure network interfaces.
- Assign IP addresses.
- Verify interface status.

<!-- INSERT INTERFACE CONFIGURATION SCREENSHOTS HERE -->

### Phase 3 – Routing and Firewall Policies

- Configure routing between network segments.
- Create firewall policies.
- Control allowed and blocked traffic.
- Apply access control rules.
- Validate firewall policy behavior.

<!-- INSERT FIREWALL POLICY SCREENSHOTS HERE -->

### Phase 4 – User Authentication

- Create local user accounts.
- Configure user groups.
- Apply authentication requirements.
- Validate user access.

<!-- INSERT AUTHENTICATION SCREENSHOTS HERE -->

### Phase 5 – Security Profiles

Implement and test two security profiles to enhance network protection.

The selected profiles will be documented according to their configuration, purpose, testing results, and observed behavior.

<!-- INSERT SECURITY PROFILE SCREENSHOTS HERE -->

### Phase 6 – Site-to-Site IPsec VPN

Configure a Site-to-Site IPsec VPN to secure communication between the Head Office and Branch Office.

The implementation includes:

- IPsec Phase 1 configuration.
- IPsec Phase 2 configuration.
- VPN-related routing.
- Firewall policies.
- VPN connectivity testing.

<!-- INSERT VPN CONFIGURATION AND STATUS SCREENSHOTS HERE -->

### Phase 7 – Advanced Features (Optional)

Additional features may be implemented depending on available resources and lab requirements.

- SD-WAN
- High Availability (HA)

<!-- INSERT OPTIONAL FEATURES SCREENSHOTS HERE -->

### Phase 8 – Testing and Validation

Perform tests to validate the implemented security configurations.

Testing may include:

- Network connectivity testing.
- Firewall policy validation.
- Allowed and blocked traffic testing.
- Authentication testing.
- Security profile validation.
- VPN connectivity testing.
- Firewall log analysis.

<!-- INSERT TESTING SCREENSHOTS HERE -->

---

## Security Analysis

This project focuses on more than basic firewall configuration.

The implemented security features are evaluated through practical testing and log analysis.

### Access Control

Firewall policies are used to control traffic between network interfaces and network segments.

Testing is performed to verify permitted and denied traffic according to the configured rules.

### Threat Prevention

Security profiles are applied to inspect network traffic and provide protection against supported threats.

Their behavior and testing results will be documented.

### Secure Communication

The Site-to-Site IPsec VPN protects communication between the two branches through an encrypted tunnel.

### Security Logging

Firewall logs are reviewed to understand traffic behavior, identify denied connections, and analyze recorded security-related events.

### Troubleshooting

Connectivity and security issues are investigated through configuration review, routing checks, firewall policies, and log analysis.

---

## Security Testing Results

| Test | Expected Result | Status |
|---|---|---|
| LAN Interface Connectivity | Successful connectivity | Pending |
| Routing Verification | Correct routing | Pending |
| Allowed Traffic | Traffic permitted | Pending |
| Blocked Traffic | Traffic denied | Pending |
| Authentication | Access based on configured authentication | Pending |
| Security Profiles | Verified according to test results | Pending |
| IPsec VPN | Tunnel established | Pending |
| Inter-Branch Connectivity | Successful communication through VPN | Pending |
| Log Analysis | Relevant logs reviewed | Pending |

*Test results will be updated after implementation.*

---

## Security Operations Relevance

The lab provides practical exposure to activities related to network security and security operations.

- Reviewing firewall traffic logs.
- Investigating denied connections.
- Understanding traffic flows.
- Validating security controls.
- Analyzing firewall policy behavior.
- Troubleshooting connectivity and security issues.
- Reviewing security profile results.
- Understanding the role of firewalls in network defense.

These activities provide a foundation for understanding how network security controls contribute to threat detection, investigation, and incident response workflows.

---

## Documentation

Project documentation will include:

- Network topology.
- IP addressing plan.
- FortiGate configurations.
- Firewall policies.
- Security profile configurations.
- VPN configuration.
- Testing results.
- Security analysis.
- Troubleshooting notes.

---

## Tools

- FortiGate / FortiOS 7.6
- EVE-NG
- VPCS
- Network Security Concepts
- IPsec VPN

---

## Disclaimer

This project is implemented in a controlled virtual lab environment for educational purposes.

All security testing is performed within the simulated lab environment.

---

## Author

Yusuf Yasser

Blue Team | Incident Response | Security Operations
