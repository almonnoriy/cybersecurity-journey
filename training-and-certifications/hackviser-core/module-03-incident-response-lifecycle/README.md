# Incident Response Lifecycle

## 1. Incident Response Concepts

### Definition

Incident Response (IR) is the structured process of detecting, analysing, containing, eradicating, and recovering from cybersecurity incidents.

It involves coordinated activities designed to minimise the impact of security incidents, protect organisational assets, preserve digital evidence, and restore normal operations.

### Objectives of Incident Response

- Minimise the impact of security incidents.
- Prevent further compromise of affected systems.
- Identify the source and scope of an incident.
- Preserve relevant digital evidence.
- Restore affected systems and services.
- Identify security weaknesses and prevent recurrence.

### 1.1 Difference Between an Event and an Incident

| Term | Definition | Example |
|---|---|---|
| Event | Any observable occurrence within a system or network. | A user logs in, a file is opened, or a firewall allows a connection. |
| Incident | An event or series of events that violates or threatens to violate an organisation's security policies. | Malware execution on a server or a successful unauthorised login. |

An important distinction is that every security incident involves one or more events, but not every event represents a security incident.

### 1.2 Incident Response Teams

Different teams and security functions may participate in incident response.

| Team | Full Name | Responsibilities |
|---|---|---|
| CSIRT | Computer Security Incident Response Team | Coordinates the investigation, containment, eradication, and recovery of security incidents. |
| CERT | Computer Emergency Response Team | Coordinates responses to computer security emergencies, sometimes across organisations or national boundaries. |
| SOC | Security Operations Centre | Monitors security events, investigates alerts, identifies suspicious activities, and escalates confirmed incidents. |

The SOC often serves as an initial detection and monitoring function, while the CSIRT coordinates the broader incident response process.

## 2. Incident Response Frameworks

Incident response frameworks provide structured procedures for managing security incidents. They help organisations establish responsibilities, coordinate activities, preserve evidence, and maintain consistency throughout an investigation.

Two widely recognised approaches are the NIST incident handling framework and the SANS PICERL model.

### 2.1 NIST Incident Response Framework

The traditional NIST Computer Security Incident Handling Guide (SP 800-61 Rev. 2) identifies four major phases:

| Phase | Description |
|---|---|
| Preparation | Establishing the policies, procedures, personnel, and resources required for incident response. |
| Detection and Analysis | Identifying suspicious activities, validating alerts, and determining the scope and severity of incidents. |
| Containment, Eradication, and Recovery | Limiting the impact, removing the threat, and restoring affected systems. |
| Post-Incident Activity | Reviewing the incident, documenting findings, and identifying improvements. |

### 2.2 SANS PICERL Model

The SANS incident response model divides incident handling into six stages.

| Stage | Meaning | Description |
|---|---|---|
| Preparation | Preparation | Establishing the resources and procedures required for incident response. |
| Identification | Identification | Detecting and confirming security incidents. |
| Containment | Containment | Limiting the spread and impact of an incident. |
| Eradication | Eradication | Removing the threat and addressing its root cause. |
| Recovery | Recovery | Restoring affected systems and services. |
| Lessons Learned | Lessons Learned | Reviewing the incident and improving security procedures. |

### 2.3 Comparison of NIST and SANS

| NIST | SANS PICERL |
|---|---|
| Preparation | Preparation |
| Detection and Analysis | Identification |
| Containment, Eradication, and Recovery | Containment, Eradication, and Recovery as separate stages |
| Post-Incident Activity | Lessons Learned |

Both approaches provide structured methods for managing security incidents. The SANS model separates several activities that the traditional NIST framework groups together.

## 3. Phase One: Preparation

Preparation involves establishing the personnel, policies, procedures, and technical resources required to respond effectively to security incidents.

It is divided into organisational preparation and technical preparation.

### 3.1 People and Processes

**Incident Response Team Structure**

Organisations should define the responsibilities and authority of individuals involved in incident response.

This includes identifying:

- Incident response team members.
- Technical and security personnel.
- Management representatives.
- Legal and compliance personnel.
- Communication and public relations representatives.

A communication structure, commonly known as a call tree, helps ensure that relevant personnel can be contacted during an incident.

