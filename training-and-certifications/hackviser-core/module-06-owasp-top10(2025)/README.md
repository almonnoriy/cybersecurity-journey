# OWASP Top 10 – Web Application Security Risks

## 1. Introduction to OWASP

OWASP stands for **Open Worldwide Application Security Project**. It is a nonprofit organisation that focuses on improving software and web application security through education, documentation, community projects, and security resources.

One of its most recognised projects is the OWASP Top 10.

The OWASP Top 10 is a standard awareness document that identifies and explains some of the most critical security risks affecting web applications. It helps developers, cybersecurity professionals, penetration testers, and organisations understand common weaknesses that can expose applications and their users to security threats.

Web applications are used for different purposes, including online banking, e-commerce, education, communication, healthcare, and business operations. These applications process sensitive information such as login credentials, personal records, financial information, and business data.

When applications are not properly developed, configured, or maintained, security weaknesses may allow unauthorised individuals to access information, manipulate application behaviour, or disrupt services.

The OWASP Top 10 provides a foundation for understanding these risks and encourages organisations to adopt secure development and testing practices.

## 2. Purpose of the OWASP Top 10

The major purposes of the OWASP Top 10 include:

- Raising awareness about common web application security risks.
- Helping developers understand security weaknesses during application development.
- Providing security professionals with a foundation for application security assessments.
- Encouraging organisations to implement secure coding practices.
- Helping identify areas that require security improvements.
- Promoting the protection of sensitive information and application resources.
- Supporting the development of more secure software.

The OWASP Top 10 is an awareness document, not a complete security checklist or guarantee that an application is secure. Organisations should use it alongside additional security standards, testing methods, and secure development practices.

## 3. Understanding Web Application Security Risks

A web application security risk is a potential problem that may allow an attacker or unauthorised user to affect the confidentiality, integrity, or availability of an application and its data.

These risks can result from:

- Programming mistakes.
- Weak authentication mechanisms.
- Incorrect access control.
- Poor security configurations.
- Insecure handling of user input.
- Weak cryptographic protection.
- Vulnerable third-party software.
- Poor security monitoring.
- Inadequate application design.

Understanding these weaknesses is important because web applications interact with users, databases, servers, APIs, and external services.

A weakness in one component may affect the security of the entire application.

## 4. OWASP Top 10:2025 Categories

The OWASP Top 10:2025 contains the following ten categories:

1. A01:2025 – Broken Access Control
2. A02:2025 – Security Misconfiguration
3. A03:2025 – Software Supply Chain Failures
4. A04:2025 – Cryptographic Failures
5. A05:2025 – Injection
6. A06:2025 – Insecure Design
7. A07:2025 – Authentication Failures
8. A08:2025 – Software or Data Integrity Failures
9. A09:2025 – Security Logging and Alerting Failures
10. A10:2025 – Mishandling of Exceptional Conditions

---

## 5. A01:2025 – Broken Access Control

### Definition

Broken Access Control occurs when a web application fails to properly enforce restrictions on what authenticated users are allowed to access or perform.

Access control determines which resources and operations a user can access based on their assigned permissions and privileges.

For example, an application may have different user roles, such as:

- Administrator
- Staff member
- Registered user
- Guest user

Each role should have specific permissions.

A normal user should not be able to access administrative functions or another user's private information simply because they know a particular URL or resource identifier.

### How It Happens

Broken Access Control may occur when:

- Applications do not properly verify user permissions.
- Users can access resources belonging to other accounts.
- Administrative functions are exposed to ordinary users.
- Restrictions are implemented only in the frontend.
- The server fails to verify whether a user is authorised to perform an action.

### Example

Imagine an online learning platform where students can view their academic records.

If the application does not properly verify ownership of student records, one student might be able to access another student's private academic information.

The problem is not simply that the user is logged in. The application must also verify that the user has permission to access the requested information.

### Security Impact

- Unauthorised access to sensitive information.
- Privilege escalation.
- Modification of protected resources.
- Exposure of private user records.
- Unauthorised administrative actions.

### Prevention

- Implement server-side access control.
- Apply the principle of least privilege.
- Verify permissions on every protected request.
- Deny access by default.
- Use role-based or attribute-based access control where appropriate.
- Perform regular access control testing.

---

## 6. A02:2025 – Security Misconfiguration

### Definition

Security Misconfiguration occurs when an application, server, database, cloud service, or other system component is configured incorrectly or left with insecure settings.

A properly developed application can still become vulnerable if its supporting infrastructure is not securely configured.

### How It Happens

Common causes include:

- Default accounts and passwords remaining active.
- Unnecessary services being enabled.
- Incorrect file and directory permissions.
- Unnecessary information being exposed through error messages.
- Unprotected administrative interfaces.
- Insecure cloud storage permissions.
- Missing security headers.
- Unnecessary features or components remaining enabled.

