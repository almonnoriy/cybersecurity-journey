# Network Fundamentals: Complete Beginner's Guide

> **Training Source:** Hackviser – Network Fundamentals  
> **Learning Path:** Certified Cybersecurity Foundations (CORE)  
> **Documentation Type:** Personal Learning Notes  
> **Level:** Beginner  
>
> These notes introduce computer networking from the fundamentals to intermediate concepts, providing the knowledge required to understand network communication, administration and cybersecurity.

---

## Table of Contents

1. Introduction to Computer Networking
2. Types of Networks
3. Network Cables, Connectors and Wireless Media
4. Networking Devices
5. Network Topologies
6. Communication Modes and Types
7. Computer Network Models
8. The OSI Model
9. The TCP/IP Model
10. Network Protocols and Ports
11. IP Addresses and MAC Addresses
12. IP Subnetting
13. Essential Networking Commands
14. Networking in Cybersecurity
15. Quick Revision Cheat Sheet
16. Self-Assessment Questions
17. Further Learning and Practice

---

# 1. Introduction to Computer Networking

## 1.1 Definition of a Computer Network

A **computer network** is a collection of two or more interconnected devices that communicate and share information or resources through wired or wireless connections.

These devices may include computers, smartphones, servers, printers, routers, security cameras and other network-enabled equipment.

A device connected to a network is commonly referred to as a **node**. A device that sends or receives network communication is also called a host, depending on the context.

## 1.2 Importance of Computer Networks

Computer networks make communication and resource sharing possible.

| Purpose | Example |
|---|---|
| Information sharing | Sending messages through WhatsApp |
| Resource sharing | Multiple computers using one network printer |
| Remote access | Accessing a website hosted on a remote server |
| Communication | Video conferencing and email |
| Centralised storage | A university storing student records on a central server |
| Collaboration | Employees sharing documents across an organisation |

## 1.3 Understanding Client-Server Architecture

Client-server architecture is a networking model in which one device requests a service while another device provides it.

- **Client:** A device or application that requests information or services.
- **Server:** A computer or application that provides requested information or services.

**Example:**

When someone opens a website:

1. The browser acts as the client.
2. The browser sends a request to the web server.
3. The server processes the request.
4. The server sends the requested information back.
5. The browser displays the website.

**Analogy:** A customer requests food from a restaurant, and the kitchen prepares and provides the order.

## 1.4 Basic Components of a Network

A computer network consists of several essential components:

1. **Network devices:** Computers, smartphones, servers and printers.
2. **Transmission media:** The physical or wireless medium through which data travels.
3. **Networking hardware:** Routers, switches, access points and other intermediary devices.
4. **Protocols:** Communication rules that enable devices to exchange information.
5. **Network addressing:** Identifiers such as IP and MAC addresses that help devices communicate.

## 1.5 How Data Travels Across a Network

Data is generally divided into smaller units before transmission.

Depending on the networking layer, these units are called segments, datagrams, packets or frames.

A packet or frame contains control information and, where applicable, a portion of the actual data.

The receiving device processes the information and reconstructs the original data when required.

**Example:** When downloading a file, the information is transmitted through multiple smaller units rather than necessarily travelling as one enormous block.

---

# 2. Types of Networks

Networks can be classified according to their geographical coverage, purpose and architecture.

## 2.1 Personal Area Network (PAN)

A PAN connects personal devices within a very small geographical area, usually around one individual.

**Examples:**
- Connecting wireless earbuds to a smartphone.
- Connecting a smartwatch to a mobile phone.
- Sharing a connection between personal devices.

## 2.2 Local Area Network (LAN)

A LAN connects devices within a limited geographical area, such as a home, office, school or laboratory.

**Characteristics:**
- Covers a relatively small area.
- Usually provides high-speed communication.
- Commonly managed by an individual or organisation.
- Uses Ethernet and Wi-Fi technologies.

**Example:** A university computer laboratory where several computers connect to the same network.

## 2.3 Metropolitan Area Network (MAN)

A MAN connects multiple networks across a city or metropolitan region.

**Example:** An organisation connecting its offices across different locations within the same city.

## 2.4 Wide Area Network (WAN)

A WAN connects networks across large geographical distances, including different cities, countries and continents.

**Examples:**
- A bank connecting branches in different countries.
- An international organisation connecting its offices.
- The Internet, which is the world's largest interconnected network of networks.

## 2.5 Other Networking Types

| Type | Full Meaning | Explanation |
|---|---|---|
| WLAN | Wireless Local Area Network | A LAN that uses wireless communication, commonly Wi-Fi |
| CAN | Campus Area Network | Connects networks across a university or organisational campus |
| SAN | Storage Area Network | Provides dedicated network access to storage resources |
| VPN | Virtual Private Network | Creates an encrypted connection across an existing network |
| Intranet | Internal Private Network | A network or collection of services accessible within an organisation |
| Extranet | Extended Private Network | Provides authorised external parties with controlled access to organisational resources |
| Internet | Global Network | A worldwide collection of interconnected networks |

## 2.6 Comparison of PAN, LAN, MAN and WAN

| Feature | PAN | LAN | MAN | WAN |
|---|---|---|---|---|
| Coverage | Personal space | Building | City | Countries and continents |
| Example | Bluetooth | Office network | City network | Internet |
| Ownership | Individual | Individual or organisation | Organisation or provider | Multiple organisations |
| Typical use | Personal communication | Local resource sharing | Regional connectivity | Long-distance connectivity |

## 2.7 Peer-to-Peer vs Client-Server Networks

These are two common network architectures.

| Feature | Peer-to-Peer | Client-Server |
|---|---|---|
| Architecture | Devices communicate and share resources directly | Clients request services from central servers |
| Management | Usually decentralised | Usually centralised |
| Cost | Generally inexpensive for small setups | Requires server infrastructure |
| Security management | Can become difficult as the network grows | Centralised management is possible |
| Example | Two computers sharing files | A company web server |

---

# 3. Network Cables, Connectors and Wireless Media

Network communication requires a transmission medium through which information can travel.

Transmission media are divided into two major categories:

- **Guided media:** Data travels through a physical medium.
- **Unguided media:** Data travels wirelessly through electromagnetic signals.

## 3.1 Guided Transmission Media

### A. Twisted-Pair Cable

Twisted-pair cable is one of the most commonly used Ethernet transmission media.

It contains eight copper conductors arranged into four twisted pairs.

The twisting helps reduce electromagnetic interference and crosstalk between wire pairs.

**Characteristics:**
- Commonly used in LAN environments.
- Supports Ethernet communication.
- Usually terminated with an 8P8C connector, commonly called RJ45.
- A standard Ethernet copper channel can support a maximum length of approximately 100 metres, depending on the Ethernet category and installation requirements.

### Types of Twisted-Pair Cable

| Type | Full Meaning | Description |
|---|---|---|
| UTP | Unshielded Twisted Pair | Does not contain additional metallic shielding |
| STP | Shielded Twisted Pair | Uses shielding to reduce electromagnetic interference |

### Ethernet Cable Categories

| Category | Typical Capability | Common Application |
|---|---|---|
| Cat5e | 1 Gbps up to 100 metres | Home and office networks |
| Cat6 | 1 Gbps up to 100 metres; 10 Gbps over shorter distances | Modern LAN installations |
| Cat6a | 10 Gbps up to 100 metres | Enterprise networks |
| Cat7 | Designed for high-speed shielded Ethernet applications | Specialised installations |
| Cat8 | 25/40 Gbps over shorter distances, typically up to 30 metres | Data centres |