**Policies and Procedures**

An organisation should maintain a documented Incident Response Policy approved by management.

The policy should establish:

- What constitutes a security incident.
- Roles and responsibilities.
- Incident classification and severity levels.
- Escalation procedures.
- Reporting requirements.
- Communication procedures.

Incident response playbooks provide specific procedures for handling different categories of incidents.

**Training and Simulations**

Incident response personnel should participate in regular training and simulation exercises.

Examples include:

- Tabletop exercises.
- Incident response simulations.
- Security awareness training.
- Technical investigation exercises.

These activities help identify weaknesses in response procedures before an actual incident occurs.

### 3.2 Technical Preparation

**Log Management**

Logs provide important information about system activities and are essential during security investigations.

Organisations should collect and centralise logs from different sources.

| Log Source | Information Provided |
|---|---|
| Endpoint Logs | Process execution, user logins, and file modifications on workstations and servers. |
| Network Logs | Firewall events, DNS queries, proxy activity, and network traffic records. |
| Application Logs | Web server requests, database activities, and application events. |

A Security Information and Event Management (SIEM) platform can collect, correlate, and analyse logs from multiple sources.

Centralised logging also helps preserve records when an individual system becomes compromised.

**System Baselining**

A security baseline represents the normal operating behaviour of systems and networks.

It may include:

- Typical login times.
- Normal network traffic volumes.
- Standard running processes.
- Expected system resource usage.
- Common user activities.

Baselines help security analysts identify unusual activities that may indicate a security incident.

**Asset Management**

Organisations should maintain an accurate inventory of their hardware, software, information assets, and users.

Critical assets should be identified and prioritised according to their importance, sensitivity, and operational value.

## 4. Phase Two: Detection and Analysis

Detection and analysis involve identifying suspicious activities, validating security alerts, and determining the nature, scope, and severity of an incident.

The main objectives are to establish whether an incident has occurred and determine the appropriate response.

### 4.1 Sources of Incident Detection

Security incidents can be identified through automated security technologies and manual reporting.

**Automated Detection**

| Tool | Purpose | Examples |
|---|---|---|
| SIEM | Collects and correlates security events from multiple sources. | Splunk, Elastic, Wazuh |
| EDR | Monitors endpoint activities and identifies suspicious behaviour. | Microsoft Defender for Endpoint, CrowdStrike |
| IDS/IPS | Detects or helps prevent suspicious network traffic. | Snort, Suricata |
| Antivirus | Detects and helps remove malicious software. | Microsoft Defender Antivirus |

**Manual Detection**

| Source | Description |
|---|---|
| User Reports | Employees report suspicious emails, unusual system behaviour, or unexpected account activities. |
| Threat Hunting | Security analysts proactively search for suspicious activities that automated tools may have missed. |
| Third-Party Notifications | Customers, vendors, security researchers, or law enforcement report potential security incidents. |

### 4.2 Detection Methods

Two common detection approaches are signature-based detection and anomaly-based detection.

| Feature | Signature-Based Detection | Anomaly-Based Detection |
|---|---|---|
| Operation | Identifies known threats using predefined indicators or patterns. | Identifies activities that deviate from established normal behaviour. |
| Strength | Effective at detecting recognised threats. | Can identify unusual or previously unknown activities. |
| Limitation | May fail to identify new or modified threats without updated signatures. | May generate false positives when legitimate behaviour differs from the baseline. |
| Requirement | Regular signature and indicator updates. | Accurate baselines and continuous tuning. |

Combining both approaches improves the ability to identify different categories of security threats.

### 4.3 Alert Validation and Triage

**Alert Validation**

Validation involves investigating an alert to determine whether it represents a genuine security incident or a false positive.

**Incident Triage**

Triage involves prioritising security incidents according to their urgency, potential impact, and available response resources.

Important considerations include:

- Criticality of the affected asset.
- Sensitivity of the information involved.
- Number of affected systems or users.
- Potential business impact.
- Whether the incident is still active.
- Possibility of further compromise.

### 4.4 Incident Severity Levels

Organisations commonly classify incidents according to their severity.

