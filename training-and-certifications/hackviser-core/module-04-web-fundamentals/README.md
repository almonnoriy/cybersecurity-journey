# Web Fundamentals

## 1. Introduction

Web Fundamentals covers the basic technologies, concepts and processes that make the World Wide Web work. It provides an understanding of how websites are accessed, how information is exchanged between devices and how web-based services operate.

As part of my cybersecurity learning journey, understanding web fundamentals is important because web applications depend on several technologies working together. Having a good understanding of these technologies provides a foundation for studying web security, identifying vulnerabilities and understanding how web applications can be protected.

### 1.1 The Internet and the World Wide Web

The Internet is a global network of interconnected computers and devices that communicate and exchange information. It provides the infrastructure that allows different systems to connect and share data.

The World Wide Web (WWW), on the other hand, is a service that operates over the Internet. It allows users to access websites, web pages and other online resources through web browsers.

Although these terms are often used interchangeably, they have different meanings. The Internet is the underlying network, while the Web is one of the services that uses it.

### 1.2 Websites and Web Pages

A website is a collection of related web pages and resources that are usually accessed through a common domain name.

A web page is an individual document that can be accessed through a web browser. It may contain text, images, videos, links and interactive elements.

For example, an educational website may contain separate pages for its homepage, admission information, courses and contact details.

### 1.3 Web Browsers

A web browser is a software application used to access and display content available on the World Wide Web.

Browsers send requests to web servers, receive responses and interpret the returned resources so that users can view and interact with websites.

Examples include:

- Google Chrome
- Mozilla Firefox
- Microsoft Edge
- Safari
- Opera

### 1.4 Web Servers

A web server is a computer system or software responsible for receiving requests from clients and delivering the requested web resources.

When a user visits a website, the browser communicates with the web server to request the necessary content. The server processes the request and returns an appropriate response.

Web servers are essential because they make website content and services available to users.

---

## 2. Client-Server Model

The client-server model is a communication architecture in which one device or application, known as the client, requests services or resources from another system, known as the server.

The client initiates communication by sending a request, while the server receives the request, processes it and returns a response.

### 2.1 The Client

A client is a device or application that requests information or services from a server.

In web communication, a web browser usually acts as the client.

For example, when I enter a website address into my browser, the browser sends a request to the server hosting that website.

### 2.2 The Server

A server is a computer or software system that provides resources and services to clients.

In web applications, servers may handle requests, process information, communicate with databases and return responses to users.

### 2.3 How the Client-Server Model Works

The communication process generally follows these steps:

1. The user enters a website address into a web browser.
2. The browser identifies the destination server.
3. The browser sends a request to the server.
4. The server receives and processes the request.
5. The server sends an appropriate response.
6. The browser processes the response and displays the requested content.

### 2.4 Types of Servers

Different servers perform different functions within a network or web environment.

**Web Server:** Delivers web content and handles HTTP requests.

**Database Server:** Stores, manages and retrieves information requested by applications.

**File Server:** Stores and provides access to files over a network.

**Application Server:** Executes application logic and provides services to client applications.

### 2.5 Importance of the Client-Server Model

The client-server model makes it possible for multiple users to access shared resources and services without each user needing to store all the required information locally.

It also provides a structured way to manage data, applications and communication.

From a cybersecurity perspective, understanding this model helps me identify the different components involved in web communication and understand where security weaknesses may occur.

---

## 3. Domain Name System (DNS)

### 3.1 Introduction to DNS

The Domain Name System (DNS) is a hierarchical and distributed naming system that translates human-readable domain names into IP addresses that computers use to identify and communicate with one another over a network.

Computers communicate using IP addresses, but remembering numerical IP addresses for every website would be difficult for users. DNS solves this problem by allowing users to access websites through domain names instead of having to remember their corresponding IP addresses.

For example, when a user enters `www.example.com` into a web browser, the browser needs to discover the IP address associated with that domain before it can establish communication with the destination server.

DNS performs this translation by searching for the appropriate DNS records and returning the corresponding IP address.

It is important to understand that DNS does not transfer the website itself. Its primary responsibility is to resolve domain names into the network information required to locate the destination.

### 3.2 Why DNS Is Important

DNS plays an important role in how the Internet and the World Wide Web operate.

Its importance includes:

- **Name Resolution:** Converts human-readable domain names into IP addresses.
- **Accessibility:** Makes websites easier to access without remembering numerical addresses.
- **Distributed Management:** Allows domain information to be managed across different DNS servers.
- **Scalability:** Supports the resolution of a large number of domain names across the Internet.
- **Service Discovery:** Helps identify servers responsible for different services, including email.

