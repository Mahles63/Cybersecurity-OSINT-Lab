Finding 3: Name Server Enumeration
Objective

Identify authoritative name servers associated with the domain.

Command
dig ns erevenueservices.com
Observed Result
status: NXDOMAIN
ANSWER: 0
Evidence

No name server records were returned by the DNS query.

Analysis

No authoritative name server information could be obtained during testing.

Confidence

High

Limitations

The absence of records does not establish the reason they were unavailable.