| Severity | Description | Example |
|---|---|---|
| Low | Minimal impact requiring routine investigation. | A blocked phishing email that no user interacted with. |
| Medium | Limited impact requiring timely investigation and response. | Malware detected on a non-critical workstation. |
| High | Significant impact on organisational systems or information. | Compromise of an administrative account. |
| Critical | Severe impact requiring immediate coordinated response. | Ransomware affecting multiple critical systems or a major data breach. |

### 4.5 Investigation Techniques

Incident investigation involves examining system records, network activities, and digital evidence to understand what happened.

**Web Application Log Analysis**

Web server and application logs can provide evidence of suspicious requests and possible application attacks.

Common indicators include:

- Unusual HTTP requests.
- Repeated authentication failures.
- Unexpected server errors.
- Suspicious user-agent strings.
- Unusual request patterns.
- Repeated access attempts to restricted resources.

Examples of relevant logs include Apache and Nginx access logs.

**Windows System Log Analysis**

Windows Event Logs provide information about operating system activities and security-related events.

Analysts may examine:

- Failed and successful login events.
- Creation of new user accounts.
- Changes to account privileges.
- Installation of new services.
- Scheduled task activities.
- PowerShell execution records.

Useful tools include:

- Windows Event Viewer.
- Sysinternals Autoruns.
- Sysinternals Process Explorer.

**Memory Analysis**

Random Access Memory (RAM) contains volatile information that may be useful during an investigation.

This information can include:

- Running processes.
- Active network connections.
- Loaded modules.
- Malware artefacts.
- Other temporary system information.

Because volatile information may be lost when a system shuts down, investigators should consider acquiring memory evidence before shutdown when appropriate and in accordance with evidence-handling procedures.

Volatility is an example of a tool used for memory forensic analysis.

### 4.6 Incident Investigation Tools

| Investigation Area | Example Tools |
|---|---|
| Log Analysis and Correlation | Splunk, Elastic, Wazuh, grep |
| Network Analysis | Wireshark, Zeek |
| Memory Forensics | Volatility |
| Disk Forensics | FTK Imager, Autopsy |
| File and URL Reputation | VirusTotal, URLScan |
| Malware Analysis | Cuckoo Sandbox, ANY.RUN |

Tool selection depends on the type of incident, available evidence, and investigation requirements.

## 5. Phase Three: Containment

Containment involves limiting the spread and impact of a security incident while the investigation continues.

Its primary objective is to prevent further compromise and protect unaffected systems.

### 5.1 Short-Term Containment

Short-term containment focuses on immediate actions to limit an active incident.

Examples include:

- Isolating affected devices from the network.
- Disabling compromised user accounts.
- Restricting access to affected resources.
- Blocking confirmed malicious indicators through approved security controls.

### 5.2 Long-Term Containment

Long-term containment involves maintaining a controlled and stable environment while preparing for complete threat removal.

Examples include:

- Implementing temporary security fixes.
- Strengthening network segmentation.
- Deploying clean replacement systems.
- Applying temporary access restrictions.

### 5.3 Important Containment Considerations

- Preserve relevant digital evidence.
- Document all response actions and their timestamps.
- Consider the operational impact of containment decisions.
- Coordinate actions with relevant technical and management teams.
- Maintain appropriate evidence-handling procedures.

Containment decisions should be based on the nature and severity of the incident, the available evidence, and the organisation's response procedures.

## 6. Phase Four: Eradication

Eradication involves removing the threat from affected systems and addressing the weaknesses that allowed the incident to occur.

The objective is to prevent the attacker or malicious software from maintaining access to the environment.

### 6.1 Root Cause Identification

Investigators determine how the incident occurred and identify the underlying security weaknesses.

Possible causes include:

- Phishing-related credential compromise.
- Unpatched software vulnerabilities.
- Insecure configurations.
- Weak authentication mechanisms.
- Unauthorised access.

Addressing the root cause is necessary to reduce the likelihood of recurrence.

### 6.2 Malware and Persistence Removal

Eradication may involve identifying and removing:

- Malicious files.
- Unauthorised user accounts.
- Backdoors.
- Unapproved services.
- Malicious scheduled tasks.
- Other mechanisms used to maintain unauthorised access.

### 6.3 System Cleaning and Re-imaging