*Note: Actual performance depends on cable specifications, installation quality, equipment and supported Ethernet standards. Cat7 is not a standardised TIA category in the same way as Cat6 and Cat6a.*

### Straight-Through and Crossover Cables

| Cable Type | Description | Traditional Application |
|---|---|---|
| Straight-through | Both ends use the same wiring standard | Connecting a computer to a switch |
| Crossover | Transmit and receive pairs are crossed | Connecting similar devices directly |

Modern Ethernet equipment commonly supports **Auto-MDIX**, which automatically detects and adjusts the connection requirements.

Two common Ethernet wiring standards are:

- T568A
- T568B

### B. Coaxial Cable

Coaxial cable contains a central copper conductor surrounded by insulation, metallic shielding and an external protective jacket.

**Common applications:**
- Cable television.
- Cable broadband internet.
- Radio-frequency communication.

**Common connectors:** F-type and BNC.

### C. Fibre-Optic Cable

Fibre-optic cables transmit information through pulses of light rather than electrical signals.

They contain very thin strands of glass or plastic.

**Advantages:**
- Supports high data transmission speeds.
- Suitable for long-distance communication.
- Resistant to electromagnetic interference.
- Can provide greater difficulty for undetected physical interception than ordinary copper cabling.

**Disadvantages:**
- Installation can be expensive.
- Requires specialised equipment.
- Some fibre types and connectors require careful handling.

### Types of Fibre-Optic Cable

| Feature | Single-Mode Fibre | Multi-Mode Fibre |
|---|---|---|
| Core | Very small | Larger |
| Light source | Laser | LED or VCSEL |
| Distance | Long distances | Shorter distances |
| Common application | Telecommunications and ISP infrastructure | Buildings and data centres |

Common fibre connectors include LC, SC and ST.

## 3.2 Network Connectors

| Connector | Main Application |
|---|---|
| RJ45 (commonly called 8P8C) | Ethernet networking |
| RJ11 | Telephone connections |
| USB | General device connectivity |
| HDMI | Audio and video transmission |
| VGA | Older video connections |
| F-type | Coaxial cable connections |
| BNC | Coaxial and specialised signal connections |
| LC / SC / ST | Fibre-optic connections |

**Important distinction:**

- RJ45 is commonly associated with Ethernet cables.
- RJ11 is commonly associated with telephone cables.
- HDMI and VGA are video connectors.
- USB is a general-purpose device connector.

## 3.3 Wireless Transmission Media

Wireless networking transmits information through electromagnetic waves, including radio waves.

| Technology | Common Application |
|---|---|
| Wi-Fi | Wireless local area networking |
| Bluetooth | Connecting personal devices |
| NFC | Short-range contactless communication |
| Cellular networks | Mobile internet using 4G and 5G |
| Satellite communication | Connectivity over large geographical areas |

### Wi-Fi Standards

| IEEE Standard | Wi-Fi Generation | Frequency Bands |
|---|---|---|
| 802.11b | Legacy | 2.4 GHz |
| 802.11g | Legacy | 2.4 GHz |
| 802.11n | Wi-Fi 4 | 2.4 / 5 GHz |
| 802.11ac | Wi-Fi 5 | 5 GHz |
| 802.11ax | Wi-Fi 6 / 6E | 2.4 / 5 / 6 GHz |

**Understanding Wi-Fi frequencies:**

- **2.4 GHz:** Generally offers better coverage through obstacles but experiences more interference.
- **5 GHz:** Usually provides higher performance over shorter distances.
- **6 GHz:** Offers additional wireless spectrum, supported by compatible Wi-Fi 6E and newer equipment.

The maximum advertised speeds of Wi-Fi standards are theoretical and differ from actual user experience.

## 3.4 Wired vs Wireless Networking

| Feature | Wired | Wireless |
|---|---|---|
| Connection | Physical cable | Radio signals |
| Stability | Generally more stable | Can fluctuate |
| Mobility | Limited by cable | Greater mobility |
| Interference | Less affected by radio interference | Can experience wireless interference |
| Security | Requires physical or network access to intercept | Requires appropriate wireless encryption and access controls |

---

# 4. Networking Devices

Networking devices enable communication, forwarding, connectivity and traffic management.

They can be divided into:

1. End devices.
2. Intermediary devices.

## 4.1 End Devices

End devices are the source or destination of network communication.

Examples include:
- Computers.
- Smartphones.
- Servers.
- Printers.
- Network cameras.

## 4.2 Intermediary Devices

Intermediary devices connect networks and forward or manage traffic.

### A. Network Interface Card (NIC)

A NIC is a hardware component that enables a device to communicate over a network.

It can provide:
- Wired Ethernet connectivity.
- Wireless Wi-Fi connectivity.
- A MAC address used in local network communication.

### B. Modem

Modem stands for **Modulator-Demodulator**.

It converts signals between the format used by the local networking equipment and the transmission technology provided by an internet service provider.

Different broadband technologies may use different equipment, such as cable modems or fibre-optic ONTs.

### C. Hub

A hub is a basic networking device that operates at OSI Layer 1 (Physical Layer).

When a hub receives incoming signals, it repeats them through its other ports.

**Characteristics:**
- Does not examine MAC addresses.
- Does not make intelligent forwarding decisions.
- All connected devices share the same collision domain.
- Inefficient compared with modern switches.

Hubs are largely obsolete in modern Ethernet networks.

### D. Switch

A network switch primarily operates at OSI Layer 2 (Data Link Layer).

It connects devices within a LAN and uses MAC addresses to forward Ethernet frames.

**How a switch works:**

1. It receives an Ethernet frame.
2. It examines the source MAC address.
3. It learns which port the source device is connected to.
4. It checks its MAC address table for the destination.
5. It forwards the frame through the appropriate port when the destination is known.

**Important characteristics:**
- Reduces unnecessary traffic compared with a hub.
- Each switch port forms a separate collision domain.
- Supports efficient communication within a LAN.
- Managed switches can support VLANs and network monitoring.

Some switches also support Layer 3 routing.

### E. Router

A router primarily operates at OSI Layer 3 (Network Layer).

Its main purpose is to connect different IP networks and forward packets towards their destinations.

**Functions include:**
- Routing packets.
- Maintaining routing tables.
- Connecting LANs to WANs.
- Supporting NAT.
- Providing DHCP services on many home networks.

A typical home router may combine several functions, including a router, switch, wireless access point and sometimes a modem.

### F. Wireless Access Point (AP)

A wireless access point allows wireless devices to connect to a wired network using Wi-Fi.

For example, it enables smartphones and laptops to communicate with other devices on an office LAN.

### G. Firewall

A firewall is a hardware or software security system that monitors and controls network traffic according to defined security rules.

It can allow or block traffic based on information such as:
- Source and destination IP addresses.
- Port numbers.
- Network protocols.
- Connection state.

### H. Repeater

A repeater regenerates or retransmits signals to extend communication distance.

### I. Bridge

A bridge connects network segments and forwards or filters frames using MAC addresses.

Modern switches provide similar functionality with multiple ports.

### J. Gateway

A gateway provides a connection between different networks or systems.

A **default gateway** is the next-hop device a host normally sends traffic to when the destination is outside its local network.

### K. Additional Networking and Security Devices

| Device | Function |
|---|---|
| IDS | Detects suspicious network activity |
| IPS | Detects and can actively prevent suspicious network activity |
| Proxy Server | Acts as an intermediary between clients and other servers |
| Load Balancer | Distributes incoming traffic across multiple servers |
| VPN Gateway | Manages secure VPN connections |

## 4.3 Hub vs Switch vs Router

