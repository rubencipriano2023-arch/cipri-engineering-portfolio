# Security scope and safe operation

CIPRI SENTINEL is a defensive exposure-management prototype. It is intended for assets the operator owns or is explicitly authorised to assess. It accepts structured asset data and demonstrates risk scoring/prioritisation; it does not perform unauthorised scanning, exploitation or intrusion. Risk scores are decision-support signals, not proof of compromise or a substitute for expert validation.

Before production use: add tenant isolation, strong authentication, authorisation, audit logging, input-size limits, dependency scanning, secrets management, backup/restore procedures and a documented vulnerability disclosure process.
