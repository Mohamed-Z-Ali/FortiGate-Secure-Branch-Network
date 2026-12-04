# FortiGate Secure Network Lab | Blue Team & SOC-Oriented Analysis

<p align="center">
  <strong>A hands-on FortiGate and EVE-NG lab focused on network security controls, firewall traffic analysis, and evidence-based Blue Team investigation.</strong><br>
  Firewall policy review · Forward Traffic triage · Web Filter validation · Network troubleshooting
</p>

<p align="center">
  <img alt="FortiOS 7.0.12" src="https://img.shields.io/badge/FortiOS-7.0.12-red?style=for-the-badge">
  <img alt="Virtual lab" src="https://img.shields.io/badge/Lab-EVE--NG-blue?style=for-the-badge">
  <img alt="Blue Team and SOC focus" src="https://img.shields.io/badge/Focus-Blue%20Team%20%7C%20SOC-17365D?style=for-the-badge">
  <img alt="Evidence based" src="https://img.shields.io/badge/Approach-Evidence%20Based-159D83?style=for-the-badge">
</p>

<p align="center">
  <img src="screenshots/overview.svg" alt="FortiGate Blue Team lab overview: topology, traffic review, and Web Filter validation" width="100%">
</p>

## Project Overview

This project is a practical network-security lab built with **FortiGate virtual firewalls and EVE-NG**. It combines firewall and network configuration with a Blue Team workflow: review the traffic handled by the firewall, understand its recorded allow/deny decisions, validate selected controls, and document what the evidence actually proves.

The captured topology contains **three FortiGate appliances and four Linux endpoints**. The FortiGate dashboard shows **FortiOS 7.0.12 build 0523**.

> **Project focus:** configure, validate, investigate, and document. This is a SOC-oriented learning lab, not a production deployment or a complete SOC/SIEM platform.

## Lab Environment

| Component | Captured environment |
|---|---|
| Virtual lab | EVE-NG |
| Firewall appliances | 3 FortiGate virtual appliances |
| Endpoints | 4 Linux nodes |
| FortiOS | 7.0.12 build 0523, as shown in the captured dashboard |
| Network configuration | Interfaces, routing, firewall policies, NAT, and logging |
| Security controls reviewed | Static URL filtering, IPS profile, and Antivirus profile |
| Blue Team activities | Forward Traffic review, policy-decision analysis, control validation, and evidence documentation |

## Network Topology

The topology below is an original capture from the EVE-NG lab. It shows the three FortiGate nodes and four Linux endpoints used in the documented environment.

<p align="center">
  <img src="screenshots/topology/eve-ng-topology.jpg" alt="Original EVE-NG topology screenshot showing three FortiGate appliances and four Linux endpoints" width="100%">
</p>

## Blue Team & SOC-Oriented Work

This project emphasizes practical activities that support network-security operations: reviewing firewall events, understanding policy decisions, validating a preventive control, and documenting findings with evidence.

### 1. Forward Traffic Log Triage

I reviewed FortiGate Forward Traffic entries to understand how the firewall recorded network activity and which decisions were applied.

| Observed traffic | Source | Destination / service | Recorded result |
|---|---|---|---|
| Outbound web sessions | `192.168.60.2` | Multiple Google-related destinations over HTTPS | `Deny: policy violation` |
| DNS requests | `192.168.60.2` | `192.168.8.2` over DNS | Allowed; byte counters shown on captured entries |

<p align="center">
  <img src="screenshots/logs/traffic-analysis-summary.svg" alt="Visual summary of denied HTTPS and allowed DNS policy decisions" width="100%">
</p>

The graphic above is an authored summary, **not a raw FortiGate screenshot**. The original Forward Traffic capture is shown below.

<p align="center">
  <img src="screenshots/logs/forward-traffic-logs.jpg" alt="Original FortiGate Forward Traffic log capture showing denied HTTPS sessions and permitted DNS requests" width="100%">
</p>

**Analyst interpretation:** the captured HTTPS sessions were denied by firewall policy, while the displayed DNS requests were allowed. A policy-deny result does **not** prove that a destination is malicious, and it is not evidence of an IPS signature match. The review is based on the source, destination, service, action, and policy information visible in the logs.

