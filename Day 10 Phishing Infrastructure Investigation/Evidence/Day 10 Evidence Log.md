Day 10 Evidence Log
Evidence Item 1
Type: Email Screenshot

Description: Original phishing email received on 5 December 2026.

Evidence:

Sender Display Name: ERvenue Src
Sender Address: nadine@erevenueservices.com
Embedded Link: https://erevenueservices.com/5946032
Screenshot: screenshots/email-01.png

Evidence Item 2
Type: Email Security Details

Description: Security information displayed by Gmail.

Evidence:

Mailed by: kocruj.shared.klaviyomail.com
Signed by: shared.klaviyomail.com
Security: Standard Encryption (TLS)
Screenshot: screenshots/email-security.png

Evidence Item 3
Type: Landing Page Screenshot

Description: Website observed after navigating to the embedded link.

Evidence:

SARS branding displayed
Invoice Number: 5946032
Approved Amount: R 3,400.00
Screenshot: screenshots/landing-page.png

Evidence Item 4
Type: WHOIS Lookup

Command:

whois erevenueservices.com

Result:

No match for domain

Screenshot: screenshots/whois.png

Evidence Item 5
Type: DNS Lookup

Command:

dig erevenueservices.com

Result:

status: NXDOMAIN

Screenshot: screenshots/dig-a-record.png

Evidence Item 6
Type: Name Server Enumeration

Command:

dig ns erevenueservices.com

Result:

status: NXDOMAIN

Screenshot: screenshots/dig-ns.png

Evidence Item 7
Type: Mail Server Enumeration

Command:

dig mx erevenueservices.com

Result:

status: NXDOMAIN

Screenshot: screenshots/dig-mx.png

Evidence Item 8
Type: Host Lookup

Command:

host erevenueservices.com

Result:

Host not found: NXDOMAIN

Screenshot: screenshots/host.png

Evidence Item 9
Type: NSLOOKUP Verification

Command:

nslookup erevenueservices.com

Result:

NXDOMAIN

Screenshot: screenshots/nslookup.png

Evidence Item 10
Type: TLS Certificate Inspection

Command:

echo | openssl s_client -connect erevenueservices.com:443 2>/dev/null | openssl x509 -noout -issuer -subject

Result:

Could not find certificate from stdin

Screenshot: screenshots/tls-certificate.png

Evidence Item 11
Type: HTTP Connectivity Test

Command:

curl -I https://erevenueservices.com

Result:

Could not resolve host

Screenshot: screenshots/curl.png