### Example

Consider a web application running on a server that displays detailed technical error messages to visitors.

These messages may expose internal application paths, software versions, database information, or other details that should not be publicly available.

This information can help someone understand the application's internal structure.

### Security Impact

- Exposure of sensitive technical information.
- Unauthorised access to system resources.
- Increased attack surface.
- Possible compromise of application infrastructure.
- Increased likelihood of other vulnerabilities being exploited.

### Prevention

- Apply secure configuration baselines.
- Remove default credentials.
- Disable unnecessary services and features.
- Restrict access to administrative interfaces.
- Configure appropriate security headers.
- Regularly review server and cloud configurations.
- Keep configurations updated and consistent.

---

## 7. A03:2025 – Software Supply Chain Failures

### Definition

Software Supply Chain Failures involve weaknesses or compromises within the processes and components used to develop, build, distribute, and maintain software.

Modern applications rarely consist entirely of code written by one development team.

They often depend on third-party libraries, frameworks, packages, development tools, build systems, and external services.

These dependencies create a software supply chain.

If one of these components or processes becomes compromised, the security of the application may also be affected.

### How It Happens

Examples include:

- Using vulnerable third-party dependencies.
- Installing packages from untrusted sources.
- Compromised software updates.
- Insecure development pipelines.
- Poor dependency management.
- Lack of verification of software components.
- Compromised development tools.

### Example

Imagine a company develops an online shopping application using several external software libraries.

One of those libraries contains a known security vulnerability.

If the development team continues using the vulnerable version without assessing or addressing the risk, the application may inherit that weakness.

### Security Impact

- Introduction of malicious code.
- Exposure of application data.
- Compromise of development environments.
- Disruption of software services.
- Widespread impact across applications using the affected component.

### Prevention

- Maintain an inventory of software dependencies.
- Regularly update vulnerable components.
- Obtain packages from trusted sources.
- Verify software integrity.
- Review third-party dependencies.
- Secure development and build pipelines.
- Use Software Composition Analysis (SCA) tools.

---

## 8. A04:2025 – Cryptographic Failures

### Definition

Cryptographic Failures occur when an application fails to properly protect sensitive information through appropriate cryptographic mechanisms.

Cryptography is used to protect information from unauthorised access, modification, and disclosure.

It plays an important role in securing passwords, financial information, personal records, authentication tokens, and communication between systems.

### Understanding Data at Rest and Data in Transit

**Data at Rest**

Data at rest refers to information stored in a location such as a database, hard drive, backup system, or cloud storage.

Sensitive information should be protected using appropriate encryption and access controls.

**Data in Transit**

Data in transit refers to information being transferred between two systems or devices.

For example, when a user signs in to a website, their browser communicates with the web server.

HTTPS, which uses TLS, helps protect communication against interception and unauthorised modification.

### How It Happens

- Sensitive information is stored without adequate encryption.
- Weak or outdated cryptographic algorithms are used.
- Encryption keys are poorly protected.
- Passwords are stored in plaintext.
- Insecure communication protocols are used.
- Sensitive information is unnecessarily collected or retained.

### Example

An application stores users' passwords in plaintext instead of using a suitable password-hashing mechanism.

If the database is exposed, the passwords may be immediately readable.

A properly designed authentication system should use a dedicated password-hashing algorithm with appropriate parameters and unique salts.

### Security Impact

- Exposure of sensitive information.
- Account compromise.
- Identity theft.
- Financial information exposure.
- Loss of confidentiality and trust.

### Prevention

- Use modern and properly configured cryptographic algorithms.
- Protect data at rest and in transit.
- Use HTTPS with TLS.
- Store passwords using dedicated password-hashing algorithms such as Argon2id, bcrypt, or scrypt.
- Protect encryption keys.
- Avoid unnecessary storage of sensitive information.
- Review cryptographic implementations regularly.

---

## 9. A05:2025 – Injection

### Definition

Injection vulnerabilities occur when an application sends untrusted data to an interpreter without properly separating data from executable instructions.

An interpreter may be a database engine, operating system command interpreter, or browser.

When user-controlled input is treated as part of an instruction rather than ordinary data, the application may perform unintended operations.

### Common Types of Injection

**SQL Injection**

SQL Injection occurs when untrusted input is improperly incorporated into database queries.

It can affect how an application communicates with its database.

**Cross-Site Scripting (XSS)**

Cross-Site Scripting occurs when an application allows untrusted content to be interpreted as executable script in another user's browser.

It can affect the security of users interacting with the application.

**Command Injection**

Command Injection occurs when untrusted input is improperly incorporated into operating system commands.

It can cause an application to execute unintended commands.

### Example

