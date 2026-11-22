# Security Controls and Principles

## 1. Introduction

Security controls and principles are essential components of an effective cybersecurity programme. They provide the safeguards, policies, and guidelines organisations use to protect information systems, networks, applications, and physical infrastructure.

Security controls are implemented to prevent security incidents, detect suspicious activities, reduce potential damage, and support system recovery.

Cybersecurity principles guide the design and implementation of these controls to ensure that security measures are applied consistently and effectively.

The primary objective is to reduce security risks while maintaining the confidentiality, integrity, and availability of organisational information.

## 2. Security Controls

### Definition

Security controls are safeguards, policies, procedures, and mechanisms implemented to protect information systems and organisational assets against security threats and vulnerabilities.

They help organisations manage risks by reducing the likelihood and potential impact of security incidents.

### Objectives of Security Controls

- Prevent unauthorised access to information and systems.
- Protect sensitive and confidential information.
- Maintain the accuracy and integrity of data.
- Ensure the availability of systems and services.
- Detect suspicious activities and security incidents.
- Support incident response and recovery.
- Maintain compliance with relevant security requirements.

## 3. Categories of Security Controls

Security controls are commonly classified into three major categories: administrative, technical, and physical controls.

### 3.1 Administrative Controls

Administrative controls consist of policies, procedures, guidelines, and organisational practices designed to manage security risks and establish acceptable security behaviour.

**Examples:**

- Information security policies.
- Cybersecurity awareness training.
- Employee background screening where appropriate.
- Risk assessments.
- Incident response procedures.
- Password policies.
- Acceptable Use Policies (AUP).
- Security awareness programmes.

**Practical Example:**

A university establishes an information security policy requiring employees to complete regular security awareness training and follow approved procedures when handling confidential student information.

### 3.2 Technical Controls

Technical controls use hardware, software, and technological mechanisms to protect information systems, networks, applications, and digital resources.

**Examples:**

- Firewalls.
- Antivirus software.
- Encryption.
- Multi-Factor Authentication (MFA).
- Intrusion Detection Systems (IDS).
- Intrusion Prevention Systems (IPS).
- Access control mechanisms.
- Endpoint protection solutions.

**Practical Example:**

A university implements Multi-Factor Authentication to strengthen account security and reduce the possibility of unauthorised access through compromised passwords.

### 3.3 Physical Controls

Physical controls protect buildings, equipment, facilities, and other physical assets against unauthorised access, theft, damage, and environmental threats.

**Examples:**

- CCTV cameras.
- Security guards.
- Door access cards.
- Biometric access systems.
- Security fences.
- Locks.
- Fire detection systems.
- Fire suppression systems.

**Practical Example:**

A university restricts access to its server room using authorised access cards to prevent unauthorised individuals from accessing critical infrastructure.

### Comparison of Security Control Categories

| Category | Primary Purpose | Examples |
|---|---|---|
| Administrative | Establish security policies and procedures | Security policies, employee training |
| Technical | Protect systems through technology | Firewalls, encryption, MFA |
| Physical | Protect physical assets and facilities | CCTV, locks, access cards |

## 4. Functional Types of Security Controls

Security controls can also be classified according to the functions they perform. Three important functional types are preventive, detective, and corrective controls.

### 4.1 Preventive Controls

Preventive controls are designed to stop security incidents from occurring by reducing opportunities for unauthorised activities.

**Examples:**

- Firewalls.
- Multi-Factor Authentication.
- Access control.
- Security awareness training.
- Encryption.
- Strong password policies.

**Practical Example:**

A firewall controls network traffic according to established security rules, helping prevent unauthorised connections to protected internal systems.

### 4.2 Detective Controls

Detective controls are designed to identify suspicious activities, security violations, and incidents that have occurred or are currently taking place.

**Examples:**

- Intrusion Detection Systems.
- CCTV monitoring.
- Audit logs.
- Security Information and Event Management (SIEM).
- Network monitoring.
- File integrity monitoring.

**Practical Example:**

A SIEM platform collects and analyses security events from different systems to help security analysts identify suspicious activities.

### 4.3 Corrective Controls

Corrective controls are implemented to address identified security problems, reduce their effects, and restore systems to an acceptable operational state.

**Examples:**

- Removing malware.
- Applying security patches.
- Resetting compromised credentials.
- Restoring information from backups.
- Reconfiguring vulnerable systems.
- Repairing damaged infrastructure.

**Practical Example:**

After detecting malware on a workstation, an organisation isolates the affected device, removes the malicious software, and restores necessary information from a trusted backup.

### Comparison of Functional Security Controls

| Control Type | Purpose | Example |
|---|---|---|
| Preventive | Prevents or reduces the likelihood of incidents | Firewall |
| Detective | Identifies suspicious activities or incidents | IDS |
| Corrective | Addresses security problems and restores systems | Malware removal and recovery |

Other recognised control functions include deterrent, compensating, and recovery controls.

## 5. Fundamental Cybersecurity Principles

### 5.1 Principle of Least Privilege