| Feature | Hub | Switch | Router |
|---|---|---|---|
| OSI Layer | 1 | Primarily 2 | Primarily 3 |
| Main information | Signals/bits | MAC addresses | IP addresses |
| Main function | Repeats signals | Forwards frames | Routes packets |
| Network connection | Local segment | LAN devices | Different networks |
| Forwarding | Repeats to other ports | Selects appropriate port | Selects next hop |

**Key point:** A hub repeats signals, a switch forwards frames and a router forwards packets between networks.

---

# 5. Network Topologies

## 5.1 Definition

Network topology refers to the physical or logical arrangement of devices and connections within a computer network.

There are two major forms:

- **Physical topology:** The actual arrangement of cables, devices and connections.
- **Logical topology:** The way information flows through the network.

## 5.2 Bus Topology

In a bus topology, multiple devices connect to a shared communication cable called the backbone.

**Advantages:**
- Requires relatively little cabling.
- Simple for small, basic installations.

**Disadvantages:**
- Failure of the main backbone can disrupt the entire network.
- Performance can decrease as network traffic increases.
- Troubleshooting can be difficult.

## 5.3 Star Topology

In a star topology, all devices connect to a central networking device, usually a switch.

**Advantages:**
- Easy to add or remove devices.
- Failure of one individual cable generally affects only its connected device.
- Easier troubleshooting.
- Common in modern LAN environments.

**Disadvantage:**

Failure of the central switch can disrupt the connected devices.

## 5.4 Ring Topology

In a ring topology, devices are connected in a circular arrangement.

Each device connects to neighbouring devices.

**Advantages:**
- Can provide organised data transmission.
- Some ring technologies use controlled access methods.

**Disadvantages:**
- A connection failure can disrupt a traditional single ring.
- Expanding the network can be difficult.

## 5.5 Mesh Topology

In a mesh topology, devices have multiple connections to other devices.

There are two forms:

**Full Mesh:** Every device connects directly to every other device.

The formula for calculating the number of links is:

Number of links = n(n − 1) / 2

For example, five devices require:

5 × 4 / 2 = 10 links.

**Partial Mesh:** Only selected devices have multiple direct connections.

**Advantages:**
- Provides alternative communication paths.
- Can offer high reliability.
- Reduces dependence on a single connection.

**Disadvantages:**
- Can be expensive.
- Requires more connections and management.

## 5.6 Tree Topology

Tree topology uses a hierarchical arrangement of devices and interconnected star networks.

A central or root device connects to lower-level networking devices, which then connect to end devices.

It is commonly used in larger organisational networks.

## 5.7 Hybrid Topology

A hybrid topology combines two or more different network topologies.

For example, an organisation may combine star and partial mesh arrangements.

## 5.8 Topology Comparison

| Topology | Structure | Main Advantage | Main Disadvantage |
|---|---|---|---|
| Bus | Shared backbone | Simple structure | Backbone failure |
| Star | Central device | Easy management | Central device dependency |
| Ring | Circular | Organised transmission | Connection failure |
| Mesh | Multiple paths | High redundancy | High cost |
| Tree | Hierarchical | Scalable structure | Root-level dependency |
| Hybrid | Combination | Flexible design | More complex management |

---

# 6. Communication Modes and Types

Network communication can be classified according to the direction of data transmission and the number of intended recipients.

## 6.1 Transmission Modes

### Simplex

Communication occurs in only one direction.

Example: A traditional television broadcast.

### Half-Duplex

Communication can occur in both directions, but only one direction at a time.

Example: A walkie-talkie.

### Full-Duplex

Communication occurs in both directions simultaneously.

Example: A full-duplex telephone conversation.

| Mode | Direction | Example |
|---|---|---|
| Simplex | One direction only | Traditional broadcast |
| Half-Duplex | Both directions, one at a time | Walkie-talkie |
| Full-Duplex | Both directions simultaneously | Telephone conversation |

## 6.2 Communication Types

### Unicast

One sender communicates with one specific receiver.

Example: A computer requesting a webpage from a web server.

### Broadcast

One sender communicates with all devices within a broadcast domain.

Example: An ARP request in an IPv4 LAN.

### Multicast

One sender communicates with a selected group of receivers.

Example: Multicast video distribution.

### Anycast

Data is sent to one of several devices or servers sharing the same destination address, with routing directing it towards an appropriate destination.

Example: Some DNS and content delivery services.

**Important:** IPv6 does not use broadcast addressing. It uses multicast for comparable group communication functions.

---

# 7. Computer Network Models

## 7.1 Why Are Network Models Important?

Computer networking involves many different technologies and processes, including:

- Physical connections.
- Data transmission.
- Addressing.
- Routing.
- Error detection.
- Application communication.

Managing all these functions as one large system would be difficult.

Network models solve this problem by dividing communication into smaller functional layers.

## 7.2 Benefits of Layered Networking

1. **Simplification:** Divides complex networking processes into manageable components.
2. **Standardisation:** Encourages compatibility between different manufacturers.
3. **Troubleshooting:** Makes it easier to identify where communication problems occur.
4. **Flexibility:** Individual technologies can change without requiring the entire system to be redesigned.
5. **Interoperability:** Allows different devices and operating systems to communicate.

## 7.3 Two Important Network Models

The two models commonly studied are:

- **OSI Model:** Contains seven layers and serves as a reference model for understanding networking.
- **TCP/IP Model:** Contains four commonly recognised layers and represents the architecture of Internet communication.

## 7.4 Encapsulation and Decapsulation

**Encapsulation** is the process of adding protocol-related information as data moves down the networking layers before transmission.

**Decapsulation** is the process of processing and removing the corresponding protocol information as data moves up the layers at the receiving device.

The general process is:

Sender:

Application Data → Transport Segment → Network Packet → Data Link Frame → Bits

Receiver:

Bits → Frame → Packet → Segment → Application Data

## 7.5 Protocol Data Units (PDUs)

A Protocol Data Unit is the name given to the data at a particular networking layer.

| Layer | PDU |
|---|---|
| Application | Data |
| Presentation | Data |
| Session | Data |
| Transport | Segment (TCP) / Datagram (UDP) |
| Network | Packet |
| Data Link | Frame |
| Physical | Bits |

---

# 8. The OSI Model (Seven Layers)

## 8.1 Introduction

OSI stands for **Open Systems Interconnection**.

It is a seven-layer reference model developed by the International Organization for Standardization (ISO).

The model explains how data communication can be organised into seven functional layers.

The layers are numbered from Layer 7 to Layer 1.

**Memory technique (Top to Bottom):**

All People Seem To Need Data Processing.

- Application
- Presentation
- Session
- Transport
- Network
- Data Link
- Physical

## 8.2 Layer 7: Application Layer

The Application Layer provides network services and interfaces that applications use to communicate over a network.

**Functions:**
- Provides access to network services.
- Supports application-level communication.
- Enables applications to request and exchange information.

**Examples of protocols:**
- HTTP
- HTTPS
- FTP
- SMTP
- DNS
- DHCP
- SSH
- IMAP
- POP3

**Example:** A web browser uses HTTP or HTTPS to request information from a web server.

## 8.3 Layer 6: Presentation Layer

The Presentation Layer is responsible for representing information in a format that the receiving system can understand.

**Functions:**
- Data formatting.
- Data translation.
- Encryption and decryption.
- Data compression and decompression.

Examples include JPEG image encoding and common data-format conversions.

TLS provides encryption for network communication, although in modern networking implementations it does not always correspond neatly to a separate OSI Presentation Layer.

## 8.4 Layer 5: Session Layer

The Session Layer manages communication sessions between applications.