Consider a website that uses a search field to retrieve information from a database.

If the application constructs database queries by directly combining user input with SQL instructions, specially crafted input may change the meaning of the query.

The underlying problem is the failure to separate user-supplied data from executable database instructions.

### Security Impact

- Unauthorised database access.
- Exposure or modification of information.
- Unintended script execution.
- Unauthorised system operations.
- Loss of data confidentiality and integrity.

### Prevention

- Use parameterised queries and prepared statements.
- Validate input according to expected data types and formats.
- Apply context-appropriate output encoding.
- Avoid constructing operating system commands from untrusted input.
- Use safe APIs and secure frameworks.
- Apply least-privilege permissions to database accounts.
- Perform security testing on input-handling functionality.

---

## 10. A06:2025 – Insecure Design

### Definition

Insecure Design refers to weaknesses introduced during the planning, architecture, and design of an application.

Unlike implementation mistakes, which occur when developers incorrectly implement a security requirement, insecure design occurs when the necessary security requirement or protection is missing from the original design.

Security should be considered before an application is developed rather than added only after vulnerabilities are discovered.

### How It Happens

- Failure to identify security requirements.
- Lack of threat modelling.
- Poor authentication and authorisation design.
- Inadequate protection of sensitive operations.
- Missing abuse-prevention mechanisms.
- Failure to consider unusual user behaviour.
- Inadequate security architecture.

### Example

Imagine an online payment platform that allows users to submit payment requests.

If the original design does not include proper transaction verification, duplicate-request protection, or limits on sensitive operations, the application may be vulnerable to abuse.

The problem begins with the absence of appropriate security requirements.

### Security Impact

- Business logic abuse.
- Financial losses.
- Unauthorised operations.
- Exposure of sensitive information.
- Weak application security architecture.

### Prevention

- Include security requirements during planning.
- Conduct threat modelling.
- Apply secure design principles.
- Define security boundaries and trust relationships.
- Consider misuse and abuse scenarios.
- Perform architecture and design reviews.
- Use secure development lifecycle practices.

---

## 11. A07:2025 – Authentication Failures

### Definition

Authentication Failures occur when an application does not properly verify the identity of users or maintain secure authentication and session management.

Authentication is the process of confirming that a user is who they claim to be.

It is different from authorisation, which determines what an authenticated user is allowed to do.

### Common Causes

- Weak password policies.
- Inadequate protection against automated login attempts.
- Poor session management.
- Insecure password recovery processes.
- Failure to implement appropriate multi-factor authentication.
- Weak session expiration controls.
- Improper handling of authentication tokens.

### Example

Imagine an application that allows users to access their accounts using only a password.

If the application does not provide adequate protection against repeated login attempts or credential stuffing, accounts may be exposed to unauthorised access.

### Security Impact

- Account takeover.
- Unauthorised access to private information.
- Identity impersonation.
- Compromise of user accounts.
- Unauthorised activities within the application.

### Prevention

- Use secure authentication mechanisms.
- Implement multi-factor authentication where appropriate.
- Store passwords securely.
- Apply rate limiting and other automated attack protections.
- Use secure session management.
- Regenerate session identifiers after authentication.
- Implement secure account recovery procedures.

---

## 12. A08:2025 – Software or Data Integrity Failures

### Definition

Software or Data Integrity Failures occur when an application does not properly verify the integrity and trustworthiness of software, code, updates, or data.

Integrity means ensuring that information and software remain accurate, complete, and protected against unauthorised modification.

Applications should not automatically trust software components or data simply because they originate from an external source or are delivered through an automated process.

### How It Happens

- Installing unverified software components.
- Accepting untrusted data without proper validation.
- Insecure software update mechanisms.
- Failure to verify downloaded software.
- Insecure deserialization.
- Trusting software build artifacts without integrity checks.

### Example

A software application automatically downloads updates but does not verify whether the update package has been digitally signed by a trusted publisher.

If the update mechanism is compromised, the application may install an unauthorised or modified update.

### Security Impact

- Execution of unauthorised code.
- Modification of application data.
- Compromise of application functionality.
- Loss of software integrity.
- Introduction of malicious components.

### Prevention

- Verify software signatures.
- Use trusted software distribution channels.
- Validate data before processing it.
- Secure software update mechanisms.
- Protect development and deployment pipelines.
- Apply integrity verification to important software artifacts.
- Avoid unsafe deserialization of untrusted data.

---

## 13. A09:2025 – Security Logging and Alerting Failures

### Definition

Security Logging and Alerting Failures occur when an application does not properly record important security events, detect suspicious activities, or generate appropriate alerts.

Logging involves recording activities and events that occur within an application or system.

Alerting involves notifying the responsible security personnel or monitoring systems when specific events require attention.

Both are important for identifying and responding to security incidents.