Without DNS, users would have to rely on remembering IP addresses to access many Internet services.

### 3.3 How DNS Resolution Works

DNS resolution is the process of converting a domain name into its corresponding IP address. This process allows a browser to locate the server hosting a website.

When a user enters a URL, such as `www.example.com`, into a web browser, several steps take place behind the scenes before the browser can connect to the destination server.

The DNS resolution process works as follows:

**1. DNS Query from the User's Computer**

A user enters a URL, such as `www.example.com`, into an Internet browser. This action causes the user's computer (client) to initiate a DNS lookup to find the IP address associated with the domain name.

The computer first checks whether the required DNS information is already available in its local cache. If a valid record is not found, the query is forwarded to the configured DNS resolver, which is commonly provided by the user's Internet Service Provider (ISP).

**2. Query to the ISP's Recursive Resolver**

The recursive resolver receives the DNS query from the user's computer and checks its own cache to determine whether it already has a valid record for the requested domain.

If the required record is available, the resolver returns the IP address directly to the user.

However, if the record is not found in its cache, the recursive resolver begins a series of queries to other DNS servers to obtain the required information.

**3. Query to the Root DNS Server**

If the recursive resolver cannot find the requested record in its cache, it sends a query to one of the DNS root name servers.

The root name server is located at the top of the DNS hierarchy. It does not normally provide the final IP address of the requested website. Instead, it provides information about which Top-Level Domain (TLD) name server the resolver should contact.

For example, when resolving `www.example.com`, the root server identifies that the domain uses the `.com` extension and directs the resolver towards the appropriate `.com` TLD name servers.

**4. Query to the TLD DNS Server**

Using the referral information received from the root DNS server, the recursive resolver sends another query to the appropriate TLD name server.

A Top-Level Domain (TLD) name server manages information about domains registered under a particular extension, such as:

- `.com`
- `.org`
- `.net`
- `.edu`
- `.ng`

In this example, the resolver contacts a `.com` TLD name server.

The TLD server provides information about the authoritative name servers responsible for the requested domain, `example.com`. It directs the resolver towards the appropriate authoritative name server.

**5. Query to the Authoritative Name Server**

The recursive resolver, now armed with the information obtained from the previous DNS servers, sends a query directly to the authoritative name server responsible for `example.com`.

The authoritative name server contains the official DNS records for the domain.

It checks for the requested record and returns the appropriate DNS information.

For example, if the resolver requests an IPv4 address, the authoritative server returns the A record containing the IP address associated with `www.example.com`.

**6. Response from the Authoritative Name Server**

After finding the requested DNS record, the authoritative name server sends the result back to the recursive resolver.

The response contains the requested DNS information, such as the IP address of the domain.

The recursive resolver may temporarily store this information in its cache according to the record's Time to Live (TTL). This allows it to answer future queries more quickly without repeating the entire resolution process.

**7. Response to the User's Computer**

After receiving the DNS response, the recursive resolver sends the resolved IP address back to the user's computer.

The operating system makes the IP address available to the browser so that it can proceed with the connection.

**8. Browser Connects to the Web Server**

Once the browser obtains the IP address, it uses that address to establish communication with the destination web server.

For a secure website, the browser typically establishes a connection using HTTPS and Transport Layer Security (TLS).

The browser then sends an HTTP request to the web server. The server processes the request and returns the required website resources.

Finally, the browser interprets the returned resources and displays the requested website to the user.

### 3.4 Summary of the DNS Resolution Process

The complete process can be summarised as follows:

1. The user enters a domain name into a browser.
2. The computer checks its local DNS cache.
3. The DNS query is sent to a recursive resolver.
4. The recursive resolver checks its own cache.
5. If necessary, the resolver queries a root DNS server.
6. The root server directs the resolver to the appropriate TLD server.
7. The TLD server directs the resolver to the authoritative name server.
8. The authoritative name server returns the requested DNS record.
9. The recursive resolver returns the IP address to the user's computer.
10. The browser uses the IP address to connect to the web server.
11. The web server responds to the browser's HTTP or HTTPS request.

**Important Note:** The recursive resolver performs the queries to the root, TLD and authoritative name servers on behalf of the user's computer. The user's browser does not normally communicate with all these DNS servers directly.

### 3.5 Main Components of DNS

DNS relies on different components that work together to resolve domain names.

