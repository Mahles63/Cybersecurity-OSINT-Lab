Finding 6: DNS Resolution Verification Using NSLOOKUP
Objective

Perform an additional DNS verification using a separate utility.

Command
nslookup erevenueservices.com
Observed Result
** server can't find erevenueservices.com: NXDOMAIN
Evidence

The configured DNS server was unable to locate the requested domain.

Analysis

This result independently corroborates findings from DIG and HOST.

Confidence

High

Limitations

The result does not explain why the domain could not be resolved.