### 2. Local Web Filter Validation

The profile named `forbidden` contains enabled static URL-filter entries for `www.youtube.com`, `www.bing.com`, and `fast.com`, with the action set to **Block**.

A controlled request to `http://www.bing.com/` was blocked. The result page identifies the source as `Local URLfilter Block`.

<p align="center">
  <img src="screenshots/security/web-filter-blocked-result.jpg" alt="Original browser evidence showing a Bing request blocked by the local URL filter" width="100%">
</p>

This validates the tested **local static URL-filter rule**. It should not be described as FortiGuard category-based filtering.

### 3. Firewall Policy, Interfaces & Routing Review

I reviewed the firewall policy table, interface addressing, and routing entries to understand the network context behind reachability and the traffic decisions recorded by the firewall.

The captured interface view includes `To_Linux2 (port2)` at `192.168.60.1/24`, `TO_LINUX3 (port3)` at `192.168.52.1/24`, `port1` at `192.168.8.130/24`, and `port4` at `192.168.8.132/24`. The routing view shows default routes via `192.168.8.2` on port1 and port4, plus routes for `192.168.4.0/24` and `192.168.6.0/24` through `from1To1`.

These are configuration and routing observations. They are not presented as proof that every network path or service was tested.

### 4. IPS & Antivirus Profile Review

The lab includes IPS sensor and Antivirus profile configuration. These are **configuration observations only**; they are not proof of successful detection or malware blocking.

The captured IPS sensor shows the Server signature action set to **Block**, while packet logging is disabled. No IPS event is shown in the available evidence. The Antivirus profile was also reviewed, but no successful Antivirus test is claimed.

### 5. Connectivity Testing

The captured Linux ping tests show replies from `192.168.52.2` and `192.168.6.2`. These results demonstrate reachability for the displayed tests at capture time, not availability for every service or network segment.

## Evidence & Validation Summary

| Area | Evidence status | Supported conclusion |
|---|---|---|
| EVE-NG topology | Original screenshot captured | 3 FortiGate nodes and 4 Linux endpoints are shown |
| FortiOS version | Dashboard screenshot captured | FortiOS 7.0.12 build 0523 appeared on the captured appliance |
| Interfaces, routes, and policies | Configuration screenshots reviewed | Displayed network settings were reviewed |
| Forward Traffic | Allow/deny log entries captured | Recorded firewall policy outcomes were reviewed |
| Static Web Filter | Blocked-request screenshot | The tested URL was blocked by the local static URL filter |
| IPS | Sensor configuration only | No successful IPS detection is claimed |
| Antivirus | Profile configuration only | No successful Antivirus test is claimed |
| Linux connectivity | Ping replies captured | Replies were received from the two displayed destinations |
| SIEM / Wazuh | No integration evidence | No SIEM ingestion, automated alerting, or Wazuh integration is claimed |

## Important Limitations

- The captured dashboard reports **FortiGuard servers unavailable** and FortiGate Cloud as **Not Supported**. The project does not claim working FortiGuard-backed inspection or FortiGate Cloud operation.
- IPS and Antivirus views show settings only. They do not demonstrate an IPS signature hit or successful malware detection/blocking.
- The available authentication capture shows a login challenge, not a successful authenticated session.
- An older IPsec screenshot used DES/MD5 and Aggressive Mode. It was intentionally excluded from the public evidence gallery and is not claimed as a validated VPN implementation.
- HA screenshots were excluded because their relationship to the documented topology was not established.
- No Wazuh, SIEM, automated alerting, or complete SOC integration is claimed.

## Blue Team Workflow Demonstrated

1. **Review** the Forward Traffic records.
2. **Triage** source, destination, service, action, and policy context.
3. **Correlate** traffic decisions with firewall policy and routing configuration.
4. **Validate** a selected control through a controlled test request.
5. **Document** the observed evidence, result, and limitations without overstating the outcome.

## Author

**Yusuf Yasser**  
Blue Team | Incident Response | Security Operations

<p align="center"><strong>Configure · Validate · Investigate · Document</strong></p>