The Principle of Least Privilege states that users, applications, and systems should receive only the minimum permissions necessary to perform their assigned responsibilities.

This reduces unnecessary access and limits the potential damage caused by compromised accounts or misuse of privileges.

**Practical Example:**

A university student should not receive the same administrative permissions as the institution's IT administrator. Students should only have access to resources required for their academic activities.

### 5.2 Defence in Depth

Defence in Depth is a cybersecurity strategy that uses multiple layers of security controls to protect information systems and reduce the likelihood that a single security failure will compromise an entire organisation.

Instead of depending on one security mechanism, organisations implement several protective layers.

**Examples of Defence in Depth:**

- Physical security.
- Network security.
- Endpoint protection.
- Application security.
- Identity and access management.
- Data encryption.
- Security monitoring.
- Incident response procedures.

**Practical Example:**

An employee's account may be protected by a strong password, Multi-Factor Authentication, access restrictions, and security monitoring. If one control fails, additional security measures may still reduce the risk of compromise.

### 5.3 Separation of Duties

Separation of Duties is a security principle that divides sensitive responsibilities among different individuals to reduce the possibility of fraud, abuse, unauthorised activities, and human error.

It prevents one individual from having complete control over critical operations without appropriate oversight.

**Practical Example:**

In a university finance department, one employee may prepare a financial transaction while another authorised employee reviews and approves it.

### 5.4 Need-to-Know Principle

The Need-to-Know Principle ensures that individuals can access specific information only when it is necessary for their assigned responsibilities.

It helps prevent unnecessary exposure of sensitive information.

**Practical Example:**

A lecturer may require access to the academic records of students they teach but does not automatically need access to confidential university financial records.

### 5.5 Zero Trust Security

Zero Trust is a cybersecurity approach based on the principle that no user, device, or application should be automatically trusted simply because it is located within an organisation's internal network.

Access decisions should be based on identity verification, permissions, device security, and relevant contextual information.

**Core Principles of Zero Trust:**

1. **Verify Explicitly:** Authenticate and authorise access using relevant identity and security information.
2. **Use Least Privilege Access:** Grant only the permissions required for a particular task.
3. **Assume Breach:** Design security measures with the understanding that a system or account may already be compromised.

**Practical Example:**

A university employee attempting to access an administrative application may be required to verify their identity and satisfy additional security requirements, even when connected to the university's internal network.

## 6. Application of Security Controls in an Organisation

Consider a university protecting its academic management system, which contains student records, examination results, staff information, and financial data.

The university may implement the following controls:

| Security Requirement | Implemented Control | Category |
|---|---|---|
| Protect user accounts | Multi-Factor Authentication | Technical |
| Monitor server rooms | CCTV cameras | Physical |
| Educate employees | Security awareness training | Administrative |
| Restrict network traffic | Firewall | Technical |
| Detect suspicious activities | SIEM monitoring | Technical |
| Recover lost information | Regular backups | Technical |
| Restrict employee permissions | Access control policies | Administrative and Technical |
| Protect server facilities | Access cards and physical locks | Physical |

Effective cybersecurity requires different categories and functions of security controls working together to protect organisational assets.

## 7. Relationship Between Security Controls and the CIA Triad

Security controls support the three fundamental principles of information security: Confidentiality, Integrity, and Availability.

| CIA Principle | Security Objective | Example Controls |
|---|---|---|
| Confidentiality | Prevent unauthorised disclosure of information | Encryption and access control |
| Integrity | Protect information against unauthorised modification | Hashing and audit logs |
| Availability | Ensure authorised users can access systems when required | Backups and redundancy |

A properly designed security programme combines controls that support all three principles.

## 8. Technical Terminology

| Term | Meaning |
|---|---|
| Security Control | A safeguard used to protect information systems and assets. |
| Administrative Control | An organisational policy or procedure used to manage security. |
| Technical Control | A technology-based security mechanism. |
| Physical Control | A safeguard used to protect physical assets. |
| Preventive Control | A control designed to prevent security incidents. |
| Detective Control | A control designed to identify suspicious activities. |
| Corrective Control | A control used to address security problems. |
| Defence in Depth | A strategy involving multiple layers of security. |
| Least Privilege | Granting only the minimum permissions required. |
| Separation of Duties | Dividing sensitive responsibilities among different individuals. |
| Need-to-Know | Restricting information access to legitimate requirements. |
| Zero Trust | A security approach based on explicit verification and controlled access. |
| MFA | Multi-Factor Authentication. |
| IDS | Intrusion Detection System. |
| IPS | Intrusion Prevention System. |
| SIEM | Security Information and Event Management. |
| AUP | Acceptable Use Policy. |

## 9. Conclusion

Security controls and principles are essential components of an effective information security programme.

Organisations cannot depend on a single security mechanism to protect their information systems. Instead, they must combine administrative policies, technical safeguards, physical protection, monitoring mechanisms, and recovery procedures.

Understanding these concepts provides a foundation for implementing security measures, managing organisational risks, and protecting information assets against evolving cybersecurity threats.
