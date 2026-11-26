# Authentication and Access Control

## 1. Introduction

Authentication and access control are essential components of information security. They help organisations verify user identities, prevent unauthorised access and ensure that users can only perform actions permitted by their assigned privileges.

Authentication verifies the identity of a user, while access control determines which resources and operations that user is permitted to access.

## 2. Identification, Authentication and Authorisation

These three concepts work together to regulate access to information systems.

| Concept | Definition | Example |
|---|---|---|
| Identification | Claiming an identity | Entering a username |
| Authentication | Verifying a claimed identity | Providing a password |
| Authorisation | Determining permitted access | Viewing an assigned academic record |

Authentication establishes who a user is, while authorisation determines what that user is allowed to do.

## 3. The AAA Security Framework

AAA is a framework used to manage and monitor access to information systems. It consists of three components:

### 3.1 Authentication

The process of verifying the identity of a user, device or system before access is granted.

### 3.2 Authorisation

The process of determining which resources and operations an authenticated user is permitted to access.

### 3.3 Accounting

The recording and monitoring of user activities, including login attempts, access events and administrative actions.

**Example:** When a student accesses a university portal, the system verifies their identity, checks their assigned permissions and records relevant account activities.

## 4. Authentication Factors

Authentication factors are categories of evidence used to verify a user's identity. They are commonly grouped into three categories.

### 4.1 Something You Know

Information known by the legitimate user.

Examples:
- Password
- Personal Identification Number (PIN)
- Passphrase

### 4.2 Something You Have

A physical or digital item possessed by the user.

Examples:
- Security token
- Smart card
- Smartphone used for authentication
- Hardware security key

### 4.3 Something You Are

Physical or behavioural characteristics used to verify identity.

Examples:
- Fingerprint recognition
- Facial recognition
- Iris recognition
- Voice recognition

## 5. Two-Factor Authentication and Multi-Factor Authentication

**Two-Factor Authentication (2FA)** requires exactly two different authentication factors to verify a user's identity.

**Multi-Factor Authentication (MFA)** requires two or more different authentication factors.

Examples include:
- Password and fingerprint.
- Password and an authenticator application code.
- Password and a physical security key.

Using two passwords does not constitute MFA because both belong to the same authentication factor category.

MFA improves account security by requiring additional evidence of identity, reducing dependence on a single authentication method.

## 6. Access Control

Access control refers to the mechanisms and policies used to regulate who can access information, systems and other resources.

Its purpose is to prevent unauthorised access and ensure that users receive permissions appropriate to their responsibilities.

### 6.1 Access Control Models

**Discretionary Access Control (DAC)**

The owner of a resource determines who can access it and what permissions they receive.

**Mandatory Access Control (MAC)**

Access is governed by centrally enforced security policies and classifications. Users cannot independently change these permissions.

**Role-Based Access Control (RBAC)**

Permissions are assigned according to a user's organisational role.

Example: A lecturer receives different permissions from those assigned to a student.

**Attribute-Based Access Control (ABAC)**

Access decisions are based on attributes associated with the user, resource or environment.

Examples include:
- User role
- Location
- Device security status
- Resource type
- Time of access

## 7. Principle of Least Privilege

The Principle of Least Privilege (PoLP) states that users should receive only the minimum permissions necessary to perform their assigned responsibilities.

For example, a student using a university portal should not automatically receive administrator privileges.

Applying this principle helps to:
- Reduce unauthorised access.
- Limit the impact of compromised accounts.
- Prevent unnecessary administrative privileges.
- Improve overall system security.

## 8. Common Authentication Threats

Authentication systems can be targeted by several threats designed to obtain credentials or gain unauthorised access.

| Threat | Description |
|---|---|
| Brute-Force Attack | Repeated attempts to guess a password. |
| Credential Stuffing | Using previously exposed username and password combinations against other services. |
| Password Spraying | Trying a small number of commonly used passwords against multiple accounts. |
| Phishing | Deceiving users into revealing their login credentials. |
| Session Hijacking | Illegitimately taking control of an authenticated user session. |

### 8.1 Security Measures

Organisations can reduce authentication risks through the following measures:

- Enforcing Multi-Factor Authentication.
- Encouraging strong and unique passwords.
- Applying login rate limits.
- Using secure password-hashing algorithms with unique salts.
- Monitoring suspicious login activities.
- Educating users about phishing.
- Implementing secure session management.

## 9. Password Security

Passwords are widely used as authentication credentials and must be protected against unauthorised disclosure.

Secure systems should never store passwords as ordinary readable text. Instead, they should use dedicated password-hashing algorithms to protect stored credentials.

**Password Hashing:** The process of transforming a password into a derived value that can be used for verification without storing the original password.

**Salt:** Random data added to a password before hashing. It helps ensure that identical passwords produce different stored hash values.

Examples of modern password-hashing algorithms include:
- Argon2id
- bcrypt
- scrypt

## 10. University-Based Case Study

Consider a university portal with three categories of users:

| User | Permitted Access |
|---|---|
| Students | View their personal academic records. |
| Lecturers | Upload results for assigned courses. |
| Administrators | Manage student accounts and portal records. |

The portal requires users to authenticate before access is granted. Permissions are assigned according to each user's responsibilities, while important account activities are recorded.

This arrangement demonstrates several security concepts:

- **Authentication:** Verifying the identity of each user.
- **Authorisation:** Restricting access according to assigned permissions.
- **Accounting:** Recording user activities.
- **Role-Based Access Control:** Assigning permissions according to organisational roles.
- **Least Privilege:** Providing only the permissions required for each responsibility.

## 11. Technical Terminology

| Term | Definition |
|---|---|
| Credential | Information used to verify identity. |
| Authentication | Verification of a claimed identity. |
| Authorisation | Determination of permitted access. |
| Biometrics | Identity verification using physical or behavioural characteristics. |
| MFA | Authentication using multiple different factors. |
| Access Control | Regulation of access to resources. |
| Privilege | Permission to perform a particular action. |
| Session | A period of interaction between a user and a system. |
| Password Hashing | Transforming a password into a derived value for verification. |
| Salt | Random data added before password hashing. |

## 12. Conclusion

Authentication and access control are fundamental to protecting information systems. Authentication verifies user identities, while authorisation ensures that users can only access resources permitted by their assigned privileges.

The AAA framework, authentication factors, Multi-Factor Authentication, access control models and Principle of Least Privilege provide important foundations for managing access securely.

Understanding these concepts is essential for cybersecurity professionals responsible for protecting systems, networks and sensitive information.

