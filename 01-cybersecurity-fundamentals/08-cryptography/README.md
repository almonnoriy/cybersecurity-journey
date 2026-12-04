# Cryptography Fundamentals

## 1. Introduction

Cryptography is a fundamental area of cybersecurity concerned with protecting information through mathematical techniques and cryptographic algorithms.

It helps organisations protect sensitive data, secure digital communications, verify identities and maintain information integrity.

Cryptographic techniques are widely used in banking systems, websites, messaging applications, computer networks and data storage.

## 2. Fundamentals of Cryptography

Cryptography protects information by transforming it into a form that prevents unauthorised individuals from understanding it. It uses mathematical algorithms and cryptographic keys to perform operations such as encryption, decryption and digital signing.

### 2.1 Important Cryptographic Terms

| Term | Definition |
|---|---|
| Plaintext | Original readable information before encryption. |
| Ciphertext | Information produced after encryption. |
| Encryption | The process of converting plaintext into ciphertext. |
| Decryption | The process of recovering plaintext from ciphertext. |
| Cipher | An algorithm used to perform cryptographic operations. |
| Cryptographic Key | Information used by a cryptographic algorithm to perform a cryptographic operation. |

## 3. How Encryption Works

Encryption converts readable information into ciphertext using a cryptographic algorithm and an appropriate key.

The general process involves:

1. Starting with readable information (plaintext).
2. Applying an encryption algorithm and cryptographic key.
3. Producing encrypted information (ciphertext).
4. Using the appropriate decryption process and key to recover the original information.

Encryption helps maintain confidentiality by making protected information unreadable to individuals who do not possess the required decryption key.

## 4. Types of Encryption

Modern encryption is generally divided into two major categories.

### 4.1 Symmetric Encryption

Symmetric encryption is a cryptographic method that uses the same secret key for both encryption and decryption.

The communicating parties must have access to the same secret key and protect it from unauthorised disclosure.

**Example:**
- Advanced Encryption Standard (AES).

**Advantages:**
- Generally fast.
- Efficient for encrypting large amounts of data.
- Widely used in file encryption and network security.

**Limitation:**

The secret key must be distributed securely. If an unauthorised individual obtains the key, they may be able to decrypt information protected with it.

### 4.2 Asymmetric Encryption

Asymmetric cryptography uses two mathematically related keys:

- **Public Key:** Can be shared with other parties.
- **Private Key:** Must remain confidential and under the owner's control.

For confidentiality, a sender can encrypt information using the recipient's public key. The recipient then uses the corresponding private key to decrypt it.

Asymmetric cryptography also supports digital signatures, where a private key is used to sign information and the corresponding public key is used to verify the signature.

**Examples:**
- RSA.
- Elliptic Curve Cryptography (ECC).

**Advantages:**
- Supports secure key establishment.
- Enables digital signatures.
- Helps establish trust in digital communications.

**Limitation:**

Asymmetric cryptographic operations are generally more computationally expensive than symmetric encryption.

### 4.3 Symmetric vs Asymmetric Encryption

| Feature | Symmetric Encryption | Asymmetric Encryption |
|---|---|---|
| Keys | One shared secret key | Public and private key pair |
| Speed | Generally faster | Generally slower |
| Key distribution | Secret key must be shared securely | Public key can be distributed openly |
| Examples | AES | RSA, ECC |
| Applications | File and data encryption | Key establishment and digital signatures |

In practice, many secure communication systems combine both methods. Asymmetric cryptography helps establish or exchange keys, while symmetric encryption protects the actual communication.

## 5. Cryptographic Hashing

Hashing is the process of converting input data into a fixed-length output known as a hash value or message digest.

Unlike encryption, cryptographic hashing is designed as a one-way process. It is not intended to be reversed to recover the original information.

### 5.1 Characteristics of Cryptographic Hashing

1. **Deterministic:** The same input produces the same hash when processed using the same algorithm.
2. **Fixed-Length Output:** The hash has a length determined by the algorithm, regardless of the input size.
3. **Preimage Resistance:** It should be computationally impractical to determine the original input from its hash.
4. **Collision Resistance:** It should be difficult to find two different inputs that produce the same hash.
5. **Avalanche Effect:** A small change in the input should produce a significantly different hash output.

### 5.2 Common Hashing Algorithms

| Algorithm | Description |
|---|---|
| MD5 | An older hashing algorithm that is unsuitable for security-sensitive collision-resistant applications. |
| SHA-1 | An older algorithm no longer recommended for collision-resistant security applications. |
| SHA-256 | A member of the SHA-2 family that produces a 256-bit hash. |
| SHA-512 | A member of the SHA-2 family that produces a 512-bit hash. |
| SHA-3 | A family of modern cryptographic hash functions. |

**Password Security:** Ordinary fast hashing algorithms such as SHA-256 should not be used alone for password storage. Dedicated password-hashing algorithms such as Argon2id, bcrypt and scrypt are designed to make password guessing more expensive.

## 6. Encryption vs Hashing

Encryption and hashing serve different security purposes.

| Feature | Encryption | Hashing |
|---|---|---|
| Purpose | Protecting confidentiality | Supporting integrity verification and password verification |
| Output | Ciphertext | Hash value |
| Reversibility | Reversible with the appropriate decryption key | Designed as a one-way process |
| Keys | Uses cryptographic keys | Ordinary cryptographic hash functions do not require secret keys |
| Applications | File and communication protection | Integrity checking and password verification |

## 7. Digital Signatures

A digital signature is a cryptographic mechanism used to verify the authenticity and integrity of digital information.