**1. DNS Resolver**

A DNS resolver receives queries from client devices and finds the requested DNS information.

It may answer from its cache or perform additional queries to other DNS servers to obtain the correct result.

**2. Root Name Server**

Root name servers operate at the highest level of the DNS hierarchy.

They help direct DNS resolvers towards the appropriate Top-Level Domain servers.

**3. Top-Level Domain (TLD) Name Server**

A TLD name server manages information about domains under a particular domain extension.

For example, `.com` TLD servers provide referrals to authoritative name servers for domains registered under `.com`.

**4. Authoritative Name Server**

An authoritative name server provides the official DNS records for a domain.

It contains the information needed to answer queries about the domain for which it is authoritative.

### 3.6 Types of DNS Queries

DNS queries are requests made by clients or resolvers to obtain DNS information.

There are three common query types.

**Recursive Query**

A recursive query requires the DNS resolver to return a final answer to the client, either by providing the requested information or reporting that it could not obtain it.

The client generally relies on the resolver to complete the lookup process.

**Iterative Query**

An iterative query allows a DNS server to return the best information it has available, often referring the resolver to another DNS server that may provide a more specific answer.

This is commonly how a recursive resolver follows referrals from root servers to TLD servers and then authoritative servers.

**Non-Recursive Query**

A non-recursive query is one that can be answered immediately using information already available to the responding DNS server.

For example, a resolver may answer a query using a valid record stored in its cache.

### 3.7 Common DNS Record Types

DNS records contain information used to identify different services and resources associated with a domain.

| Record | Explanation |
|---|---|
| A | Maps a domain name to an IPv4 address. |
| AAAA | Maps a domain name to an IPv6 address. |
| CNAME | Creates an alias that points to another domain name. |
| MX | Identifies the mail servers responsible for receiving emails for a domain. |
| NS | Identifies the authoritative name servers for a domain. |
| TXT | Stores text information associated with a domain, often used for verification and email security policies. |
| PTR | Provides reverse DNS information by mapping an IP address to a domain name. |
| SOA | Contains administrative information about a DNS zone, including its primary name server and zone timing information. |
| SRV | Specifies the location and port of servers providing particular services. |

### 3.8 DNS Caching and Time to Live (TTL)

DNS caching is the process of temporarily storing DNS records so that future requests for the same domain can be answered more quickly.

Caching can occur in different places, including web browsers, operating systems and recursive DNS resolvers.

For example, if a user visits a website that has already been resolved, a valid cached DNS record may be reused instead of repeating the entire lookup process.

Time to Live (TTL) determines how long a DNS record may remain in a cache before it should be considered expired.

When the TTL expires, the resolver may need to obtain updated information from the authoritative DNS infrastructure.

DNS caching improves performance, reduces unnecessary queries and makes domain resolution more efficient.

### 3.9 DNS and Cybersecurity

DNS is an important part of cybersecurity because almost every web-based service depends on domain resolution.

If DNS infrastructure is improperly configured or compromised, users may be redirected to unintended destinations or experience interruptions when accessing online services.

Some common DNS-related security threats include:

**DNS Spoofing:** An attack in which false DNS information is provided to cause a domain name to resolve to an unintended IP address.

**DNS Cache Poisoning:** The introduction of incorrect DNS records into a resolver's cache, potentially causing users to receive misleading domain resolution results.

**DNS Hijacking:** The unauthorised modification of DNS settings or records to redirect domain traffic.

**DNS Tunnelling:** A technique that uses DNS queries and responses to carry data through DNS communication. It may be abused to bypass network security controls or communicate with unauthorised external systems.

**DNS Amplification:** A type of reflection-based Distributed Denial-of-Service (DDoS) attack that abuses DNS infrastructure to generate larger responses towards a targeted system.

### 3.10 DNS Security and Protection

Protecting DNS infrastructure is important for maintaining reliable and trustworthy communication.

Some security measures include:

- **DNSSEC:** Domain Name System Security Extensions help verify the authenticity and integrity of DNS data through digital signatures.
- **Secure DNS Configuration:** Properly configuring DNS servers and restricting unauthorised changes helps reduce security risks.
- **Monitoring DNS Traffic:** Monitoring DNS queries can help identify unusual activity and potentially malicious communication.
- **Access Control:** Restricting administrative access to DNS infrastructure helps prevent unauthorised modifications.
- **Regular Updates:** Keeping DNS software and related systems updated helps address known security weaknesses.

### 3.11 DNS Summary