**Functions:**
- Establishing sessions.
- Maintaining sessions.
- Terminating sessions.
- Managing synchronisation and checkpoints in applicable protocols.

Example: Managing an application communication session between two systems.

## 8.5 Layer 4: Transport Layer

The Transport Layer provides communication between applications running on different devices.

It uses port numbers to identify application endpoints.

**Functions:**
- Segmentation and reassembly.
- End-to-end communication.
- Flow control.
- Error detection.
- Reliable and ordered delivery when using TCP.

**Important protocols:**
- TCP
- UDP

**PDU:** Segment for TCP and datagram for UDP.

## 8.6 Layer 3: Network Layer

The Network Layer handles logical addressing and routing between different networks.

**Functions:**
- IP addressing.
- Packet forwarding.
- Routing.
- Path selection.

**Examples:**
- IPv4
- IPv6
- ICMP
- IPsec

**Networking devices:** Routers and Layer 3 switches.

**PDU:** Packet.

## 8.7 Layer 2: Data Link Layer

The Data Link Layer provides communication across a local network link.

**Functions:**
- Frame creation.
- MAC addressing.
- Media access control.
- Error detection.
- Local frame delivery.

It contains two commonly described sublayers:

- Logical Link Control (LLC).
- Media Access Control (MAC).

**Technologies:**
- Ethernet.
- Wi-Fi (IEEE 802.11).
- PPP.
- VLAN tagging (IEEE 802.1Q).

**Networking devices:** Switches and bridges.

**PDU:** Frame.

*Note: ARP performs address resolution between IPv4 addressing and local link-layer addressing. Its exact placement in layered models is often described differently.*

## 8.8 Layer 1: Physical Layer

The Physical Layer is responsible for transmitting raw bits through a physical or wireless medium.

**Functions:**
- Electrical signalling.
- Optical signalling.
- Radio transmission.
- Physical connectors and cabling.
- Signal timing and transmission characteristics.

Examples include:
- Ethernet cables.
- Fibre-optic cables.
- RJ45 connectors.
- Wireless radio signals.
- Repeaters and hubs.

**PDU:** Bits.

## 8.9 OSI Model Summary

| Layer | Name | Main Responsibility | PDU |
|---|---|---|---|
| 7 | Application | Network services for applications | Data |
| 6 | Presentation | Data representation and transformation | Data |
| 5 | Session | Session management | Data |
| 4 | Transport | Application-to-application delivery | Segment/Datagram |
| 3 | Network | IP addressing and routing | Packet |
| 2 | Data Link | Frames and MAC addressing | Frame |
| 1 | Physical | Transmission of bits | Bits |

## 8.10 Practical Example: Accessing a Website

When a user accesses a secure website, networking functions can be understood through the OSI model:

1. **Application:** The browser creates an HTTP request.
2. **Presentation:** Data representation and encryption functions are handled.
3. **Session:** Application communication sessions are managed.
4. **Transport:** TCP or another transport mechanism provides communication. A conventional HTTPS connection over TCP uses port 443.
5. **Network:** IP addresses identify the source and destination.
6. **Data Link:** Frames are prepared for transmission across the local network.
7. **Physical:** Bits are transmitted through cables or wireless signals.

The receiving system processes the information through the corresponding networking layers.

---

# 9. The TCP/IP Model (Four Layers)

## 9.1 Introduction

The TCP/IP model describes the architecture and protocols used for communication across interconnected networks, including the Internet.

TCP/IP stands for **Transmission Control Protocol/Internet Protocol**.

The commonly taught model contains four layers:

1. Application.
2. Transport.
3. Internet.
4. Network Access.

## 9.2 Relationship Between OSI and TCP/IP

| TCP/IP Layer | Corresponding OSI Layers |
|---|---|
| Application | Application, Presentation, Session |
| Transport | Transport |
| Internet | Network |
| Network Access | Data Link, Physical |

The TCP/IP model combines some functions that the OSI model describes as separate layers.

## 9.3 Application Layer

This layer combines the functions of OSI Layers 5, 6 and 7.

It provides the protocols and services used by network applications.

**Examples:**
- HTTP and HTTPS.
- FTP and SFTP.
- SMTP.
- DNS.
- DHCP.
- SSH.
- SNMP.
- NTP.

## 9.4 Transport Layer

The Transport Layer provides communication between applications through transport protocols and port numbers.

Its two major protocols are TCP and UDP.

### TCP: Transmission Control Protocol

TCP is a connection-oriented transport protocol that provides reliable, ordered delivery of data.

**Characteristics:**
- Establishes connections.
- Uses acknowledgements.
- Retransmits data when necessary.
- Maintains data ordering.
- Provides flow control.

### UDP: User Datagram Protocol

UDP is a connectionless transport protocol that sends datagrams without establishing a TCP-style connection.

**Characteristics:**
- Low protocol overhead.
- Does not guarantee delivery.
- Does not guarantee ordering.
- Does not provide TCP-style retransmission.

UDP is useful where low latency or application-controlled delivery behaviour is important.

### TCP vs UDP

| Feature | TCP | UDP |
|---|---|---|
| Full Name | Transmission Control Protocol | User Datagram Protocol |
| Connection | Connection-oriented | Connectionless |
| Delivery | Reliable delivery mechanism | No delivery guarantee |
| Ordering | Preserves byte-stream order | No ordering guarantee |
| Overhead | Higher | Lower |
| Common Applications | Web, email, SSH, file transfer | Streaming, gaming, DNS queries |

*Neither protocol is universally faster in every situation. Actual performance depends on the application, network conditions and protocol implementation.*

## 9.5 TCP Three-Way Handshake

TCP establishes a connection through a process called the three-way handshake.

The three stages are:

1. **SYN:** The client requests a connection.
2. **SYN-ACK:** The server acknowledges the request and responds.
3. **ACK:** The client acknowledges the response.

After the handshake, the TCP connection can exchange application data.

**Important terms:**

- SYN = Synchronise.
- ACK = Acknowledgement.
- FIN = Finish.

## 9.6 Internet Layer

The Internet Layer handles logical addressing and packet delivery between networks.

**Major protocols:**

| Protocol | Function |
|---|---|
| IPv4 | Provides 32-bit logical addressing |
| IPv6 | Provides 128-bit logical addressing |
| ICMP | Supports network error reporting and diagnostics |
| ARP | Resolves IPv4 addresses into local MAC addresses |
| IGMP | Manages IPv4 multicast group membership |
| IPsec | Provides security services for IP communication |

IP is a connectionless, best-effort protocol. It does not independently guarantee that packets will arrive successfully or in order.

Reliable delivery can be provided by higher-layer protocols such as TCP.

## 9.7 Network Access Layer

The Network Access Layer combines the functions of the OSI Physical and Data Link Layers.

It handles communication across the local network medium.

**Examples:**
- Ethernet.
- Wi-Fi.
- Fibre-optic transmission.
- PPP.

Its responsibilities include framing, local addressing and physical transmission.

## 9.8 OSI vs TCP/IP

| Feature | OSI | TCP/IP |
|---|---|---|
| Layers | 7 | 4 |
| Nature | Reference model | Practical protocol architecture |
| Main purpose | Understanding and troubleshooting communication | Supporting real network communication |
| Application functions | Three separate layers | Combined Application Layer |
| Development | ISO | DARPA/US Department of Defense research |

---

# 10. Network Protocols and Ports

## 10.1 What Is a Network Protocol?

A network protocol is a set of agreed rules that defines how devices communicate and exchange information.

Protocols determine how information is formatted, transmitted, received and interpreted.