Two approaches may be considered when restoring compromised systems.

| Method | Description | Application |
|---|---|---|
| Cleaning | Removing identified malicious components using appropriate security tools and procedures. | Suitable for certain well-understood and limited infections. |
| Re-imaging | Reinstalling a system using a trusted operating system image or clean deployment source. | Often preferred when system integrity cannot be reliably established. |

Re-imaging provides a stronger assurance of system integrity than relying solely on malware removal, although the underlying vulnerability and compromised credentials must also be addressed.

### 6.4 Credential Resetting

Credentials that may have been exposed should be reset or replaced.

This may include:

- User passwords.
- Administrative credentials.
- Service account credentials.
- Authentication tokens.
- Cryptographic keys where compromise is suspected.

### 6.5 Security Improvements

Organisations should address the vulnerabilities identified during the investigation.

Examples include:

- Applying security patches.
- Hardening system configurations.
- Strengthening authentication requirements.
- Reviewing access permissions.
- Improving monitoring capabilities.

## 7. Phase Five: Recovery

Recovery involves restoring affected systems, applications, and services to normal operation while ensuring that they are secure and functioning correctly.

### 7.1 System Restoration and Validation

Systems should be restored using trusted installation sources and verified backups.

Before returning systems to production, organisations should perform:

- Security scans.
- Functional testing.
- Configuration reviews.
- Access control verification.
- Integrity checks where appropriate.

### 7.2 Phased Restoration

Systems should be restored according to their operational importance and recovery requirements.

A phased approach helps organisations identify potential problems before restoring the entire environment.

### 7.3 Enhanced Monitoring

Recovered systems should receive additional monitoring to identify signs of reinfection, suspicious activity, or further compromise.

This may involve:

- Reviewing security logs.
- Monitoring authentication events.
- Analysing network traffic.
- Monitoring endpoint activities.
- Reviewing security alerts.

### 7.4 Incident Closure

An incident may be considered resolved when:

- Affected systems have been restored and verified.
- Security controls are functioning correctly.
- No further evidence of malicious activity is identified during the defined monitoring period.
- Normal business operations have resumed.
- Required documentation and reviews have been completed.

## 8. Phase Six: Post-Incident Activity

Post-incident activity involves reviewing the incident, documenting findings, evaluating response effectiveness, and identifying improvements.

This phase is commonly referred to as Lessons Learned.

### 8.1 Lessons Learned Review

An organisation should conduct a review involving relevant incident response personnel and stakeholders.

The review should examine:

- What happened?
- How was the incident detected?
- What was the root cause?
- Which response actions were effective?
- What challenges occurred?
- What improvements are required?

The purpose is to improve security processes rather than assign blame.

### 8.2 Incident Reporting

An incident report provides a documented account of the security incident.

It should include:

- Incident description.
- Detection date and timeline.
- Affected systems and information.
- Identified root cause.
- Investigation findings.
- Containment and recovery actions.
- Lessons learned.
- Recommended security improvements.

### 8.3 Incident Response Metrics

Organisations use performance metrics to evaluate incident response effectiveness.

| Metric | Meaning |
|---|---|
| MTTD | Mean Time to Detect |
| MTTC | Mean Time to Contain |
| MTTR | Mean Time to Respond or Recover, depending on the organisation's defined measurement. |

Other useful measurements include the number of incidents, incident severity, recurrence rates, and recovery performance.

### 8.4 Continuous Improvement

Findings from incident reviews should be incorporated into the preparation phase.

This may involve updating:

- Incident response policies.
- Response playbooks.
- Security tools.
- Employee training programmes.
- Monitoring procedures.
- Risk management processes.

## 9. Incident Response Playbooks

### Definition

An incident response playbook is a documented set of procedures designed to guide security personnel through the handling of a specific category of security incident.

Playbooks establish consistent response activities, clarify responsibilities, and reduce delays during investigations.

### 9.1 Phishing Response Playbook

