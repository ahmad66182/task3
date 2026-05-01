# Task 3: Secure Coding Review
## CodeAlpha Cybersecurity Internship

### Description
A comprehensive security code review of a Python application identifying 8 vulnerabilities with full remediation.

### Files
- `vulnerable_app.py` — Sample code with 8 intentional security vulnerabilities
- `secure_app.py` — Fully remediated secure version of the same code
- `Task3_Secure_Coding_Review_CodeAlpha.docx` — Full professional report

### Vulnerabilities Found
| ID   | Vulnerability           | Severity | CWE     | OWASP        |
|------|------------------------|----------|---------|--------------|
| V-01 | SQL Injection           | CRITICAL | CWE-89  | A03:2021     |
| V-02 | Hardcoded Credentials   | CRITICAL | CWE-798 | A07:2021     |
| V-03 | Weak Hashing (MD5)      | HIGH     | CWE-916 | A02:2021     |
| V-04 | Command Injection       | CRITICAL | CWE-78  | A03:2021     |
| V-05 | Insecure Deserialization| CRITICAL | CWE-502 | A08:2021     |
| V-06 | Path Traversal          | HIGH     | CWE-22  | A01:2021     |
| V-07 | Sensitive Data in Logs  | MEDIUM   | CWE-532 | A09:2021     |
| V-08 | Missing Input Validation| MEDIUM   | CWE-20  | A03:2021     |

### Tools Used
- Manual code inspection
- OWASP Top 10 mapping
- CWE/SANS Top 25 reference
- Bandit (Python SAST)