Examples include TCP, UDP, HTTP, HTTPS, DNS and IP.

## 10.2 What Is a Port Number?

A port number is a logical identifier used by transport protocols to distinguish communication endpoints and applications.

An IP address identifies a network interface or destination host, while a port identifies the relevant transport-layer endpoint.

**Analogy:**

- IP address = Building address.
- Port number = Office number inside the building.

Port numbers range from 0 to 65535.

### Port Number Ranges

| Range | Classification |
|---|---|
| 0–1023 | Well-known ports |
| 1024–49151 | Registered ports |
| 49152–65535 | Dynamic/private ports |

TCP and UDP maintain separate port-number spaces.

A network socket is commonly identified by an IP address, transport protocol and port number.

## 10.3 Common Network Protocols and Ports

| Protocol | Default Port | Transport | Purpose |
|---|---|---|---|
| FTP | 20/21 | TCP | File transfer |
| SSH | 22 | TCP | Secure remote access |
| SFTP | 22 | TCP | File transfer over SSH |
| Telnet | 23 | TCP | Remote terminal access |
| SMTP | 25 | TCP | Email transfer between mail servers |
| DNS | 53 | UDP/TCP | Domain name resolution |
| DHCP | 67/68 | UDP | Automatic network configuration |
| TFTP | 69 | UDP | Simple file transfer |
| HTTP | 80 | TCP | Web communication |
| POP3 | 110 | TCP | Email retrieval |
| NTP | 123 | UDP | Time synchronisation |
| IMAP | 143 | TCP | Email access and synchronisation |
| SNMP | 161/162 | UDP | Network monitoring and management |
| LDAP | 389 | TCP/UDP | Directory services |
| HTTPS | 443 | TCP or UDP, depending on HTTP version | Secure web communication |
| SMB | 445 | TCP | File and printer sharing |
| MySQL | 3306 | TCP | Database communication |
| RDP | 3389 | TCP/UDP | Remote Desktop |
| PostgreSQL | 5432 | TCP | Database communication |

**Important corrections and distinctions:**

- SMTP commonly uses port 587 for message submission and port 465 for implicit TLS.
- DNS primarily uses UDP but also uses TCP in relevant circumstances.
- SFTP is an SSH-based file transfer protocol; it is different from FTPS.
- HTTPS commonly operates over TCP using HTTP/1.1 or HTTP/2, while HTTP/3 uses QUIC over UDP.
- POP3 does not necessarily delete messages from the server; this depends on configuration.

## 10.4 Important Application Protocols

### A. DNS (Domain Name System)

DNS translates domain names into information such as IP addresses.

Humans find names such as `google.com` easier to remember than numerical IP addresses.

**Example:**

A user enters `google.com` into a browser. The device uses DNS resolution to discover the appropriate IP address before establishing communication with the destination.

### B. DHCP (Dynamic Host Configuration Protocol)

DHCP automatically provides network configuration information to devices.

It commonly supplies:

- IP address.
- Subnet mask or prefix.
- Default gateway.
- DNS server addresses.

### DHCP DORA Process

DORA represents the four main stages of the initial DHCP address allocation process.

1. **Discover:** The client searches for DHCP servers.
2. **Offer:** A DHCP server offers network configuration.
3. **Request:** The client requests the offered configuration.
4. **Acknowledge:** The server confirms the assignment.

### C. HTTP and HTTPS

**HTTP (Hypertext Transfer Protocol)** is used for communication between web clients and web servers.

**HTTPS (Hypertext Transfer Protocol Secure)** uses HTTP with TLS security to protect communication.

HTTPS helps provide:
- Encryption.
- Data integrity.
- Server authentication through digital certificates.

### D. Email Protocols

| Protocol | Main Purpose |
|---|---|
| SMTP | Sending and transferring email |
| POP3 | Retrieving email |
| IMAP | Accessing and synchronising email stored on a server |

### E. FTP and SFTP

FTP is a protocol used to transfer files across networks.

Traditional FTP does not encrypt its authentication credentials or transferred data.

SFTP provides file transfer functionality over SSH, protecting communication through encryption.

### F. SSH and Telnet

Both protocols provide remote command-line access.

| SSH | Telnet |
|---|---|
| Encrypted communication | Plain-text communication by default |
| More secure | Insecure for sensitive information |
| Commonly uses port 22 | Commonly uses port 23 |

SSH is preferred for secure remote administration.

### G. ICMP

ICMP stands for Internet Control Message Protocol.

It supports network diagnostics and error reporting.

Tools such as `ping` use ICMP Echo Request and Echo Reply messages in common diagnostic operations.

### H. NAT (Network Address Translation)

NAT allows network devices using private IP addresses to communicate with external networks through address translation.

A common example is a home router allowing multiple devices to share one public IPv4 address.

---

# 11. IP Addresses and MAC Addresses

## 11.1 Introduction

Devices need addressing information to communicate across networks.

Two important addressing concepts are:

- MAC addresses.
- IP addresses.

They serve different purposes at different networking layers.

## 11.2 MAC Address

MAC stands for **Media Access Control**.

A MAC address is a link-layer identifier associated with a network interface.

A traditional Ethernet MAC address is 48 bits long and is commonly represented using hexadecimal notation.

Example:

`00:1A:2B:3C:4D:5E`

### Characteristics

- Commonly associated with a network interface.
- Used for local link-layer communication.
- Typically represented using 12 hexadecimal digits.
- Can be modified or spoofed through software in some environments.
- Some devices use randomised MAC addresses for privacy.

### MAC Address Structure

A conventional 48-bit MAC address contains:

- The first 24 bits: commonly associated with the manufacturer through an Organizationally Unique Identifier (OUI).
- The remaining 24 bits: used for the interface identifier assigned within the relevant address allocation.

The broadcast MAC address is:

`FF:FF:FF:FF:FF:FF`

It represents all devices on the relevant local Ethernet broadcast domain.

## 11.3 IP Address

IP stands for **Internet Protocol**.

An IP address is a logical network address used to identify an interface and support communication across interconnected IP networks.

Two major IP versions are:

- IPv4.
- IPv6.

## 11.4 IPv4 Addressing

IPv4 uses 32-bit addresses.

They are normally written as four decimal numbers separated by dots.

Example:

`192.168.1.25`

Each section is called an octet and contains eight bits.

Each octet has a value between 0 and 255.

The total theoretical IPv4 address space is:

2³² = 4,294,967,296 addresses.

### Binary Representation

An IPv4 address can be represented in binary.

Example:

`192.168.1.25`

Binary:

`11000000.10101000.00000001.00011001`

### Network and Host Portions

An IPv4 address can contain two logical parts:

1. **Network portion:** Identifies the network.
2. **Host portion:** Identifies an address within that network.

The subnet mask or prefix length determines how the address is divided.

## 11.5 Subnet Mask

A subnet mask identifies which bits of an IPv4 address belong to the network portion and which belong to the host portion.

In a conventional subnet mask:

- Binary 1 represents the network portion.
- Binary 0 represents the host portion.

| Subnet Mask | CIDR Prefix |
|---|---|
| 255.0.0.0 | /8 |
| 255.255.0.0 | /16 |
| 255.255.255.0 | /24 |

### CIDR Notation

CIDR stands for **Classless Inter-Domain Routing**.

It represents the network prefix using a slash followed by the number of network bits.

Example:

`192.168.1.25/24`

This indicates that the first 24 bits represent the network prefix.

## 11.6 Traditional IPv4 Address Classes

Historically, IPv4 addresses were divided into classes.