DNS acts as the naming system of the Internet by translating human-readable domain names into IP addresses.

When a user visits a website, the browser and operating system first check for available DNS information. If the required information is not cached, a recursive resolver performs the necessary queries through the DNS hierarchy.

The resolver may communicate with root name servers, TLD name servers and authoritative name servers before obtaining the requested DNS record.

After receiving the IP address, the browser can communicate with the destination web server using HTTP or HTTPS.

Understanding this process is important in cybersecurity because DNS is a fundamental part of web communication and can be targeted through different forms of attacks.

---

## 4. Hypertext Transfer Protocol (HTTP)

### 4.1 Introduction to HTTP

Hypertext Transfer Protocol (HTTP) is an application-layer protocol used for communication between clients and servers on the Web.

It defines how requests are sent by clients and how responses are returned by servers.

For example, when a user opens a website, the browser may send an HTTP request to the web server. The server processes that request and returns the requested resource.

### 4.2 How HTTP Works

HTTP follows a request-response communication model.

The process generally involves:

1. The client establishes communication with the destination server.
2. The client sends an HTTP request.
3. The server receives and processes the request.
4. The server returns an HTTP response.
5. The browser interprets the response and displays the appropriate content.

### 4.3 HTTP Request

An HTTP request is a message sent by a client to a server to request a resource or perform an operation.

An HTTP request commonly contains:

**Request Method:** Specifies the intended action.

**URL or Request Target:** Identifies the resource being requested.

**Headers:** Provide additional information about the request, such as the content type, accepted formats and client details.

**Body:** Contains data sent with the request when required.

### 4.4 Common HTTP Methods

| Method | Description |
|---|---|
| GET | Requests a resource from a server. |
| POST | Submits data to a server. |
| PUT | Creates or replaces a resource at a specified location. |
| PATCH | Applies partial modifications to a resource. |
| DELETE | Requests the removal of a resource. |
| HEAD | Requests response headers without the response body. |
| OPTIONS | Requests information about the communication options supported by a resource. |

### 4.5 HTTP Response

An HTTP response is the message returned by a server after processing a client's request.

It generally contains a status code, response headers and, where applicable, a response body.

The response body may contain HTML documents, images, JSON data or other resources.

### 4.6 HTTP Status Codes

HTTP status codes indicate the result of a client's request.

They are grouped into five major categories.

| Category | Meaning | Examples |
|---|---|---|
| 1xx | Informational responses | 100 Continue |
| 2xx | Successful responses | 200 OK, 201 Created |
| 3xx | Redirection responses | 301 Moved Permanently, 302 Found |
| 4xx | Client error responses | 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found |
| 5xx | Server error responses | 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable |

### 4.7 HTTP Headers

HTTP headers provide additional information about requests and responses.

Some common examples include:

- **Content-Type:** Identifies the media type of the resource being transmitted.
- **Authorization:** Carries authentication credentials or tokens.
- **Host:** Identifies the destination host.
- **User-Agent:** Provides information about the client application.
- **Cookie:** Sends stored cookie information to a server.
- **Set-Cookie:** Allows a server to instruct a browser to store a cookie.

### 4.8 HTTPS

HTTPS stands for Hypertext Transfer Protocol Secure. It is the secure version of HTTP.

HTTPS uses Transport Layer Security (TLS) to protect communication between clients and servers.

It provides three important security properties:

- **Confidentiality:** Helps prevent unauthorised parties from reading transmitted information.
- **Integrity:** Helps detect unauthorised modification of transmitted data.
- **Authentication:** Helps verify the identity of the server through digital certificates.

HTTPS is particularly important when users transmit sensitive information, such as login credentials and personal data.

### 4.9 HTTP and Cybersecurity

Understanding HTTP is essential in web application security because web applications depend on HTTP communication.

Security professionals examine HTTP requests, responses, headers, cookies and parameters to understand how applications behave and identify potential security weaknesses.

This knowledge is also important when working with web security tools such as Burp Suite and browser Developer Tools.

---

## 5. Conclusion

Web Fundamentals provides the foundation for understanding how the World Wide Web operates.

Through this training, I developed an understanding of the relationship between the Internet and the Web, the communication between clients and servers, the role of DNS in domain resolution and how HTTP enables communication between web browsers and servers.

I also learned that these technologies are closely connected and work together to make websites and web applications accessible.

From a cybersecurity perspective, understanding these fundamentals is an important starting point for studying web application security, analysing HTTP traffic and identifying potential vulnerabilities.



