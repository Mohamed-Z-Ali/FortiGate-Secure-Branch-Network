<div align="center">

<img src="screenshots/overview.svg" alt="FortiGate Secure Branch Network: what we built, secured and investigated" width="100%">

# FortiGate Secure Branch Network

**A two-branch secure network built on FortiGate firewalls and EVE-NG, with IPsec VPN, High Availability, security profiles, and hands-on firewall log investigation.**

![FortiOS 7.0.12](https://img.shields.io/badge/FortiOS-7.0.12-red?style=for-the-badge)
![Virtual lab](https://img.shields.io/badge/Lab-EVE--NG-blue?style=for-the-badge)
![IPsec VPN](https://img.shields.io/badge/IPsec-Site--to--Site-17365D?style=for-the-badge)
![High Availability](https://img.shields.io/badge/HA-Active--Passive-5B6EE1?style=for-the-badge)
![Log analysis](https://img.shields.io/badge/Firewall-Log%20Analysis-159D83?style=for-the-badge)

[Overview](#project-overview) · [Skills](#skills-demonstrated) · [Topology](#network-topology) · [**Blue Team & SOC Work**](#blue-team--soc-work-we-performed) · [Engineering](#network--platform-engineering) · [Evidence](#evidence--validation-summary) · [Scope](#scope--transparency)

</div>

---

## Project Overview

We designed and configured a small enterprise-style network in **EVE-NG** using **FortiGate virtual firewalls**: two branch networks connected through an **IPsec VPN**, a **High Availability** firewall cluster, firewall policies with **NAT**, and **Web Filter, IPS and Antivirus** security profiles.

We then used the lab the way a security team would. We reviewed the firewall's traffic logs, interpreted its allow/deny decisions, tested a preventive control, checked our own configuration for weaknesses, and documented what the evidence proves.

| 🛡️ **3** | 🐧 **4** | 🌐 **2** | 🔁 **1** |
| :---: | :---: | :---: | :---: |
| FortiGate appliances | Linux endpoints | Branch networks linked by IPsec | HA cluster (Active-Passive) |

> [!TIP]
> **For recruiters and hiring managers:** the section [Blue Team & SOC Work We Performed](#blue-team--soc-work-we-performed) shows the investigation and validation work, and [Network & Platform Engineering](#network--platform-engineering) shows the build. Every result is backed by an original screenshot.

## Skills Demonstrated

| Area | What we did | Where to see it |
| ---- | ----------- | --------------- |
| **SOC: log triage** | Reviewed FortiGate Forward Traffic entries, read source, destination, service, action and policy ID, and separated allowed from denied traffic | [Section 1](#1-firewall-log-triage-soc) |
| **Blue Team: control validation** | Configured a Web Filter profile and proved it with a controlled test request | [Section 2](#2-control-validation-blue-team) |
| **Blue Team: configuration review** | Reviewed policies, identity-based access, interfaces and routing on both branches | [Section 3](#3-policy-identity-and-routing-review) |
| **Security profiles** | Configured IPS, Antivirus and SSL inspection profiles and attached them to policies | [Section 4](#4-ips-and-antivirus-profile-review) |
| **Hardening mindset** | Reviewed our own IPsec proposal and flagged legacy settings with a hardening target | [Section 5](#5-ipsec-configuration-review-and-hardening-note) |
| **Network engineering** | Built an IPsec tunnel between branches, an Active-Passive HA cluster, routing and role-based admin profiles | [Engineering](#network--platform-engineering) |
| **Evidence-based reporting** | Documented every finding with its capture and stated its limits | [Evidence](#evidence--validation-summary) |

## Lab Environment

| Component                  | Captured environment                                                                          |
| -------------------------- | --------------------------------------------------------------------------------------------- |
| Virtual lab                | EVE-NG                                                                                        |
| Firewall appliances        | 3 FortiGate virtual appliances                                                                |
| Endpoints                  | 4 Linux nodes                                                                                 |
| FortiOS                    | 7.0.12 build 0523, as shown in the captured dashboard                                         |
| Network configuration      | Interfaces, routing, firewall policies, NAT, logging, IPsec VPN and High Availability         |
| Security controls          | Static URL filtering, IPS profile, Antivirus profile and certificate inspection               |
| Blue Team and SOC activity | Forward Traffic review, policy-decision analysis, control validation, evidence documentation  |

<p align="center">
  <img src="screenshots/system/dashboard-system-information.jpg" alt="Original FortiGate dashboard showing FortiOS 7.0.12 build 0523, license status and FortiGate Cloud as Not Supported" width="900">
  <br>
  <sub><i>Original dashboard capture. The serial number is masked. FortiOS 7.0.12 build 0523 is visible.</i></sub>
</p>

## Network Topology

The topology below is an original capture from the EVE-NG lab. It shows the three FortiGate nodes and four Linux endpoints.

<p align="center">
  <img src="screenshots/topology/eve-ng-topology.jpg" alt="Original EVE-NG topology screenshot showing three FortiGate appliances and four Linux endpoints" width="900">
  <br>
  <sub><i>Original EVE-NG topology capture.</i></sub>
</p>

Addressing seen in the interface captures:

| Network | Interface and address (from the captures) |
| ------- | ------------------------------------------ |
| Branch A LANs | `To_Linux2 (port2)` `192.168.60.1/24` · `TO_LINUX3 (port3)` `192.168.52.1/24` |
| Branch B LANs | `TO_Linux1 (port2)` `192.168.6.1/24` · `TO_Linux5 (port3)` `192.168.4.1/24` |
| Transit / WAN side | `port1` `192.168.8.130/24` and `port4` `192.168.8.132/24` (Branch A) · `port1` `192.168.8.131/24` (Branch B) |

---

## Blue Team & SOC Work We Performed

We reviewed firewall events, interpreted policy decisions, validated a preventive control, reviewed our own configuration for weaknesses, and documented findings with evidence.

<p align="center">
  <img src="screenshots/blue-team-workflow.svg" alt="Our Blue Team and SOC workflow: Review, Triage, Correlate, Validate, Document" width="100%">
</p>

### 1. Firewall Log Triage (SOC)

**What we did:** we reviewed FortiGate Forward Traffic entries to understand how the firewall recorded network activity and which decisions were applied.

| Observed traffic      | Source         | Destination / service                           | Recorded result                                  |
| --------------------- | -------------- | ----------------------------------------------- | ------------------------------------------------ |
| Outbound web sessions | `192.168.60.2` | Multiple Google-related destinations over HTTPS | `Deny: policy violation`                         |
| DNS requests          | `192.168.60.2` | `192.168.8.2` over DNS                          | Allowed; byte counters shown on captured entries |

<p align="center">
  <img src="screenshots/logs/traffic-analysis-summary.svg" alt="Visual summary of denied HTTPS and allowed DNS policy decisions" width="900">
  <br>
  <sub><i>Authored summary graphic. This is <b>not</b> a raw FortiGate screenshot.</i></sub>
</p>

The original Forward Traffic capture:

<p align="center">
  <img src="screenshots/logs/forward-traffic-logs.jpg" alt="Original FortiGate Forward Traffic log capture showing denied HTTPS sessions and permitted DNS requests" width="900">
  <br>
  <sub><i>Original FortiGate Forward Traffic capture.</i></sub>
</p>

**How we read each log entry:**

| Log field | Question we ask | Seen in this capture |
| --------- | --------------- | -------------------- |
| Source / Device | Which host and segment produced the traffic? | `192.168.60.2`, device `slax` |
| Destination | Where was it going? | Google-related domains over HTTPS; `192.168.8.2` for DNS |
| Application / Service | Is this service expected from this host? | `HTTPS` and `DNS` |
| Result | Was it allowed or denied? | `Deny: policy violation` for HTTPS; allowed for DNS |
| Policy ID | Which rule made the decision? | `to port4 (3)` |
| Bytes | Did data actually move? | DNS entries show `134 B / 930 B` and `100 B / 250 B` |

> [!IMPORTANT]
> **Analyst interpretation:** the captured HTTPS sessions were denied by firewall policy, while the displayed DNS requests were allowed. A policy-deny result does **not** prove that a destination is malicious, and it is not evidence of an IPS signature match. The review is based on the source, destination, service, action, and policy information visible in the logs.

### 2. Control Validation (Blue Team)

**What we did:** we configured a Web Filter profile named `forbidden` with enabled static URL-filter entries for `www.youtube.com`, `www.bing.com`, and `fast.com`, all set to **Block**, and then tested it.

<p align="center">
  <img src="screenshots/security/web-filter-profile.jpg" alt="Original FortiGate Web Filter profile named forbidden with static URL filter entries for youtube, bing and fast.com set to Block" width="900">
  <br>
  <sub><i>Control under test: the <code>forbidden</code> Web Filter profile.</i></sub>
</p>

A controlled request to `http://www.bing.com/` was blocked. The result page identifies the source as `Local URLfilter Block`.

<p align="center">
  <img src="screenshots/security/web-filter-blocked-result.jpg" alt="Original browser evidence showing a Bing request blocked by the local URL filter" width="900">
  <br>
  <sub><i>Test result: the request to <code>www.bing.com</code> was blocked. URL Source: Local URLfilter Block.</i></sub>
</p>

This validates the tested **local static URL-filter rule**. It should not be described as FortiGuard category-based filtering.

### 3. Policy, Identity and Routing Review

**What we did:** we reviewed the firewall policy tables on both branches, the identity-based access setup, interface addressing and routing, to understand the context behind reachability and the decisions recorded in the logs.

**Branch A policies.** ACCEPT policies with Antivirus, Web Filter, IPS and certificate-inspection profiles attached. Logging for `to port4` is set to All.

<p align="center">
  <img src="screenshots/policies/firewall-policy-table-branch-a.jpg" alt="Original FortiGate policy table for Branch A showing accept policies with attached security profiles and logging settings" width="900">
  <br>
  <sub><i>Branch A policy table.</i></sub>
</p>

**Branch B policies.** Policies for the local networks and for traffic to and from the other branch through the VPN interface `from2to1`.

<p align="center">
  <img src="screenshots/policies/firewall-policy-table-branch-b.jpg" alt="Original FortiGate policy table for Branch B showing local and VPN policies with security profiles" width="900">
  <br>
  <sub><i>Branch B policy table.</i></sub>
</p>

**Identity-based access.** Policy sources reference `team4`, and an unauthenticated client is challenged by the firewall's authentication portal. The capture shows the login challenge, not a completed login.

<p align="center">
  <img src="screenshots/identity/firewall-authentication-portal.jpg" alt="Original FortiGate Firewall Authentication Required page shown to a Linux client" width="900">
  <br>
  <sub><i>Firewall authentication portal: "Authentication Required".</i></sub>
</p>

**Interfaces and routing.** Branch A interfaces include `To_Linux2 (port2)` at `192.168.60.1/24`, `TO_LINUX3 (port3)` at `192.168.52.1/24`, `port1` at `192.168.8.130/24`, and `port4` at `192.168.8.132/24`.

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="screenshots/network/interfaces-branch-a.jpg" alt="Original FortiGate interface list for Branch A" width="100%">
      <br><sub><i>Branch A interfaces</i></sub>
    </td>
    <td align="center" width="50%">
      <img src="screenshots/network/interfaces-branch-b.jpg" alt="Original FortiGate interface list for Branch B" width="100%">
      <br><sub><i>Branch B interfaces</i></sub>
    </td>
  </tr>
</table>

The routing view shows default routes via `192.168.8.2` on port1 and port4, plus routes for `192.168.4.0/24` and `192.168.6.0/24` through the `from1To1` tunnel.

<p align="center">
  <img src="screenshots/network/routing-table-cli.jpg" alt="Original FortiGate CLI output of the routing table database" width="900">
  <br>
  <sub><i>Routing table from the FortiGate CLI.</i></sub>
</p>

These are configuration and routing observations. They are not presented as proof that every network path or service was tested.

### 4. IPS and Antivirus Profile Review

**What we did:** we configured an IPS sensor and an Antivirus profile and attached them to the firewall policies. These are **configuration observations only**; they are not proof of successful detection or malware blocking.

The captured IPS sensor shows the Server signature action set to **Block**, while packet logging is disabled. No IPS event is shown in the available evidence. The Antivirus profile scans HTTP, SMTP, POP3, IMAP and FTP in the capture, and no successful Antivirus test is claimed.

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="screenshots/security/ips-sensor.jpg" alt="Original FortiGate IPS sensor configuration" width="100%">
      <br><sub><i>IPS sensor <code>forbidden2</code> (configuration only)</i></sub>
    </td>
    <td align="center" width="50%">
      <img src="screenshots/security/antivirus-profile.jpg" alt="Original FortiGate Antivirus profile configuration" width="100%">
      <br><sub><i>Antivirus profile <code>anti</code> (configuration only)</i></sub>
    </td>
  </tr>
</table>

### 5. IPsec Configuration Review and Hardening Note

**What we did:** we reviewed the Phase 1 settings of our own `from1To1` tunnel the way a Blue Team reviews any VPN: by checking the cryptographic proposal.

<p align="center">
  <img src="screenshots/vpn/ipsec-phase1-review.jpg" alt="Original FortiGate IPsec Phase 1 configuration for the from1To1 tunnel" width="900">
  <br>
  <sub><i>IPsec Phase 1 for <code>from1To1</code>: pre-shared key, IKE version 1, Aggressive mode, DES / MD5.</i></sub>
</p>

> [!WARNING]
> **Finding:** the captured Phase 1 uses legacy settings (DES encryption, MD5 authentication, IKEv1 Aggressive mode). They are acceptable only for a lab. **Recommended hardening:** AES-256 with SHA-256 or stronger, Diffie-Hellman group 14 or higher, and IKEv2 or Main mode. This note is a recommendation. It is not a claim that the hardened configuration was deployed.

### 6. Connectivity Testing

The captured Linux ping tests show replies from `192.168.52.2` and from `192.168.6.2`, an address inside the `192.168.6.0/24` network that the routing table sends through `from1To1`. These results demonstrate reachability for the displayed tests at capture time, not availability for every service or network segment.

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="screenshots/connectivity/ping-192.168.52.2.jpg" alt="Original Linux terminal showing ping replies from 192.168.52.2" width="100%">
      <br><sub><i>Ping replies from <code>192.168.52.2</code></i></sub>
    </td>
    <td align="center" width="50%">
      <img src="screenshots/connectivity/ping-192.168.6.2.jpg" alt="Original Linux terminal showing ping replies from 192.168.6.2" width="100%">
      <br><sub><i>Ping replies from <code>192.168.6.2</code></i></sub>
    </td>
  </tr>
</table>

---

## Network & Platform Engineering

### High Availability cluster

**What we did:** we configured a FortiGate **Active-Passive HA cluster** named `training`, with session pickup enabled and the heartbeat on `port4`. The cluster view shows the primary and the secondary member both as **Synchronized**. Serial numbers are masked.

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="screenshots/system/ha-configuration.jpg" alt="Original FortiGate High Availability configuration: Active-Passive, group name training, heartbeat on port4" width="100%">
      <br><sub><i>HA configuration: Active-Passive, priority 200, heartbeat on port4</i></sub>
    </td>
    <td align="center" width="50%">
      <img src="screenshots/system/ha-cluster-status.jpg" alt="Original FortiGate HA cluster status showing primary and secondary members as Synchronized" width="100%">
      <br><sub><i>Cluster status: Primary and Secondary Synchronized</i></sub>
    </td>
  </tr>
</table>

No failover test is claimed.

### Role-based administration

**What we did:** we created a restricted administrator profile named `VIP Guest` that limits most areas, including Firewall, Security Profile, VPN, Log & Report and System, to **Read** access.

<p align="center">
  <img src="screenshots/system/admin-profile.jpg" alt="Original FortiGate admin profile VIP Guest with mostly read-only permissions" width="900">
  <br>
  <sub><i>Administrator profile <code>VIP Guest</code>.</i></sub>
</p>

---

## Evidence & Validation Summary

<p align="center">
  <img src="screenshots/evidence-vs-claims.svg" alt="What this lab proves and what it does not claim" width="100%">
</p>

| Area                             | Evidence status                          | Supported conclusion                                                          |
| -------------------------------- | ---------------------------------------- | ----------------------------------------------------------------------------- |
| EVE-NG topology                  | ✅ Original screenshot captured            | 3 FortiGate nodes and 4 Linux endpoints are shown                             |
| FortiOS version                  | ✅ Dashboard screenshot captured           | FortiOS 7.0.12 build 0523 appeared on the captured appliance                  |
| Interfaces, routes, and policies | ✅ Configuration screenshots captured      | Settings on both branches were reviewed                                       |
| Forward Traffic                  | ✅ Allow/deny log entries captured         | Recorded firewall policy outcomes were reviewed                               |
| Static Web Filter                | ✅ Blocked-request screenshot              | The tested URL was blocked by the local static URL filter                     |
| High Availability                | ✅ Configuration and cluster status        | Primary and secondary shown as Synchronized; no failover test claimed         |
| IPsec VPN                        | ⚠️ Phase 1 configuration captured          | Legacy proposal flagged with a hardening target; no tunnel-status test claimed |
| Identity-based access            | ⚠️ Policy sources and login challenge      | A login challenge is shown, not a successful authenticated session            |
| Role-based administration        | ✅ Admin profile captured                  | A restricted read-oriented profile exists                                     |
| IPS                              | ⚠️ Sensor configuration only               | No successful IPS detection is claimed                                        |
| Antivirus                        | ⚠️ Profile configuration only              | No successful Antivirus test is claimed                                       |
| Linux connectivity               | ✅ Ping replies captured                   | Replies were received from the two displayed destinations                     |
| SIEM / Wazuh                     | ❌ No integration evidence                 | No SIEM ingestion, automated alerting, or Wazuh integration is claimed        |

## Scope & Transparency

> [!NOTE]
> We state limits openly because a finding is only as strong as the evidence behind it.

- This is a SOC-oriented learning lab, not a production deployment or a complete SOC/SIEM platform.
- The captured dashboard reports **FortiGuard servers unavailable** and FortiGate Cloud as **Not Supported**. We do not claim working FortiGuard-backed inspection or FortiGate Cloud operation.
- IPS and Antivirus views show settings only. They do not demonstrate an IPS signature hit or successful malware detection or blocking.
- The authentication capture shows a login challenge, not a successful authenticated session.
- The IPsec Phase 1 shown uses legacy DES/MD5 and Aggressive mode. It is reviewed in [Section 5](#5-ipsec-configuration-review-and-hardening-note) and is not presented as a hardened implementation.
- No Wazuh, SIEM, automated alerting, or complete SOC integration is claimed.

## Author

<div align="center">

**Yusuf Yasser**
Blue Team | Incident Response | Security Operations

**Configure · Validate · Investigate · Document**

</div>
