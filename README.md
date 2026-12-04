<div align="center">

<img src="screenshots/overview.svg" alt="FortiGate Blue Team lab overview: topology, traffic review and Web Filter validation" width="100%">

# FortiGate Secure Network Lab | Blue Team & SOC-Oriented Analysis

**A hands-on FortiGate and EVE-NG lab focused on network security controls, firewall traffic analysis, and evidence-based Blue Team investigation.**

Firewall policy review · Forward Traffic triage · Web Filter validation · Network troubleshooting

![FortiOS 7.0.12](https://img.shields.io/badge/FortiOS-7.0.12-red?style=for-the-badge)
![Virtual lab](https://img.shields.io/badge/Lab-EVE--NG-blue?style=for-the-badge)
![Blue Team and SOC focus](https://img.shields.io/badge/Focus-Blue%20Team%20%7C%20SOC-17365D?style=for-the-badge)
![Evidence based](https://img.shields.io/badge/Approach-Evidence%20Based-159D83?style=for-the-badge)

[Lab](#lab-environment) · [Topology](#network-topology) · [**Blue Team & SOC Work**](#blue-team--soc-oriented-work) · [Evidence](#evidence--validation-summary) · [Limitations](#important-limitations) · [Author](#author)

</div>

---

## Project Overview

This project is a practical network-security lab built with **FortiGate virtual firewalls and EVE-NG**. It combines firewall and network configuration with a Blue Team workflow: review the traffic handled by the firewall, understand its recorded allow/deny decisions, validate selected controls, and document what the evidence actually proves.

| 🛡️ **3** | 🐧 **4** | 🔖 **7.0.12** | 🔍 **5** |
| :---: | :---: | :---: | :---: |
| FortiGate appliances | Linux endpoints | FortiOS build 0523 | Documented Blue Team / SOC activities |

> [!NOTE]
> **Project focus:** configure, validate, investigate, and document. This is a SOC-oriented learning lab, not a production deployment or a complete SOC/SIEM platform.

## Lab Environment

| Component                  | Captured environment                                                                             |
| -------------------------- | ------------------------------------------------------------------------------------------------ |
| Virtual lab                | EVE-NG                                                                                           |
| Firewall appliances        | 3 FortiGate virtual appliances                                                                   |
| Endpoints                  | 4 Linux nodes                                                                                    |
| FortiOS                    | 7.0.12 build 0523, as shown in the captured dashboard                                            |
| Network configuration      | Interfaces, routing, firewall policies, NAT, and logging                                         |
| Security controls reviewed | Static URL filtering, IPS profile, and Antivirus profile                                         |
| Blue Team activities       | Forward Traffic review, policy-decision analysis, control validation, and evidence documentation |

<p align="center">
  <img src="screenshots/system/dashboard-system-information.jpg" alt="Original FortiGate dashboard showing FortiOS 7.0.12 build 0523, license status and FortiGate Cloud as Not Supported" width="900">
  <br>
  <sub><i>Original dashboard capture. The serial number is masked. FortiOS 7.0.12 build 0523 is visible.</i></sub>
</p>

## Network Topology

The topology below is an original capture from the EVE-NG lab. It shows the three FortiGate nodes and four Linux endpoints used in the documented environment.

<p align="center">
  <img src="screenshots/topology/eve-ng-topology.jpg" alt="Original EVE-NG topology screenshot showing three FortiGate appliances and four Linux endpoints" width="900">
  <br>
  <sub><i>Original EVE-NG topology capture.</i></sub>
</p>

## Blue Team & SOC-Oriented Work

This project emphasizes practical activities that support network-security operations: reviewing firewall events, understanding policy decisions, validating a preventive control, and documenting findings with evidence.

<p align="center">
  <img src="screenshots/blue-team-workflow.svg" alt="Blue Team workflow: Review, Triage, Correlate, Validate, Document" width="100%">
</p>

### 1. Forward Traffic Log Triage

I reviewed FortiGate Forward Traffic entries to understand how the firewall recorded network activity and which decisions were applied.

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

**How I read each log entry:**

| Log field | Question I ask | Seen in this capture |
| --------- | -------------- | -------------------- |
| Source / Device | Which host and segment produced the traffic? | `192.168.60.2`, device `slax` |
| Destination | Where was it going? | Google-related domains over HTTPS; `192.168.8.2` for DNS |
| Application / Service | Is this service expected from this host? | `HTTPS` and `DNS` |
| Result | Was it allowed or denied? | `Deny: policy violation` for HTTPS; allowed for DNS |
| Policy ID | Which rule made the decision? | `to port4 (3)` |
| Bytes | Did data actually move? | DNS entries show `134 B / 930 B` and `100 B / 250 B` |

> [!IMPORTANT]
> **Analyst interpretation:** the captured HTTPS sessions were denied by firewall policy, while the displayed DNS requests were allowed. A policy-deny result does **not** prove that a destination is malicious, and it is not evidence of an IPS signature match. The review is based on the source, destination, service, action, and policy information visible in the logs.

### 2. Local Web Filter Validation

The profile named `forbidden` contains enabled static URL-filter entries for `www.youtube.com`, `www.bing.com`, and `fast.com`, with the action set to **Block**.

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

### 3. Firewall Policy, Interfaces & Routing Review

I reviewed the firewall policy table, interface addressing, and routing entries to understand the network context behind reachability and the traffic decisions recorded by the firewall.

<p align="center">
  <img src="screenshots/policies/firewall-policy-table.jpg" alt="Original FortiGate firewall policy table showing accept policies with attached security profiles and logging settings" width="900">
  <br>
  <sub><i>Policy table: ACCEPT policies with Antivirus, Web Filter, IPS and SSL inspection profiles attached. Logging for <code>to port4</code> is set to All.</i></sub>
</p>

The captured interface view includes `To_Linux2 (port2)` at `192.168.60.1/24`, `TO_LINUX3 (port3)` at `192.168.52.1/24`, `port1` at `192.168.8.130/24`, and `port4` at `192.168.8.132/24`.

<p align="center">
  <img src="screenshots/network/interfaces.jpg" alt="Original FortiGate interface list showing port1 to port4 addressing" width="900">
  <br>
  <sub><i>Interface addressing.</i></sub>
</p>

The routing view shows default routes via `192.168.8.2` on port1 and port4, plus routes for `192.168.4.0/24` and `192.168.6.0/24` through `from1To1`.

<p align="center">
  <img src="screenshots/network/routing-table-cli.jpg" alt="Original FortiGate CLI output of the routing table database" width="900">
  <br>
  <sub><i>Routing table from the FortiGate CLI.</i></sub>
</p>

These are configuration and routing observations. They are not presented as proof that every network path or service was tested.

### 4. IPS & Antivirus Profile Review

The lab includes IPS sensor and Antivirus profile configuration. These are **configuration observations only**; they are not proof of successful detection or malware blocking.

The captured IPS sensor shows the Server signature action set to **Block**, while packet logging is disabled. No IPS event is shown in the available evidence. The Antivirus profile was also reviewed, but no successful Antivirus test is claimed.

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

### 5. Connectivity Testing

The captured Linux ping tests show replies from `192.168.52.2` and `192.168.6.2`. These results demonstrate reachability for the displayed tests at capture time, not availability for every service or network segment.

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

## Evidence & Validation Summary

<p align="center">
  <img src="screenshots/evidence-vs-claims.svg" alt="What this lab proves and what it does not claim" width="100%">
</p>

| Area                             | Evidence status                    | Supported conclusion                                                   |
| -------------------------------- | ---------------------------------- | ---------------------------------------------------------------------- |
| EVE-NG topology                  | ✅ Original screenshot captured       | 3 FortiGate nodes and 4 Linux endpoints are shown                      |
| FortiOS version                  | ✅ Dashboard screenshot captured      | FortiOS 7.0.12 build 0523 appeared on the captured appliance           |
| Interfaces, routes, and policies | ✅ Configuration screenshots reviewed | Displayed network settings were reviewed                               |
| Forward Traffic                  | ✅ Allow/deny log entries captured    | Recorded firewall policy outcomes were reviewed                        |
| Static Web Filter                | ✅ Blocked-request screenshot         | The tested URL was blocked by the local static URL filter              |
| IPS                              | ⚠️ Sensor configuration only          | No successful IPS detection is claimed                                 |
| Antivirus                        | ⚠️ Profile configuration only         | No successful Antivirus test is claimed                                |
| Linux connectivity               | ✅ Ping replies captured              | Replies were received from the two displayed destinations              |
| SIEM / Wazuh                     | ❌ No integration evidence            | No SIEM ingestion, automated alerting, or Wazuh integration is claimed |

## Important Limitations

> [!WARNING]
> Stating limits openly is part of the Blue Team approach: a finding is only as strong as the evidence behind it.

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

<div align="center">

**Yusuf Yasser**
Blue Team | Incident Response | Security Operations

**Configure · Validate · Investigate · Document**

</div>
