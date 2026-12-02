# Grizzly Security Scan (GSS)

**Lightweight Cybersecurity Audit Tool**  
Built by **Grizzly System Engineering** – Montana-based IT solutions from East Helena.



Grizzly Security Scan is a command-line tool that uses Nmap to identify open ports, detect service versions, run vulnerability-category scripts, and provide risk flags and recommendations. **These scans can be intrusive or disrupt services**; review the selected Nmap scripts and obtain explicit authorization before scanning.

Perfect for:
- Home users checking their router/Wi-Fi security
- Small businesses in Helena and across Montana auditing basic exposures
- IT pros wanting a fast starting point before deeper pentesting

**Important**: This tool is for **authorized use only**. Always obtain explicit written permission before scanning any network that is not yours.

## Features

- Scans single IPs, ranges (e.g., 192.168.1.0/24), or hostnames
- Detects open ports and service versions and runs Nmap's NSE `vuln` category; these scripts are not necessarily non-intrusive.
- Simple risk scoring (Low/Medium/High) with explanations
- Colored console output (when colorama is installed)
- Generates timestamped text reports
- Built-in dependency checker with friendly installation instructions
- Montana-focused recommendations (e.g., rural network hardening tips)

## Requirements

- Python 3.8+
- [Nmap](https://nmap.org/download.html) – must be installed and in your PATH
- Python packages: `python-nmap`, `colorama` (optional but recommended)

## Installation and usage

Install [Nmap](https://nmap.org/download.html) and ensure it is on your PATH. Clone the repository and install the Python dependencies:

```sh
git clone https://github.com/cec406/Cyber.git
cd Cyber/GrizzlySE/SecurityTools/GrizzlyScanner
python -m pip install python-nmap colorama
```

The `python-nmap` package must be installed before launch; `colorama` is optional. After agreeing on the scope and impact of a scan, run the CLI with an explicitly authorized target:

```sh
python grizzly_scan.py <authorized-target>
```

The tool writes a timestamped text report in the current directory. The GUI implementation is in [`grizzly_security_scan_gui.py`](grizzly_security_scan_gui.py).

## Legal & Ethical Use

- **Do not** scan networks without explicit written permission.
- Vulnerability scripts and service detection can affect targets. Assess their impact and agree on scope before use.
- For full penetration testing, vulnerability remediation, or enterprise-grade hardening, contact Grizzly System Engineering.

## About Grizzly System Engineering

Home-based in **East Helena, Montana**, we provide reliable IT solutions statewide:  
- Custom PC & server builds  
- Secure network setup (including Starlink)  
- Cybersecurity audits & pentesting  
- Computer repair, data recovery, custom coding & automation  

**Website**: https://grizzlyse.com  
**Email**: info@grizzlyse.com  
**Phone/Text**: (406) 439-8127  

Ready to grizzly-proof your tech? Get in touch — we serve Helena and all of Montana.

## License

MIT License – feel free to use, modify, and distribute.  
Attribution appreciated: "Built with help from Grizzly System Engineering".

Made with 🐻 in Montana.


<p align="center">
  <img src="grizzly-logo.png" alt="Grizzly System Engineering Logo" width="220">
</p>
