<div align="center">

<img src="assets/banner.jpg" alt="FortiGate Secure Branch Network: we built, defended and investigated a secure multi-site network" width="100%">

# FortiGate Secure Branch Network

**Two branches. One encrypted tunnel. Layered defenses.**<br>
**Built, secured and investigated by our team on FortiGate firewalls.**

![FortiOS 7.0.12](https://img.shields.io/badge/FortiOS-7.0.12-EE3124?style=for-the-badge)
![EVE-NG lab](https://img.shields.io/badge/Lab-EVE--NG-1F6FEB?style=for-the-badge)
![IPsec VPN](https://img.shields.io/badge/IPsec-Site--to--Site-17365D?style=for-the-badge)
![High Availability](https://img.shields.io/badge/HA-Active--Passive-5B6EE1?style=for-the-badge)
![Blue Team](https://img.shields.io/badge/BLUE%20TEAM-Defense%20in%20depth-1F6FEB?style=for-the-badge)
![SOC](https://img.shields.io/badge/SOC-Log%20investigation-0E8A7D?style=for-the-badge)

[Overview](#overview) · [Skills](#skills) · [Architecture](#architecture) · [**Blue Team**](#blue-team) · [**SOC**](#soc) · [Network build](#network-build) · [Evidence](#evidence) · [Scope](#scope)

</div>

---

<a id="overview"></a>
## Project Overview

We designed, secured and monitored a small enterprise-style network built from **FortiGate virtual firewalls in EVE-NG**: two branch sites joined by an **IPsec VPN**, one branch protected by an **Active-Passive High Availability cluster**, identity-based firewall policies with **NAT**, and **Web Filter, IPS, Antivirus and SSL inspection** profiles.

Then we worked the lab the way a security team works a real network. As the **Blue Team** we configured, hardened and audited the defenses. As the **SOC** we read the firewall's logs, interpreted its allow/deny decisions, tested a control and documented what the evidence proves.

| 🛡️ **3** | 🐧 **4** | 🌐 **2** | 🔁 **1** | 🔐 **1** |
| :---: | :---: | :---: | :---: | :---: |
| FortiGate firewalls | Linux endpoints | Branch networks | HA cluster | IPsec site-to-site tunnel |

### What we did

| 🔵 **Blue Team: we defended the network** | 🟢 **SOC: we investigated the traffic** |
| :--- | :--- |
| Designed identity-based firewall policies with NAT on both branches | Triaged FortiGate Forward Traffic logs: source, destination, service, action and policy ID |
| Attached Web Filter, IPS, Antivirus and SSL inspection profiles to the policies | Separated allowed from denied traffic and tied every decision back to its policy |
| Built an IPsec tunnel with explicit per-direction policies and routed traffic through it | Validated the Web Filter with a controlled test request and captured the block |
| Applied least-privilege administration with a restricted `VIP Guest` profile | Read dashboards and HA status for health, licensing and capacity signals |
| Deployed an Active-Passive HA pair with session pickup | Documented every finding with its evidence and its limits |
| Audited our own configuration and wrote hardening recommendations | Turned log observations into follow-up checks |

### Results at a glance

- ✅ **Block verified:** a browser request to `www.bing.com` was stopped by our Web Filter (`Local URLfilter Block`).
- ✅ **Tunnel verified:** a Linux client in Branch A reached `192.168.6.2` in Branch B across the IPsec tunnel.
- ✅ **Resilience configured:** both HA members report **Synchronized**, with the primary carrying the sessions.
- ✅ **Logs triaged:** HTTPS sessions recorded as `Deny: policy violation`, DNS recorded as allowed, each mapped to policy ID 3.
- ✅ **Own work audited:** four hardening findings identified with recommended fixes.

> [!TIP]
> **For recruiters and hiring managers:** read [Blue Team](#blue-team) for the defensive engineering, [SOC](#soc) for the investigation work, and [Skills](#skills) for the summary. Every result is backed by an original screenshot.

<a id="skills"></a>
## Skills Demonstrated

| Area | What we did | Where to see it |
| :--- | :--- | :--- |
| **Firewall policy and NAT** | Per-direction policies; NAT on internet-bound traffic, disabled on tunnel traffic | [Blue Team 1](#bt-access) |
| **Identity-based access** | Policy sources on the `team4` user group; authentication portal for clients | [Blue Team 1](#bt-access) |
| **Threat prevention (UTM)** | Web Filter, IPS sensor, Antivirus profile and certificate inspection | [Blue Team 2](#bt-inspection) |
| **Secure site connectivity** | IPsec site-to-site VPN, static routes over the tunnel, tested with ping | [Blue Team 3](#bt-vpn) |
| **Access governance (RBAC)** | `VIP Guest` least-privilege profile assigned to a restricted account | [Blue Team 4](#bt-admin) |
| **High availability** | Active-Passive FortiGate cluster, session pickup, heartbeat interface | [Blue Team 5](#bt-ha) |
| **Security review** | Self-audit of our own lab with findings and fixes | [Blue Team 6](#bt-audit) |
| **Log analysis and triage** | Forward Traffic review and policy-decision analysis | [SOC 1](#soc-logs) |
| **Control validation** | Controlled test request with captured evidence | [SOC 3](#soc-validate) |
| **Reporting** | Evidence map and stated scope for every claim | [Evidence](#evidence) |

**Tools and platforms:** FortiOS 7.0.12 (GUI and CLI), EVE-NG, Linux clients, browser-based tests.

**Where this project maps to roles**

| If you are hiring a… | Start here | What it shows |
| :--- | :--- | :--- |
| **SOC Analyst** | [SOC](#soc) | Log triage, policy-decision analysis, control validation, evidence-based reporting |
| **Blue Team / Security Engineer** | [Blue Team](#blue-team) | Layered controls, identity-based access, UTM profiles, least privilege, self-audit |
| **Network Security Engineer** | [Architecture](#architecture) and [Network build](#network-build) | IPsec VPN, HA, dual-uplink routing, NAT, segmentation |

---

<a id="architecture"></a>
## Architecture

<p align="center">
  <img src="assets/architecture.jpg" alt="Lab architecture: Branch A with a standalone FortiGate and dual uplink, Branch B with an Active-Passive HA pair, joined by an IPsec tunnel across the 192.168.8.0/24 transit network" width="100%">
</p>

The diagram is drawn from the lab's own captures. The original EVE-NG topology shows the three FortiGate nodes and four Linux endpoints:

<p align="center">
  <img src="screenshots/topology/eve-ng-topology.jpg" alt="Original EVE-NG topology showing three FortiGate appliances and four Linux endpoints" width="900">
  <br>
  <sub><i>Original EVE-NG topology. Fortinet1 serves Branch A. Fortinet2 and Fortinet3 form the Branch B HA pair, linked on port4.</i></sub>
</p>

| Network | Interface and address (from the captures) |
| :--- | :--- |
| **Branch A** LANs | `To_Linux2 (port2)` `192.168.60.1/24` · `TO_LINUX3 (port3)` `192.168.52.1/24` |
| **Branch A** uplinks | `port1` `192.168.8.130/24` · `port4` `192.168.8.132/24` |
| **Branch B** LANs | `TO_Linux1 (port2)` `192.168.6.1/24` · `TO_Linux5 (port3)` `192.168.4.1/24` |
| **Branch B** uplink | `port1` `192.168.8.131/24` (HA heartbeat on `port4`) |
| **Transit network** | `192.168.8.0/24`, upstream gateway `192.168.8.2` |

---

<a id="blue-team"></a>
## 🔵 Blue Team: How We Defended the Network

![Blue Team](https://img.shields.io/badge/BLUE%20TEAM-What%20we%20configured-1F6FEB?style=flat-square)

We built the defenses in layers, so that no single control carries the whole load. Each layer below is backed by a capture.

<p align="center">
  <img src="assets/defense-in-depth.jpg" alt="Defense in depth: perimeter and routing, access control, traffic inspection, encrypted transport, admin access, resilience and visibility" width="100%">
</p>

<a id="bt-access"></a>
### 1. Access control: identity-based firewall policies

**What we did:** we wrote separate policies for LAN-to-uplink traffic, traffic to and from the other branch, and LAN-to-LAN traffic. Internet-bound policies use **NAT**; tunnel policies (`TOBranch`, `FROMBranch`) keep it **disabled**. Internet-bound policies take their source from the **`team4` user group** together with the branch's LAN address object, and the policies carry Security Profiles and logging.

**Branch A policies.** Accept policies carrying Antivirus (`anti`), Web Filter (`forbidden`), IPS (`forbidden2`) and certificate inspection. Logging on `to port4` is set to **All**.

<p align="center">
  <img src="screenshots/policies/firewall-policy-table-branch-a.jpg" alt="Branch A firewall policy table: to port1, to port4, TOBranch, FROMBranch and internal, with security profiles attached" width="900">
  <br>
  <sub><i>Branch A policy table.</i></sub>
</p>

**Branch B policies.** Local policies plus tunnel policies through the VPN interface `from2to1`. The main policies carry Antivirus (`antivirus1`), Web Filter (`youtube`) and certificate inspection.

<p align="center">
  <img src="screenshots/policies/firewall-policy-table-branch-b.jpg" alt="Branch B firewall policy table: TO_Linux1, TOBranch, FROMBranch and internal, with security profiles attached" width="900">
  <br>
  <sub><i>Branch B policy table.</i></sub>
</p>

**Authentication portal.** Because policy sources reference a user group, a client that has not authenticated is challenged by the firewall. The capture shows that challenge from a Linux client.

<p align="center">
  <img src="screenshots/identity/firewall-authentication-portal.jpg" alt="FortiGate Firewall Authentication Required page shown to a Linux client" width="760">
  <br>
  <sub><i>Firewall authentication portal: "Authentication Required".</i></sub>
</p>

<a id="bt-inspection"></a>
### 2. Traffic inspection: Web Filter, IPS, Antivirus and SSL inspection

**What we did:** we configured four security profiles and attached them to the firewall policies.

| Control | Profile | What it does |
| :--- | :--- | :--- |
| **Web Filter** | `forbidden` | Static URL filter blocks `www.youtube.com`, `www.bing.com` and `fast.com`; invalid URLs are blocked |
| **IPS** | `forbidden2` | Server-target signatures set to **Block**; botnet C&C connections set to **Monitor** |
| **Antivirus** | `anti` | Flow-based scanning in **Block** mode for HTTP, SMTP, POP3, IMAP and FTP, with mobile malware protection |
| **SSL inspection** | `certificate-inspection` | Certificate inspection applied on the policies |

<p align="center">
  <img src="screenshots/security/web-filter-profile.jpg" alt="Web Filter profile named forbidden with static URL filter entries for youtube, bing and fast.com set to Block" width="900">
  <br>
  <sub><i>Web Filter profile <code>forbidden</code>. We test it in <a href="#soc-validate">SOC 3</a>.</i></sub>
</p>

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="screenshots/security/ips-sensor.jpg" alt="IPS sensor forbidden2 with the Server target set to Block and botnet C&C set to Monitor" width="100%">
      <br><sub><i>IPS sensor <code>forbidden2</code></i></sub>
    </td>
    <td align="center" width="50%">
      <img src="screenshots/security/antivirus-profile.jpg" alt="Antivirus profile anti in Block mode, flow-based, scanning HTTP, SMTP, POP3, IMAP and FTP" width="100%">
      <br><sub><i>Antivirus profile <code>anti</code></i></sub>
    </td>
  </tr>
</table>

<a id="bt-vpn"></a>
### 3. Encrypted transport: IPsec site-to-site VPN

**What we did:** we built the tunnel `from1To1` between Branch A (`192.168.8.130`) and Branch B (`192.168.8.131`) and routed Branch B's networks (`192.168.4.0/24`, `192.168.6.0/24`) through it. Traffic in each direction is controlled by its own policy. The Phase 1 configuration is shown below; [Blue Team 6](#bt-audit) covers how we would harden it.

<p align="center">
  <img src="screenshots/vpn/ipsec-phase1-review.jpg" alt="IPsec Phase 1 configuration of the from1To1 tunnel with remote gateway 192.168.8.131 on port1" width="900">
  <br>
  <sub><i>IPsec tunnel <code>from1To1</code>: remote gateway <code>192.168.8.131</code> on <code>port1</code>, pre-shared key.</i></sub>
</p>

**Tested:** from a Linux client in Branch A we pinged a host in Branch B and a host on the other Branch A LAN. Both answered. The reply from `192.168.6.2` came back with TTL 62 (two routed hops), and the only route to that network is the tunnel.

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="screenshots/connectivity/ping-192.168.52.2.jpg" alt="Linux terminal showing ping replies from 192.168.52.2" width="100%">
      <br><sub><i>Linux2 to <code>192.168.52.2</code> (Branch A, LAN to LAN)</i></sub>
    </td>
    <td align="center" width="50%">
      <img src="screenshots/connectivity/ping-192.168.6.2.jpg" alt="Linux terminal showing ping replies from 192.168.6.2 in Branch B" width="100%">
      <br><sub><i>Linux2 to <code>192.168.6.2</code> (Branch B, across the tunnel)</i></sub>
    </td>
  </tr>
</table>

<a id="bt-admin"></a>
### 4. Least-privilege administration

**What we did:** we created an administrator profile named **`VIP Guest`** and assigned it to a restricted account (`ENG`) while the other accounts stay `super_admin`. The profile is **read-only** for Firewall, Security Profile, VPN, System, Log & Report and User & Device, and grants read/write only to Network, FortiView and Security Fabric. Other account names are redacted in the capture.

<p align="center">
  <img src="screenshots/system/admin-profile.jpg" alt="Administrator profile VIP Guest with read-only access to most areas" width="760">
  <br>
  <sub><i>Administrator profile <code>VIP Guest</code>.</i></sub>
</p>

<p align="center">
  <img src="screenshots/system/administrators.png" alt="Administrator list showing the ENG account assigned to the VIP Guest profile while other accounts use super_admin" width="900">
  <br>
  <sub><i>Account <code>ENG</code> uses the <code>VIP Guest</code> profile. Other account names are redacted.</i></sub>
</p>

<a id="bt-ha"></a>
### 5. Resilience: Active-Passive High Availability

**What we did:** we configured a FortiGate **Active-Passive HA cluster** (group `training`) for Branch B, with **session pickup** enabled and the heartbeat on **`port4`**. The primary has priority **200**, the secondary **100**. The cluster view shows both members **Synchronized**, with the primary carrying the sessions. Serial numbers are redacted.

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="screenshots/system/ha-configuration.jpg" alt="HA configuration: Active-Passive, priority 200, group name training, heartbeat on port4" width="100%">
      <br><sub><i>HA configuration</i></sub>
    </td>
    <td align="center" width="50%">
      <img src="screenshots/system/ha-cluster-status.png" alt="HA cluster status with primary and secondary members both Synchronized" width="100%">
      <br><sub><i>Cluster status: Primary and Secondary Synchronized</i></sub>
    </td>
  </tr>
</table>

<a id="bt-audit"></a>
### 6. Self-audit: what we found in our own lab

A Blue Team reviews its own work first. We checked our captures the way we would check a client's, and wrote down what should change before this design leaves the lab.

| # | Finding in our own captures | Why it matters | Recommended fix |
| :-: | :--- | :--- | :--- |
| 1 | IPsec Phase 1 uses **DES / MD5** with **IKEv1 Aggressive mode** and a pre-shared key | Lab-grade proposal; weak by current standards | AES-256 with SHA-256 or stronger, DH group 14 or higher, IKEv2 or Main mode, strong PSK or certificates |
| 2 | **HTTP** admin access is enabled on several interfaces (FortiOS flags it in red) | Management traffic in clear text | Disable HTTP; keep HTTPS and SSH; limit admin access per interface |
| 3 | Admin accounts show **2FA disabled** and no trusted hosts | A stolen password gives full control | Enable 2FA, set trusted hosts, reduce the number of `super_admin` accounts |
| 4 | Dashboard reports **FortiGuard unreachable** and a **"time out of sync"** banner | Stale signatures and unreliable log timestamps | Restore FortiGuard connectivity and licensing; configure NTP |

> [!NOTE]
> These are recommendations from our review. We do not claim the hardened configuration was deployed.

---

<a id="soc"></a>
## 🟢 SOC: How We Monitored and Investigated

![SOC](https://img.shields.io/badge/SOC-What%20we%20investigated-0E8A7D?style=flat-square)

We ran the lab's traffic through a SOC analyst's workflow: collect the data, triage it, correlate it with the configuration, validate a control, and document the result.

<p align="center">
  <img src="assets/soc-workflow.jpg" alt="Our SOC workflow: Collect, Triage, Correlate, Validate, Document, each with an example from the lab" width="100%">
</p>

<a id="soc-logs"></a>
### 1. Log triage: FortiGate Forward Traffic

**What we did:** we reviewed Forward Traffic entries to see how the firewall recorded activity and which decision it applied.

| Observed traffic | Source | Destination / service | Recorded result |
| :--- | :--- | :--- | :--- |
| Outbound web sessions | `192.168.60.2` (`slax`) | Several Google-related destinations over HTTPS | `Deny: policy violation` |
| DNS requests | `192.168.60.2` (`slax`) | `192.168.8.2` over DNS | Allowed, with byte counters shown |

<p align="center">
  <img src="screenshots/logs/forward-traffic-logs.jpg" alt="FortiGate Forward Traffic log showing denied HTTPS sessions and allowed DNS requests from 192.168.60.2" width="900">
  <br>
  <sub><i>Original Forward Traffic capture from Branch A.</i></sub>
</p>

**How we read each entry**

| Log field | The question we ask | In this capture |
| :--- | :--- | :--- |
| Source / Device | Which host and segment produced it? | `192.168.60.2`, device `slax` |
| Destination | Where was it going? | Google domains over HTTPS; `192.168.8.2` for DNS |
| Application | Is this service expected from this host? | `HTTPS` and `DNS` |
| Result | Allowed or denied? | `Deny: policy violation` for HTTPS; allowed for DNS |
| Policy ID | Which rule decided? | `to port4 (3)` |
| Bytes | Did data actually move? | DNS shows `134 B / 930 B` and `100 B / 250 B` |

> [!IMPORTANT]
> **Analyst note:** a policy-deny result is a firewall decision. It does **not** prove that a destination is malicious, and it is not an IPS signature match. We read the decision from the fields the log actually shows.

<a id="soc-correlate"></a>
### 2. Correlation: tying decisions to the configuration

**What we did:** we took the policy ID from the log, `to port4 (3)`, and matched it with the policy table. That policy carries Antivirus `anti`, Web Filter `forbidden`, IPS `forbidden2` and certificate inspection, and logs **All**. The identity-based source (`team4`) and the routes in [Network build](#network-build) complete the picture of how this traffic is handled.

**Next pivots we would run:** open the UTM (Web Filter) log for the same timestamps to see which profile produced the deny, and check the user-authentication state of `192.168.60.2` at that time.

<a id="soc-validate"></a>
### 3. Control validation: proving the Web Filter works

**What we did:** we did not assume the `forbidden` profile works. From a Linux client in Branch A we requested `http://www.bing.com/`. The firewall blocked it and the block page reports the source as **`Local URLfilter Block`**.

<p align="center">
  <img src="screenshots/security/web-filter-blocked-result.jpg" alt="Browser on Linux2 showing the FortiGuard block page for www.bing.com with URL Source Local URLfilter Block" width="760">
  <br>
  <sub><i>Test result: <code>www.bing.com</code> blocked. URL Source: Local URLfilter Block.</i></sub>
</p>

This validates our **local static URL-filter rule**. It is not FortiGuard category-based filtering, which the lab does not use.

<a id="soc-monitor"></a>
### 4. Operational monitoring: dashboards and health signals

**What we did:** we used each FortiGate's dashboard as a health check: firmware, uptime, CPU, memory, sessions, administrators, licensing status and Security Fabric. The Branch B dashboard shows the HA pair as two cluster members; the Branch A dashboard shows a single unit. The licensing and FortiGuard warnings fed the findings in [Blue Team 6](#bt-audit). Serial numbers are redacted.

<p align="center">
  <img src="screenshots/system/dashboard-branch-a.png" alt="Branch A FortiGate dashboard showing FortiOS 7.0.12, CPU, memory and session widgets" width="900">
  <br>
  <sub><i>Branch A dashboard (Fortinet1).</i></sub>
</p>

<p align="center">
  <img src="screenshots/system/dashboard-branch-b-ha.png" alt="Branch B FortiGate dashboard showing the HA cluster members in the Security Fabric widget" width="900">
  <br>
  <sub><i>Branch B dashboard (HA primary), with both cluster members in the Security Fabric widget.</i></sub>
</p>

---

<a id="network-build"></a>
## Network Build: Interfaces and Routing

The foundation under the security work.

**Interfaces.** Branch A has two LAN interfaces and two uplinks. Branch B has two LAN interfaces and one uplink, with `port4` reserved for the HA heartbeat. Both branches serve DHCP on their LAN interfaces.

<table align="center">
  <tr>
    <td align="center" width="50%">
      <img src="screenshots/network/interfaces-branch-a.jpg" alt="Interface list for Branch A" width="100%">
      <br><sub><i>Branch A interfaces</i></sub>
    </td>
    <td align="center" width="50%">
      <img src="screenshots/network/interfaces-branch-b.jpg" alt="Interface list for Branch B" width="100%">
      <br><sub><i>Branch B interfaces</i></sub>
    </td>
  </tr>
</table>

**Routing.** Branch A has two default routes to the transit gateway `192.168.8.2`: `port1` with distance **10** and `port4` with distance **20**, which gives a preferred and a backup uplink. Routes to `192.168.4.0/24` and `192.168.6.0/24` point into the `from1To1` tunnel.

<p align="center">
  <img src="screenshots/network/static-routes.jpg" alt="Static routes on Branch A: two default routes with distance 10 and 20, and two routes through the from1To1 tunnel" width="900">
  <br>
  <sub><i>Static routes (GUI).</i></sub>
</p>

<p align="center">
  <img src="screenshots/network/routing-table-cli.jpg" alt="FortiGate CLI output of the routing table database" width="760">
  <br>
  <sub><i>The same routing information from the FortiGate CLI.</i></sub>
</p>

---

<a id="evidence"></a>
## Evidence Map

| Area | What the evidence shows | Capture |
| :--- | :--- | :--- |
| Topology | 3 FortiGate nodes and 4 Linux endpoints in EVE-NG | [topology](screenshots/topology/eve-ng-topology.jpg) |
| Interfaces and routing | Addressing on both branches; dual default routes; tunnel routes | [Branch A](screenshots/network/interfaces-branch-a.jpg) · [Branch B](screenshots/network/interfaces-branch-b.jpg) · [routes](screenshots/network/static-routes.jpg) · [CLI](screenshots/network/routing-table-cli.jpg) |
| Firewall policies | Per-direction policies with profiles and logging | [Branch A](screenshots/policies/firewall-policy-table-branch-a.jpg) · [Branch B](screenshots/policies/firewall-policy-table-branch-b.jpg) |
| Identity-based access | `team4` user group and the authentication challenge | [portal](screenshots/identity/firewall-authentication-portal.jpg) |
| Web Filter | Profile configured, and a request blocked by the local URL filter | [profile](screenshots/security/web-filter-profile.jpg) · [block](screenshots/security/web-filter-blocked-result.jpg) |
| IPS and Antivirus | Sensor and profile configured and attached to policies | [IPS](screenshots/security/ips-sensor.jpg) · [AV](screenshots/security/antivirus-profile.jpg) |
| IPsec VPN | Tunnel configured; ping replies across it | [Phase 1](screenshots/vpn/ipsec-phase1-review.jpg) · [ping](screenshots/connectivity/ping-192.168.6.2.jpg) |
| Role-based admin | `VIP Guest` profile assigned to a restricted account | [profile](screenshots/system/admin-profile.jpg) · [accounts](screenshots/system/administrators.png) |
| High availability | Active-Passive configuration; both members Synchronized | [config](screenshots/system/ha-configuration.jpg) · [status](screenshots/system/ha-cluster-status.png) |
| Log triage | Denied HTTPS and allowed DNS with policy IDs | [Forward Traffic](screenshots/logs/forward-traffic-logs.jpg) |
| Health monitoring | Dashboards for both branches | [Branch A](screenshots/system/dashboard-branch-a.png) · [Branch B](screenshots/system/dashboard-branch-b-ha.png) |

<a id="scope"></a>
## Scope and Transparency

> [!NOTE]
> We state the limits openly, because a finding is only as strong as the evidence behind it.

- This is a **controlled virtual lab** built to practise Blue Team and SOC work. It is not a production deployment, and it is not a full SIEM-based SOC platform: there is no SIEM ingestion, automated alerting or Wazuh integration.
- **IPS and Antivirus** are configured and attached to policies. The captures do not show an IPS signature hit or a malware detection, so we do not claim one.
- The dashboards report **FortiGuard unavailable** and FortiGate Cloud as **Not Supported**, so we do not claim FortiGuard-backed inspection. Our Web Filter validation covers the **local static URL filter**.
- **HA** is shown configured and synchronized. We did not run a failover test. The **IPsec tunnel** is shown by configuration and by ping replies, not by a tunnel-status capture.
- Serial numbers and other account names are redacted in the screenshots.

<details>
<summary><b>Repository structure</b></summary>

```text
.
├── README.md
├── assets/              README graphics (HTML sources and build script in assets/src)
└── screenshots/         Original captures, grouped by topic
    ├── connectivity/    Ping tests across the LAN and the tunnel
    ├── identity/        Firewall authentication portal
    ├── logs/            Forward Traffic log
    ├── network/         Interfaces, static routes, CLI routing table
    ├── policies/        Firewall policy tables, both branches
    ├── security/        Web Filter, IPS, Antivirus, block result
    ├── system/          Admin profile and accounts, HA, dashboards
    ├── topology/        EVE-NG topology
    └── vpn/             IPsec Phase 1
```

</details>

## Author

<div align="center">

**Yusuf Yasser**
Blue Team | Incident Response | Security Operations

**Configure · Validate · Investigate · Document**

[GitHub](https://github.com/YusufWardany)

</div>
