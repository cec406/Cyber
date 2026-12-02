# Cybersecurity Projects

A collection of Python security utilities and a Windows batch-file demonstration. The folders below contain the source and project-specific documentation; they are presented for code review and authorized security education.

For recruiter-facing examples, see the [defensive tools catalog](https://grizzlyse.com/projects/#python), the [first-hour incident guide](https://grizzlyse.com/incident.html), and the [engineering portfolio](https://grizzlyse.com/portfolio/).

## Project navigation

| Project | What to review | Technologies |
| --- | --- | --- |
| [Grizzly Security Scan](GrizzlySE/SecurityTools/GrizzlyScanner/) | Network security scanning and reporting, with [command-line](GrizzlySE/SecurityTools/GrizzlyScanner/grizzly_scan.py) and [GUI](GrizzlySE/SecurityTools/GrizzlyScanner/grizzly_security_scan_gui.py) implementations. See the [project README](GrizzlySE/SecurityTools/GrizzlyScanner/readme.md). | Python, Tkinter, Nmap, python-nmap |
| [Grizzly Password Checker](GrizzlySE/SecurityTools/password_checker/) | Local password-strength checks and comparison against a common-password list, with [command-line](GrizzlySE/SecurityTools/password_checker/grizzly_password_checker.py) and [GUI](GrizzlySE/SecurityTools/password_checker/grizzly_password_checker_gui.py) implementations. See the [project README](GrizzlySE/SecurityTools/password_checker/readme.md). | Python, Tkinter |
| [Apache Tomcat Breaker](GrizzlySE/SecurityTools/Apache_Breaker/) | Command-line scripts for Tomcat service discovery and credential testing in authorized environments. See the [project README](GrizzlySE/SecurityTools/Apache_Breaker/readme.md). | Python, Nmap, Hydra |
| [Batch-file demonstration](virus/) | A Windows batch-file demonstration with media and packaged archives. The folder contains executable scripts; review the files without running them. | Windows batch |

## Safety and scope

- Scan or test credentials only on systems you own or have explicit written permission to assess. Scanning and credential testing can affect services; agree on the scope before use.
- Use only fictional test passwords with the password checker. A basic score or absence from a local list does not establish that a password is safe.
- Do not run the batch demonstration or open its archives on production systems. Use an isolated, authorized environment if execution is ever necessary.
- The Tomcat scripts pass argument lists to Nmap and Hydra without explicitly invoking a shell and validate IPv4 targets. Use trusted executables, not Windows batch wrappers; credential testing may lock accounts and output can contain sensitive credentials.
- Project documentation describes dependencies and usage; setup and behavior have not been verified here. Check individual project documentation for its stated licensing terms before reuse.

## More work

[Engineering portfolio](https://github.com/cec406/Projects) · [Live website and training apps](https://github.com/cec406/grizzlyse) · [Shop applications](https://github.com/cec406/applications) · [Python applications and games](https://github.com/cec406/Python-applications) · [GitHub profile](https://github.com/cec406)