| Class | First Octet | Traditional Default Mask | Purpose |
|---|---|---|---|
| A | 1–126 | /8 | Large networks |
| B | 128–191 | /16 | Medium networks |
| C | 192–223 | /24 | Smaller networks |
| D | 224–239 | Not applicable | Multicast |
| E | 240–255 | Not applicable | Reserved/experimental |

The 127.0.0.0/8 range is reserved for loopback.

**Important:** Classful addressing is largely historical. Modern networks use CIDR and variable-length prefixes.

## 11.7 Public and Private IP Addresses

### Public IP Address

A public IP address is globally routable within the public Internet, subject to routing and filtering policies.

### Private IP Address

A private IP address is used within private networks and is not directly routed across the public Internet.

### Private IPv4 Ranges

| Range | CIDR |
|---|---|
| 10.0.0.0 – 10.255.255.255 | 10.0.0.0/8 |
| 172.16.0.0 – 172.31.255.255 | 172.16.0.0/12 |
| 192.168.0.0 – 192.168.255.255 | 192.168.0.0/16 |

These ranges are defined by RFC 1918.

## 11.8 Special IPv4 Addresses

| Address | Meaning |
|---|---|
| 127.0.0.1 | Common IPv4 loopback address |
| 0.0.0.0 | Unspecified address; also used in certain network configurations |
| 169.254.0.0/16 | Link-local addressing range |
| 255.255.255.255 | Limited broadcast address |
| Network address | Identifies a subnet |
| Broadcast address | Identifies all hosts in an IPv4 subnet |

### APIPA

APIPA stands for Automatic Private IP Addressing.

When a device using IPv4 automatic configuration cannot obtain an address from DHCP, it may assign itself an address in the `169.254.0.0/16` range.

## 11.9 Static and Dynamic IP Addresses

| Static IP | Dynamic IP |
|---|---|
| Manually configured or reserved | Automatically assigned, commonly through DHCP |
| Intended to remain consistent | May change over time |
| Common for certain servers and infrastructure | Common for ordinary client devices |

## 11.10 IPv6 Addressing

IPv6 was developed to provide a much larger address space and improve IP network scalability.

**Characteristics:**
- Uses 128-bit addresses.
- Written in hexadecimal.
- Uses colons as separators.
- Supports address auto-configuration.
- Does not use broadcast addressing.

Example:

`2001:0db8:85a3:0000:0000:8a2e:0370:7334`

A shortened representation is:

`2001:db8:85a3::8a2e:370:7334`

The `::` notation replaces one consecutive sequence of zero-valued groups.

IPv6 provides approximately 3.4 × 10³⁸ possible addresses.

Its loopback address is:

`::1`

IPv6 supports IPsec, although IPsec use is not mandatory for every IPv6 connection.

## 11.11 Difference Between MAC and IP Addresses

| Feature | MAC Address | IP Address |
|---|---|---|
| Layer | Data Link | Network |
| Type | Link-layer identifier | Logical address |
| Common size | 48 bits | IPv4: 32 bits; IPv6: 128 bits |
| Assignment | Commonly assigned to the interface by manufacturer | Network administrator or automatic configuration |
| Main purpose | Local link communication | Communication across IP networks |
| Can change? | Yes | Yes |

## 11.12 ARP (Address Resolution Protocol)

ARP is used in IPv4 networks to discover the MAC address associated with a known IPv4 address on the local network.

**Example:**

A computer wants to communicate with `192.168.1.1`.

The process:

1. The computer checks its ARP cache.
2. If the mapping is unavailable, it sends an ARP request.
3. The request asks which device owns `192.168.1.1`.
4. The appropriate device responds with its MAC address.
5. The computer stores the mapping temporarily in its ARP cache.

When communicating with a device outside the local subnet, the computer resolves the MAC address of its default gateway instead of trying to resolve the remote device's MAC address.

Routers replace the link-layer frame information at each routed hop while forwarding the IP packet towards its destination.

---

# 12. IP Subnetting

## 12.1 Definition

Subnetting is the process of dividing a larger IP network into smaller logical networks called subnets.

It is an important networking skill used in network design, administration and cybersecurity.

## 12.2 Why Is Subnetting Important?

Subnetting provides several benefits:

1. **Efficient address allocation:** Helps avoid unnecessary IP address waste.
2. **Network organisation:** Separates devices into logical groups.
3. **Reduced broadcast domains:** Limits local broadcast traffic.
4. **Security:** Supports network segmentation and access control.
5. **Simplified management:** Makes networks easier to organise and troubleshoot.

## 12.3 Important Subnetting Terms

| Term | Explanation |
|---|---|
| Network Address | Identifies a particular subnet |
| Broadcast Address | Identifies all hosts in an IPv4 subnet |
| Usable Host Range | Addresses available for ordinary host assignment |
| Subnet Mask | Defines network and host portions |
| Prefix Length | Number of network bits |
| Host Bits | Number of bits available for host addressing |

## 12.4 Essential Subnetting Formulas

For ordinary IPv4 subnets that have separate network and broadcast addresses:

**Host bits:**

32 − Prefix Length

**Total addresses:**

2^(Host Bits)

**Usable host addresses:**

2^(Host Bits) − 2

The subtraction accounts for the network and broadcast addresses.

*Special cases exist, including /31 point-to-point networks and /32 host routes.*

## 12.5 Common CIDR Reference Table

| CIDR | Subnet Mask | Host Bits | Total Addresses | Usable Hosts |
|---|---|---:|---:|---:|
| /8 | 255.0.0.0 | 24 | 16,777,216 | 16,777,214 |
| /16 | 255.255.0.0 | 16 | 65,536 | 65,534 |
| /24 | 255.255.255.0 | 8 | 256 | 254 |
| /25 | 255.255.255.128 | 7 | 128 | 126 |
| /26 | 255.255.255.192 | 6 | 64 | 62 |
| /27 | 255.255.255.224 | 5 | 32 | 30 |
| /28 | 255.255.255.240 | 4 | 16 | 14 |
| /29 | 255.255.255.248 | 3 | 8 | 6 |
| /30 | 255.255.255.252 | 2 | 4 | 2 |
| /31 | 255.255.255.254 | 1 | 2 | 2 for point-to-point use |

## 12.6 Understanding Block Size

Block size is used to identify the network boundaries within an IPv4 subnet.

For the interesting octet:

Block Size = 256 − Subnet Mask Value

Example:

A subnet mask of `255.255.255.224` has:

256 − 224 = 32

Therefore, its network boundaries increase in blocks of 32.

## 12.7 Worked Example 1: Find the Network Information

**Question:** Find the subnet mask, network address, broadcast address and usable host range for:

`10.10.1.3/16`

**Step 1: Identify the subnet mask.**

A /16 prefix means the first 16 bits belong to the network.

Subnet mask:

`255.255.0.0`

**Step 2: Find the network address.**

Keep the first two octets and set the host portion to zero.

Network address:

`10.10.0.0`

**Step 3: Find the broadcast address.**

Set all host bits to one.

Broadcast address:

`10.10.255.255`

**Step 4: Find the usable range.**

`10.10.0.1 – 10.10.255.254`

**Step 5: Calculate usable hosts.**

Host bits = 32 − 16 = 16.

2¹⁶ − 2 = 65,534 usable hosts.

## 12.8 Worked Example 2: /24 Network

**Question:** Find the network information for:

`192.168.1.77/24`

| Information | Result |
|---|---|
| Subnet Mask | 255.255.255.0 |
| Network Address | 192.168.1.0 |
| Broadcast Address | 192.168.1.255 |
| First Usable Address | 192.168.1.1 |
| Last Usable Address | 192.168.1.254 |
| Usable Hosts | 254 |

