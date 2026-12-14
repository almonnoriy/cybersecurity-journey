# Network Security Fundamentals

## 1. Introduction

Network security is an important area of cybersecurity concerned with protecting computer networks, connected devices and transmitted information against unauthorised access, misuse, modification and disruption.

It involves the use of security technologies, policies, procedures and practices to protect network resources and maintain the confidentiality, integrity and availability of information.

Organisations depend on network security to protect their systems, maintain reliable communication and reduce the risks associated with cyber threats.

## 2. What Is Network Security?

Network security refers to the policies, technologies, processes and practices used to protect computer networks and their resources against unauthorised access and malicious activities.

Its primary purpose is to ensure that network resources and communications remain secure and available to authorised users.

For example, a university may implement firewalls, secure Wi-Fi authentication and network monitoring to protect its internal network, student portal and administrative systems.

## 3. Importance of Network Security

Network security is important because it helps organisations:

- Prevent unauthorised access to network resources.
- Protect confidential information.
- Detect suspicious network activities.
- Maintain network availability.
- Prevent or limit certain cyberattacks.
- Protect connected devices.
- Reduce the risk of data breaches.
- Maintain secure communication between systems.

## 4. Common Network Security Threats

Network security threats are potential dangers that can compromise the confidentiality, integrity or availability of network resources.

### 4.1 Malware

Malware is malicious software designed to disrupt systems, steal information or gain unauthorised access.

Common examples include:

- **Viruses:** Malicious programs that attach themselves to other files or programs.
- **Worms:** Malware that can spread between systems without requiring a host file.
- **Trojans:** Malicious programs disguised as legitimate software.
- **Ransomware:** Malware that restricts access to data or systems and demands payment.
- **Spyware:** Software designed to secretly collect information about users or systems.

### 4.2 Denial-of-Service (DoS)

A Denial-of-Service attack attempts to make a system or network service unavailable to legitimate users by overwhelming or disrupting its resources.

### 4.3 Distributed Denial-of-Service (DDoS)

A Distributed Denial-of-Service attack involves multiple sources overwhelming a target service with traffic or requests, making it difficult for legitimate users to access the service.

The main difference between DoS and DDoS is that a DoS attack originates from a single source, while a DDoS attack involves multiple sources.

### 4.4 Man-in-the-Middle (MitM)

A Man-in-the-Middle attack occurs when an unauthorised party intercepts or interferes with communication between two parties.

This can expose sensitive information or allow communications to be altered.

### 4.5 Eavesdropping

Eavesdropping involves the unauthorised monitoring of network communications to obtain sensitive information.

### 4.6 Spoofing

Spoofing involves impersonating a trusted device, user or network identity to deceive systems or users.

Examples include IP address spoofing and DNS spoofing.

## 5. Network Security Devices and Technologies

Organisations use different technologies to protect their networks and control access to network resources.

### 5.1 Firewall

A firewall is a network security system that monitors and controls incoming and outgoing network traffic based on predefined security rules.

Its main purpose is to prevent unauthorised network communications while allowing permitted traffic.

**Types of firewalls:**

- Packet-filtering firewall
- Stateful inspection firewall
- Proxy firewall
- Next-Generation Firewall (NGFW)

**Example:** A university firewall can restrict unauthorised external connections to its internal network.

### 5.2 Intrusion Detection System (IDS)

An Intrusion Detection System monitors network or system activities to identify suspicious behaviour and potential security violations.

Its primary function is to detect suspicious activities and generate alerts for further investigation.

### 5.3 Intrusion Prevention System (IPS)

An Intrusion Prevention System monitors network traffic and can automatically take action to block detected malicious or unauthorised activities.

**Difference Between IDS and IPS**

| IDS | IPS |
|---|---|
| Detects suspicious activities. | Detects and can block suspicious activities. |
| Generates alerts for investigation. | Can automatically take preventive action. |
| Commonly monitors traffic without directly blocking it. | Commonly operates inline to prevent detected threats. |

### 5.4 Virtual Private Network (VPN)

A Virtual Private Network creates a protected connection across an underlying network, such as the internet.

It commonly uses encryption to protect communications between connected endpoints.

**Uses of VPNs:**

- Providing secure remote access.
- Protecting communications over untrusted networks.
- Connecting geographically separated organisational networks.

### 5.5 Network Access Control (NAC)

Network Access Control is a security approach that determines whether users and devices meet specified security requirements before being granted network access.

For example, an organisation may restrict devices that do not meet its security policies.

## 6. Network Segmentation

Network segmentation is the practice of dividing a larger network into smaller, separate sections.