It uses a private key to create a signature and the corresponding public key to verify it.

Digital signatures commonly work by applying a cryptographic hash function to the information and signing the resulting digest with the signer's private key.

### 7.1 Importance of Digital Signatures

- Help verify that information was signed using a particular private key.
- Help detect unauthorised modifications to signed information.
- Support authentication of the signer when the public key is reliably associated with their identity.
- Provide evidence that a particular signing key was used.

Digital signatures are commonly used in software distribution, electronic documents and secure communications.

**Important:** Digital signatures do not automatically encrypt the information being signed. Their primary purposes are authenticity and integrity verification.

## 8. Digital Certificates

A digital certificate is an electronic document that associates an identity with a public key.

Certificates are commonly issued and digitally signed by trusted Certificate Authorities (CAs).

They help individuals, browsers and computer systems establish trust in public keys.

For example, when accessing a website through HTTPS, a digital certificate helps a browser verify the website's identity and establish a trusted connection, provided the certificate and its validation chain are accepted.

## 9. Public Key Infrastructure (PKI)

Public Key Infrastructure (PKI) is a collection of technologies, policies, roles and procedures used to manage public-key cryptography and digital certificates.

### 9.1 Major Components of PKI

**Certificate Authority (CA)**

A trusted entity responsible for issuing and digitally signing certificates.

**Registration Authority (RA)**

An entity that helps verify the identity of individuals or organisations requesting digital certificates.

**Digital Certificate**

An electronic document that associates an identity with a public key.

**Public and Private Keys**

Mathematically related cryptographic keys used for operations such as encryption, decryption and digital signatures.

**Certificate Revocation**

The process of invalidating a certificate before its scheduled expiration when it should no longer be trusted.

### 9.2 Importance of PKI

- Supports secure website communications.
- Helps establish trust between systems.
- Supports digital identity verification.
- Enables the issuance and management of digital certificates.
- Supports secure organisational communications.

## 10. Applications of Cryptography in Cybersecurity

| Application | Purpose |
|---|---|
| HTTPS Websites | Protecting information exchanged between browsers and websites. |
| Online Banking | Protecting sensitive financial communications and transactions. |
| Messaging Applications | Securing communications through encryption. |
| Password Storage | Protecting stored password verification data using dedicated password-hashing algorithms. |
| Digital Signatures | Verifying the authenticity and integrity of digital information. |
| File Encryption | Protecting stored information from unauthorised access. |
| Virtual Private Networks (VPNs) | Protecting network communications through encrypted connections. |

## 11. Common Cryptographic Risks

Although cryptography provides important security protections, weaknesses in its design, implementation or management can introduce vulnerabilities.

Common risks include:

- Using weak or outdated cryptographic algorithms.
- Poor cryptographic key management.
- Exposure or inappropriate reuse of secret keys.
- Incorrect implementation of cryptographic systems.
- Expired, revoked or untrusted digital certificates.
- Using unsuitable hashing methods for password storage.
- Weak random number generation.

### 11.1 Cryptographic Security Best Practices

Organisations should follow these practices to maintain effective cryptographic security:

- Use modern, trusted and appropriately configured cryptographic algorithms.
- Protect private and secret keys against unauthorised access.
- Implement secure key-generation, storage, rotation and revocation procedures.
- Avoid outdated algorithms such as MD5 and SHA-1 for security-sensitive collision-resistant applications.
- Use HTTPS to protect sensitive website communications.
- Use dedicated password-hashing algorithms for password storage.
- Monitor certificate validity and renewal.
- Keep cryptographic software and systems updated.
- Use secure random number generation.

## 12. Practical University Scenario

Consider a university that introduces an online student portal where students can access academic records and submit sensitive information.

The university implements cryptographic security measures to protect the portal and its users.

These measures include:

1. **HTTPS:** Protects communications between students' browsers and the university portal.
2. **Data Encryption:** Protects sensitive stored information against unauthorised disclosure.
3. **Password Hashing:** Protects stored password verification data.
4. **Digital Certificates:** Help browsers verify the identity of the university portal.
5. **Digital Signatures:** Help verify the authenticity and integrity of important electronic documents.

This scenario demonstrates how cryptography supports confidentiality, integrity and authenticity within an educational institution.

## 13. Technical Terminology

| Term | Definition |
|---|---|
| Cryptography | The practice of protecting information using mathematical techniques. |
| Plaintext | Original readable information. |
| Ciphertext | Information produced through encryption. |
| Encryption | Conversion of plaintext into ciphertext. |
| Decryption | Recovery of plaintext from ciphertext. |
| Cryptographic Key | Information used by a cryptographic algorithm. |
| Symmetric Encryption | Encryption using one shared secret key. |
| Asymmetric Cryptography | Cryptography using a public and private key pair. |
| Hashing | Producing a fixed-length digest from input data. |
| Digital Signature | A cryptographic mechanism for authenticity and integrity verification. |
| Digital Certificate | An electronic document associating an identity with a public key. |
| PKI | Infrastructure used to manage public keys and digital certificates. |
| Certificate Authority | A trusted entity that issues and signs digital certificates. |

## 14. Conclusion

Cryptography is a fundamental component of modern cybersecurity. It provides techniques for protecting confidential information, maintaining data integrity and establishing trust in digital communications.

Understanding symmetric encryption, asymmetric cryptography, hashing, digital signatures and Public Key Infrastructure provides a strong foundation for further studies in network security, application security and information protection.

---

**Learning Source:** Hackviser Academy – Cryptography Fundamentals
