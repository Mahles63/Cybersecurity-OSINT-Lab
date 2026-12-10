# Day 10 Report
## Phishing Email Investigation: SARS-Themed Refund Campaign

### Objective

Investigate a suspicious email claiming to represent the South African Revenue Service (SARS), assess the associated domain, and document evidence-based findings using passive reconnaissance techniques.

---

### Scope

The investigation focused on:

- Email content analysis
- Sender information review
- Domain registration checks
- DNS enumeration
- Name server discovery
- Mail server enumeration
- TLS certificate inspection
- Website availability assessment

No interaction involving credential submission or form completion was performed.

---

### Methodology

The following tools were utilized:

- WHOIS
- DIG
- HOST
- NSLOOKUP
- OpenSSL
- CURL

Investigation activities were limited to passive reconnaissance and analysis of evidence available within the suspicious email and linked website.

---

### Key Findings

1. WHOIS did not return registration information for the domain.
2. DNS A record lookup returned NXDOMAIN.
3. DNS NS record lookup returned NXDOMAIN.
4. DNS MX record lookup returned NXDOMAIN.
5. Host resolution failed.
6. NSLOOKUP verification failed.
7. TLS certificate retrieval failed.
8. The email contained phishing indicators, including generic wording, a refund-themed message, and an external link.
9. Screenshots captured during initial review showed an active webpage impersonating SARS and advertising a refund of R 3,400.00.

---

### Assessment

Evidence collected during the investigation indicates that the email exhibited characteristics commonly associated with phishing campaigns, including the use of financial incentives, external infrastructure, and imitation of a trusted organization.

Subsequent technical analysis demonstrated that the referenced domain could not be resolved at the time of investigation. Multiple independent DNS and connectivity tests produced consistent results.

The collected evidence supports classifying the email as suspicious. However, the available information does not conclusively establish domain ownership, the timeline of infrastructure changes, or malicious intent beyond the observed indicators.

---

### Confidence Assessment

| Area | Confidence |
|--------|--------|
| Technical 