Each section can have its own security rules and access permissions.

**Example:**

A university may divide its network into:

- Student network.
- Staff network.
- Administration network.
- Server network.
- Guest Wi-Fi network.

**Benefits of Network Segmentation**

1. Limits unauthorised access between network sections.
2. Reduces the spread of certain security incidents.
3. Improves network management.
4. Supports access control.
5. Helps protect sensitive systems and information.

A Virtual Local Area Network (VLAN) is one technology that can be used to logically separate devices into different network segments.

## 7. Secure Network Protocols

A network protocol is a set of rules that governs communication between devices on a network.

Some protocols provide additional security mechanisms to protect information during transmission.

| Protocol | Purpose |
|---|---|
| HTTPS | Protects web communications using TLS. |
| SSH | Provides secure remote access and command-line communication. |
| TLS | Protects communications through encryption and authentication mechanisms. |
| SFTP | Provides secure file transfer over SSH. |
| IPsec | Provides security protections for IP communications. |
| DNSSEC | Helps protect the authenticity and integrity of DNS data. |

### Insecure or Older Protocols and Their Secure Alternatives

| Older Protocol | Secure Alternative |
|---|---|
| HTTP | HTTPS |
| Telnet | SSH |
| FTP | SFTP or FTPS |

Secure protocols must also be configured and maintained correctly to provide effective protection.

## 8. Wireless Network Security

Wireless networks allow devices to connect without physical network cables.

However, poorly secured wireless networks may expose users and organisations to unauthorised access and information disclosure.

### Common Wireless Security Standards

- **WEP (Wired Equivalent Privacy):** An outdated wireless security protocol that should no longer be used.
- **WPA (Wi-Fi Protected Access):** An improvement over WEP, but now superseded by newer standards.
- **WPA2:** A widely deployed wireless security standard that provides stronger protection than earlier standards.
- **WPA3:** A newer wireless security standard that introduces improved security protections.

### Wireless Network Security Best Practices

- Use WPA3 where supported, or properly configured WPA2.
- Set strong Wi-Fi passwords.
- Change default router administrator credentials.
- Keep router firmware updated.
- Provide a separate guest network.
- Disable unnecessary network services.
- Monitor connected devices.

## 9. Network Security Best Practices

Organisations should implement multiple layers of network protection to reduce security risks.

Important practices include:

1. Install and properly configure firewalls.
2. Monitor network traffic for suspicious activities.
3. Use secure communication protocols.
4. Implement network segmentation.
5. Keep network devices and software updated.
6. Use strong authentication.
7. Implement IDS and IPS where appropriate.
8. Restrict unnecessary network access.
9. Maintain and review network logs.
10. Perform regular security assessments.

## 10. Practical University Scenario

Consider a university operating a computer network that connects students, lecturers, administrators and servers.

The university identifies security concerns involving unauthorised access and suspicious network traffic.

To improve its network security, the university implements the following technologies:

| Security Technology | Purpose |
|---|---|
| Firewall | Controls incoming and outgoing network traffic. |
| IDS | Detects suspicious network activities. |
| IPS | Helps block detected malicious traffic. |
| VPN | Provides protected remote access. |
| Network Segmentation | Separates student, staff and administrative networks. |
| WPA3 | Protects supported wireless network connections. |
| HTTPS | Protects communication with the student portal. |

This scenario demonstrates how different network security technologies work together to protect an organisation's network and information resources.

No single technology provides complete protection. Combining multiple security controls creates layers of defence against different threats.

## 11. Important Technical Terminology

| Term | Definition |
|---|---|
| Network Security | Protection of computer networks and their resources. |
| Firewall | A system that monitors and controls network traffic. |
| IDS | Intrusion Detection System. |
| IPS | Intrusion Prevention System. |
| VPN | Virtual Private Network. |
| NAC | Network Access Control. |
| Segmentation | Dividing a network into smaller sections. |
| Malware | Software designed to perform malicious activities. |
| Eavesdropping | Unauthorised monitoring of communications. |
| Spoofing | Impersonating a trusted identity or address. |
| TLS | Transport Layer Security. |
| VLAN | Virtual Local Area Network. |
| DoS | Denial-of-Service. |
| DDoS | Distributed Denial-of-Service. |
| MitM | Man-in-the-Middle. |

## 12. Conclusion

Network security is a fundamental area of cybersecurity because it protects communication systems, connected devices and organisational information.

Technologies such as firewalls, IDS, IPS, VPNs, network segmentation and secure protocols provide important layers of protection against network threats.

Understanding these technologies provides a strong foundation for further studies in network administration, security monitoring, penetration testing and network defence.