## 12.9 Worked Example 3: Dividing a /24 Network into Four Equal Subnets

**Task:** Divide `192.168.10.0/24` into four equal subnets.

**Step 1: Calculate the borrowed bits.**

We need four subnets.

2² = 4.

Therefore, borrow two host bits.

New prefix:

24 + 2 = /26.

**Step 2: Determine the subnet mask.**

`255.255.255.192`

**Step 3: Calculate the block size.**

256 − 192 = 64.

**Step 4: Identify the four subnets.**

| Subnet | Network Address | Usable Range | Broadcast |
|---|---|---|---|
| 1 | 192.168.10.0/26 | .1 – .62 | .63 |
| 2 | 192.168.10.64/26 | .65 – .126 | .127 |
| 3 | 192.168.10.128/26 | .129 – .190 | .191 |
| 4 | 192.168.10.192/26 | .193 – .254 | .255 |

Each subnet supports 62 usable host addresses.

## 12.10 Worked Example 4: Dividing a /27 Network into Four Subnets

**Task:** Divide `192.168.5.0/27` into four equal subnets and identify the third subnet's network address.

**Step 1: Identify the original network size.**

A /27 network contains:

2⁵ = 32 addresses.

The original range is:

`192.168.5.0 – 192.168.5.31`

**Step 2: Borrow two bits.**

Four subnets require two additional network bits.

27 + 2 = /29.

**Step 3: Calculate the block size.**

A /29 subnet contains:

2³ = 8 addresses.

**Step 4: Identify the subnets.**

| Subnet | Network Address | Address Block |
|---|---|---|
| 1 | 192.168.5.0/29 | .0 – .7 |
| 2 | 192.168.5.8/29 | .8 – .15 |
| 3 | 192.168.5.16/29 | .16 – .23 |
| 4 | 192.168.5.24/29 | .24 – .31 |

**Answer:**

The third subnet's network address is:

`192.168.5.16/29`

## 12.11 Quick Subnetting Method

A useful procedure for solving many IPv4 subnetting problems is:

1. Identify the CIDR prefix.
2. Calculate the host bits.
3. Determine the number of addresses.
4. Identify the relevant subnet mask.
5. Calculate the block size.
6. Find the correct network boundary.
7. Determine the broadcast address.
8. Calculate the usable host range.

**Example:**

`172.16.45.130/26`

- Subnet mask: 255.255.255.192.
- Block size: 256 − 192 = 64.
- Network boundaries: 0, 64, 128, 192.
- Network address: 172.16.45.128.
- Broadcast address: 172.16.45.191.
- Usable range: 172.16.45.129 – 172.16.45.190.

## 12.12 VLSM (Variable Length Subnet Masking)

VLSM allows different subnets within a larger network to use different prefix lengths.

This helps allocate IP addresses according to the requirements of individual network segments.

**Example:**

A department with 50 devices may need a larger subnet than a point-to-point connection between two routers.

VLSM allows these networks to receive appropriately sized address ranges rather than using identical subnet sizes.

---

# 13. Essential Networking Commands

Networking commands help administrators and security professionals inspect network configurations, test connectivity and troubleshoot communication problems.

The following commands are useful on Windows and Linux systems.

| Command | Platform | Purpose |
|---|---|---|
| `ipconfig` | Windows | Displays IP configuration |
| `ipconfig /all` | Windows | Displays detailed network configuration |
| `ip a` | Linux | Displays network interfaces and IP addresses |
| `ifconfig` | Linux | Older interface configuration command |
| `ping` | Both | Tests network reachability |
| `tracert` | Windows | Displays the route towards a destination |
| `traceroute` | Linux | Displays the route towards a destination |
| `nslookup` | Both | Performs DNS queries |
| `dig` | Linux | Performs detailed DNS queries |
| `arp -a` | Both | Displays the ARP cache |
| `netstat -an` | Both | Displays network connections and listening endpoints |
| `ss -tuln` | Linux | Displays listening TCP and UDP sockets |
| `route print` | Windows | Displays the routing table |
| `ip route` | Linux | Displays routing information |
| `curl` | Both | Transfers data using supported protocols |
| `wget` | Both | Retrieves resources from the network |
| `hostname` | Both | Displays the system hostname |

## 13.1 Practical Connectivity Tests

The following commands can be used in your own computer or authorised laboratory.

**Test 1: Test the local network stack**

```bash
ping 127.0.0.1
```

This tests the IPv4 loopback interface.

**Test 2: Test your default gateway**

```bash
ping 192.168.1.1
```

Replace the example address with your actual default gateway.

**Test 3: Test external IP connectivity**

```bash
ping 8.8.8.8
```

This tests whether an external IP address responds to ICMP Echo Requests.

**Test 4: Test DNS resolution**

```bash
ping google.com
```

This tests name resolution and attempts to reach the resolved destination.

**Important troubleshooting note:**

If an external IP responds but a domain name does not resolve, DNS may be the problem.

However, a failed ping does not automatically mean a device is offline. Firewalls and network policies can block ICMP traffic.

---

# 14. Networking in Cybersecurity

## 14.1 Why Networking Matters in Cybersecurity

Networking is one of the most important foundations of cybersecurity.

Computers, servers, applications and security systems communicate through networks. Understanding how this communication works helps security professionals identify vulnerabilities, investigate suspicious activity and protect information systems.

Networking knowledge is particularly important in:

- Penetration testing.
- Security Operations Centre (SOC) analysis.
- Network security.
- Incident response.
- Digital forensics.
- Vulnerability assessment.
- Cloud security.

## 14.2 Networking Concepts and Their Security Relevance

| Networking Concept | Cybersecurity Relevance |
|---|---|
| Hub | Shared traffic can expose information to connected devices |
| Switch | MAC address manipulation and ARP-related threats |
| Router | Routing security and network access control |
| ARP | ARP spoofing and local network impersonation |
| MAC Address | MAC spoofing and weaknesses in MAC-based filtering |
| DHCP | Rogue DHCP server threats |
| DNS | DNS spoofing, cache poisoning and DNS tunnelling |
| TCP | Connection abuse and denial-of-service risks |
| Open Ports | Potentially exposed services and attack surfaces |
| HTTP and FTP | Unencrypted communication can expose sensitive information |
| Subnetting | Network segmentation and access control |
| VLANs | Separation of network traffic |
| NAT | Address translation and network boundary considerations |
| Firewall | Network traffic filtering and security enforcement |
| Wi-Fi | Wireless access security and encryption |
| OSI Model | Understanding network attacks and defensive controls across different layers |

## 14.3 Important Network Security Concepts

### A. Network Sniffing

Network sniffing involves observing and capturing network traffic for analysis.

It can be used legitimately for:
- Network troubleshooting.
- Security monitoring.
- Incident investigation.
- Protocol analysis.

It can also create privacy and security risks when traffic is captured without authorisation.

### B. ARP Spoofing

ARP spoofing is a technique in which false ARP information is introduced into a local network.

It can cause devices to associate an incorrect MAC address with an IPv4 address.

This may enable traffic interception or disruption.

### C. DNS Spoofing

DNS spoofing involves providing false DNS information so that users or systems are directed towards an incorrect destination.

### D. Denial-of-Service (DoS)

A denial-of-service attack attempts to make a system or network service unavailable to legitimate users.

One example is a SYN flood, which abuses TCP connection-establishment behaviour.

### E. Port Exposure

Network services listen on specific ports to receive communication.

Unnecessary or improperly secured exposed services can increase an organisation's attack surface.