### Important Security Events to Record

Examples include:

- Successful and failed login attempts.
- Password reset activities.
- Access control violations.
- Administrative activities.
- Changes to important application settings.
- Suspicious account activities.
- Unexpected application behaviour.

### Example

Imagine a banking application that does not properly record failed login attempts or generate alerts when unusual authentication activity occurs.

Suspicious activities may continue without being detected promptly.

### Security Impact

- Delayed incident detection.
- Difficulty investigating security incidents.
- Reduced visibility into suspicious activities.
- Increased time required to respond to attacks.
- Inability to establish an accurate incident timeline.

### Prevention

- Implement centralised security logging.
- Monitor important application events.
- Configure meaningful security alerts.
- Protect log files from unauthorised modification.
- Avoid recording passwords and sensitive authentication secrets.
- Establish incident response procedures.
- Regularly review monitoring and alerting configurations.

---

## 14. A10:2025 – Mishandling of Exceptional Conditions

### Definition

Mishandling of Exceptional Conditions occurs when an application fails to properly manage unexpected situations, errors, unusual inputs, or abnormal operating conditions.

Applications should be designed to handle failures safely.

When exceptional conditions are not properly managed, an application may expose sensitive information, enter an insecure state, or behave in an unexpected way.

### Common Causes

- Improper error handling.
- Failure to validate unusual conditions.
- Inconsistent application state.
- Incorrect handling of failed transactions.
- Logic errors.
- Failure to manage resource exhaustion.
- Systems that fail open instead of failing securely.

### Understanding Fail Open and Fail Secure

**Fail Open**

A system fails open when a security mechanism allows access or an operation to continue after encountering an error.

This may expose resources that should remain protected.

**Fail Secure**

A system fails securely when an error causes the application to maintain or return to a protected state.

For example, if an access-control service becomes unavailable, the application should not automatically grant access to protected information.

### Example

Imagine an online payment application that encounters an error while processing a transaction.

If the application does not correctly handle the failed transaction, it may leave the transaction in an inconsistent state.

This can create problems with payment records and application integrity.

### Security Impact

- Unexpected application behaviour.
- Exposure of sensitive technical information.
- Inconsistent database records.
- Unauthorised access under failure conditions.
- Service disruption.
- Incorrect transaction processing.

### Prevention

- Implement secure error-handling mechanisms.
- Avoid exposing sensitive technical information in error messages.
- Validate exceptional conditions.
- Use secure defaults.
- Maintain consistent transaction states.
- Apply appropriate timeout and resource-management controls.
- Test how the application behaves when components fail.

---

## 15. The Importance of Secure Web Application Development

Understanding the OWASP Top 10 is important, but organisations should also apply security throughout the entire software development lifecycle.

Security should not be treated as a final activity performed only after an application has been developed.

Developers and security professionals should work together to identify risks, implement appropriate controls, and continuously evaluate application security.

Important practices include:

1. Secure coding.
2. Threat modelling.
3. Authentication and authorisation testing.
4. Input validation.
5. Secure configuration management.
6. Dependency management.
7. Encryption and data protection.
8. Security logging and monitoring.
9. Regular vulnerability assessments.
10. Continuous security improvement.

## 16. The Role of a Penetration Tester in OWASP Top 10

A penetration tester evaluates the security of applications by identifying and validating weaknesses within an authorised testing environment.

The OWASP Top 10 provides a useful foundation for understanding areas that should be considered during web application security assessments.

A penetration tester should understand:

- How access control is implemented.
- How authentication and session management work.
- How applications process user input.
- How databases interact with web applications.
- How sensitive information is protected.
- How application configurations affect security.
- How third-party dependencies introduce risks.
- How security events are recorded and monitored.
- How applications behave under unexpected conditions.

A professional assessment should be performed only with explicit permission and within an agreed scope.

The objective is to identify security weaknesses, document their impact, and recommend appropriate remediation.

## 17. Conclusion

The OWASP Top 10 provides an important foundation for understanding web application security.

It highlights major risks that may affect applications, their infrastructure, their users, and the information they process.

Understanding these risks helps cybersecurity professionals recognise common weaknesses, evaluate application security, and recommend effective protective measures.

For anyone pursuing a career in web application security or penetration testing, knowledge of the OWASP Top 10 is an important starting point.

However, learning these categories should be combined with practical experience, secure coding knowledge, application architecture, networking fundamentals, and continuous security research.

## 18. References

- OWASP Top 10:2025 – https://owasp.org/Top10/
- OWASP Top 10 Introduction – https://top10.owasp.org/2025/0x00_2025-Introduction/
- OWASP Developer Guide – https://devguide.owasp.org/en/02-foundations/05-top-ten/
- OWASP Foundation – https://owasp.org/