| Stage | Required Activities |
|---|---|
| Trigger | A user reports a suspicious email or an email security system generates an alert. |
| Analysis | Examine the sender, email headers, links, and attachments. Determine whether the message reached other users and whether anyone interacted with it. |
| Containment | Restrict access to confirmed malicious messages and block associated indicators using approved security controls. |
| Eradication | Remove malicious emails and address compromised accounts or affected devices. |
| Recovery | Restore affected accounts and systems and monitor for further suspicious activity. |
| Lessons Learned | Document findings, improve email security controls, and provide additional user awareness training. |

### 9.2 Ransomware Response Playbook

| Stage | Required Activities |
|---|---|
| Trigger | Detection of unusual file encryption, ransom notes, or security alerts indicating possible ransomware activity. |
| Containment | Isolate affected systems, restrict access to affected shared resources, and protect backup infrastructure. |
| Analysis | Determine the ransomware variant where possible, identify the initial point of compromise, and establish the scope of affected systems and information. |
| Eradication | Remove malicious components, address the initial vulnerability, and verify system integrity. |
| Recovery | Restore affected systems using trusted sources and clean backups. Reset potentially compromised credentials and monitor restored systems. |
| Lessons Learned | Document the incident, review the response, and improve preventive and detective controls. |

## 10. Legal Requirements and Incident Communications

Incident response also involves legal, regulatory, and communication responsibilities.

### 10.1 Chain of Custody

Chain of custody is the documented record of how digital evidence is collected, handled, transferred, stored, and accessed throughout an investigation.

It helps establish the integrity and authenticity of evidence and supports its admissibility in legal proceedings.

A chain-of-custody record should include:

- Description of the evidence.
- Date and time of collection.
- Identity of the person collecting it.
- Evidence handling and transfer records.
- Storage location.
- Access history.

### 10.2 Data Protection and Notification Obligations

Security incidents involving personal information may trigger legal and regulatory reporting obligations.

Organisations must understand the applicable data protection requirements and determine whether regulators or affected individuals need to be notified.

Relevant legislation includes:

- Nigeria Data Protection Act 2023.
- General Data Protection Regulation (GDPR), where applicable.

Notification deadlines depend on the applicable legal framework and the circumstances of the incident. Legal and compliance professionals should be involved when determining reporting obligations.

### 10.3 Crisis Communications

Organisations should establish communication procedures for security incidents.

Communication may involve:

- Employees.
- Customers.
- Management.
- Business partners.
- Regulators.
- Law enforcement.
- Media representatives.

A designated spokesperson should coordinate external communications to ensure that information is accurate, consistent, and appropriately authorised.

## 11. Key Terminology

| Term | Meaning |
|---|---|
| Incident Response (IR) | The process of managing and responding to cybersecurity incidents. |
| Event | An observable occurrence within a system or network. |
| Incident | An event or series of events that violates or threatens security policies. |
| CSIRT | Computer Security Incident Response Team. |
| CERT | Computer Emergency Response Team. |
| SOC | Security Operations Centre. |
| SIEM | Security Information and Event Management. |
| EDR | Endpoint Detection and Response. |
| IDS | Intrusion Detection System. |
| IPS | Intrusion Prevention System. |
| Triage | Prioritising incidents according to urgency and impact. |
| Containment | Limiting the spread and impact of an incident. |
| Eradication | Removing threats and addressing their root causes. |
| Recovery | Restoring affected systems and services. |
| Baselining | Establishing normal system or network behaviour for comparison. |
| Chain of Custody | Documented tracking of evidence handling and transfers. |
| Playbook | A documented procedure for handling a specific incident type. |
| MTTD | Mean Time to Detect. |
| MTTC | Mean Time to Contain. |
| MTTR | Mean Time to Respond or Recover, depending on the defined metric. |

## 12. Conclusion

Incident response is an essential component of organisational cybersecurity. It provides a structured approach to identifying, investigating, containing, and recovering from security incidents.

Effective incident response requires preparation, appropriate security monitoring, coordinated investigation, evidence preservation, and well-defined recovery procedures.

Understanding the incident response lifecycle provides a foundation for security operations, digital forensics, threat detection, incident handling, and defensive security practices.

---

**Reference Frameworks**

- NIST SP 800-61 Rev. 2 – Computer Security Incident Handling Guide.
- SANS Incident Response Process – PICERL Model.

**Learning Source:** Hackviser Academy – Incident Response Lifecycle.