Security professionals therefore identify and assess exposed services as part of authorised security assessments.

### F. Network Segmentation

Network segmentation divides a larger network into smaller sections.

For example, an organisation may separate:

- Human Resources.
- Finance.
- Administration.
- Guest Wi-Fi.
- Server infrastructure.

This helps restrict unnecessary communication and reduce the potential spread of security incidents.

### G. Secure Communication

Protocols such as HTTPS, SSH and SFTP protect information through encryption.

Using secure protocols helps prevent unauthorised parties from reading sensitive information during transmission.

## 14.4 Defensive Networking Practices

Organisations can improve network security through:

1. Using strong Wi-Fi encryption such as WPA2 or WPA3.
2. Implementing appropriate firewall rules.
3. Disabling unnecessary network services.
4. Keeping network devices updated.
5. Using network segmentation.
6. Monitoring network traffic.
7. Using secure remote administration protocols.
8. Restricting access to sensitive network resources.
9. Maintaining accurate network documentation.
10. Regularly reviewing network configurations.

---

# 15. Quick Revision Cheat Sheet

## Network Types

- PAN: Personal Area Network.
- LAN: Local Area Network.
- MAN: Metropolitan Area Network.
- WAN: Wide Area Network.

## Networking Devices

- Hub: Repeats signals to other ports.
- Switch: Forwards frames using MAC addresses.
- Router: Routes packets using IP addresses.
- Modem: Converts signals for the relevant ISP access technology.
- Access Point: Provides wireless network connectivity.
- Firewall: Controls network traffic according to security rules.

## Transmission Media

- Twisted Pair: Common Ethernet cabling.
- Coaxial: Cable television and broadband.
- Fibre Optic: Uses light for data transmission.
- Wireless: Uses electromagnetic signals.

## Network Topologies

- Bus.
- Star.
- Ring.
- Mesh.
- Tree.
- Hybrid.

## Communication Modes

- Simplex: One direction.
- Half-Duplex: Both directions, one at a time.
- Full-Duplex: Both directions simultaneously.

## Communication Types

- Unicast: One sender to one receiver.
- Broadcast: One sender to all devices in a broadcast domain.
- Multicast: One sender to a selected group.
- Anycast: One sender to an appropriate destination among several.

## OSI Model (Layer 7 to Layer 1)

1. Application.
2. Presentation.
3. Session.
4. Transport.
5. Network.
6. Data Link.
7. Physical.

## TCP/IP Model

1. Application.
2. Transport.
3. Internet.
4. Network Access.

## TCP vs UDP

- TCP: Connection-oriented, reliable and ordered.
- UDP: Connectionless, lower overhead, no delivery guarantee.

## Common Ports

| Port | Protocol |
|---|---|
| 21 | FTP |
| 22 | SSH/SFTP |
| 23 | Telnet |
| 25 | SMTP |
| 53 | DNS |
| 67/68 | DHCP |
| 80 | HTTP |
| 110 | POP3 |
| 143 | IMAP |
| 443 | HTTPS |
| 445 | SMB |
| 3389 | RDP |

## IP Addressing

- MAC: Link-layer identifier, commonly 48 bits.
- IPv4: 32 bits.
- IPv6: 128 bits.
- Loopback IPv4: 127.0.0.1.
- Loopback IPv6: ::1.
- Private IPv4: 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16.

## Subnetting Formulas

- Host bits = 32 − Prefix Length.
- Total addresses = 2^(Host Bits).
- Ordinary usable hosts = 2^(Host Bits) − 2.
- Block size = 256 − Mask Value in the Interesting Octet.

---

# 16. Self-Assessment Questions

Attempt these questions without referring to the notes.

### Section A: Networking Fundamentals

1. What is a computer network?
2. What is the difference between a client and a server?
3. Explain the difference between LAN and WAN.
4. What does PAN stand for?
5. What is the difference between peer-to-peer and client-server architecture?

### Section B: Cables and Networking Devices

6. What is the purpose of twisted-pair cables?
7. What is the difference between UTP and STP?
8. Which connector is commonly used for Ethernet cables?
9. What is the main difference between fibre-optic and copper cables?
10. What is the primary function of a network switch?
11. Which networking device connects different IP networks?
12. What is the purpose of a firewall?
13. What is the difference between a hub and a switch?

### Section C: Network Topologies and Communication

14. What is network topology?
15. Explain three types of network topology.
16. Which topology uses a central switch?
17. What is the difference between half-duplex and full-duplex?
18. Explain unicast, broadcast and multicast.

### Section D: Network Models

19. What does OSI stand for?
20. How many layers are in the OSI model?
21. Which OSI layer is responsible for routing?
22. Which layer uses MAC addresses?
23. Which layer is responsible for port numbers?
24. What is encapsulation?
25. How many layers are in the commonly taught TCP/IP model?
26. What is the difference between TCP and UDP?

### Section E: Protocols and Ports

27. What is a network protocol?
28. What is the purpose of DNS?
29. What does DHCP do?
30. What is the default port for HTTPS?
31. Which port is commonly used by SSH?
32. What is the difference between HTTP and HTTPS?
33. What is the purpose of ICMP?
34. What is the difference between SSH and Telnet?

### Section F: IP Addressing and Subnetting

35. What is an IP address?
36. What is the difference between IPv4 and IPv6?
37. How many bits are in a MAC address?
38. What is the purpose of a subnet mask?
39. Name the three private IPv4 address ranges.
40. What is the purpose of ARP?
41. What does 127.0.0.1 represent?
42. What is the network address of 172.20.14.9/16?
43. How many usable hosts are available in a /26 subnet?
44. What is the broadcast address of 192.168.1.77/24?
45. What is network segmentation?

### Section G: Cybersecurity Applications

46. What is ARP spoofing?
47. Why is Telnet considered insecure?
48. Why should organisations disable unnecessary open ports?
49. How does network segmentation improve security?
50. Why is networking knowledge important for penetration testers and SOC analysts?

---

# 17. Further Learning and Practice

The following resources can help develop practical networking knowledge.

### Training Platforms

- Hackviser – Network Fundamentals.
- Cisco Networking Academy.
- TryHackMe – Networking-related learning rooms.
- Professor Messer – Networking fundamentals.

### Practical Tools

| Tool | Purpose |
|---|---|
| Wireshark | Capturing and analysing network traffic |
| Nmap | Network discovery and service assessment |
| Cisco Packet Tracer | Simulating network configurations |
| VirtualBox | Building virtual networking laboratories |
| Linux Terminal | Practising networking commands |

### Recommended Practical Activities

1. Identify your computer's IP address and default gateway.
2. Learn how to interpret an IP configuration.
3. Practise identifying common network ports.
4. Use Wireshark to study DNS queries and TCP communication in your own authorised lab.
5. Build a basic LAN using Cisco Packet Tracer.
6. Practise IPv4 subnetting.
7. Learn how switches, routers and firewalls work together.

---

## Conclusion

Computer networking is a fundamental area of information technology and cybersecurity.

Understanding network types, transmission media, networking devices, protocols, addressing, subnetting and network models provides the foundation needed to study more advanced areas of cybersecurity.

For aspiring cybersecurity professionals, networking knowledge is particularly valuable in penetration testing, network defence, vulnerability assessment, incident response and security monitoring.

**Learning Status:** Network Fundamentals – Study Notes Documented.

*These notes are personal learning documentation based on the Hackviser Network Fundamentals training. They are intended for educational purposes and should be complemented with practical exercises and further technical study.*

---

**Documentation and Corrections:** Suggestions, technical corrections and improvements are welcome through GitHub Issues and Pull Requests.
