# CodeAlpha_NetworkSniffer

## Overview
A basic network packet sniffer built in Python using Scapy, developed as Task 1 of the CodeAlpha Cybersecurity Internship. The tool captures live network traffic and displays key details about each packet — source/destination IPs, protocol, ports, and payload data.

## Features
- Captures live packets from the network interface in real time
- Identifies protocol type (TCP, UDP, or other)
- Displays source and destination IP addresses
- Displays source and destination ports for TCP/UDP traffic
- Extracts and prints raw payload data (where present)

## Technologies Used
- Python 3
- Scapy

## How It Works
The script uses Scapy's `sniff()` function to capture packets on the network interface. Each captured packet is passed to a callback function that inspects its layers (IP, TCP, UDP, Raw) and prints the relevant details to the terminal.

## Requirements
- Kali Linux (or any Linux distro)
- Python 3
- Scapy (`sudo apt install python3-scapy`)

## Usage
Run the script with root privileges, since raw packet capture requires elevated permissions:

\`\`\`bash
sudo python3 packet_sniffer.py
\`\`\`

Press `CTRL+C` to stop the capture.

## Sample Output
*(Insert a screenshot of your terminal output here)*

## Disclaimer
This tool is for educational purposes only. Only run it on networks you own or have explicit permission to monitor. Unauthorized packet interception may violate laws in your jurisdiction.

## Author
Uswat — CodeAlpha Cybersecurity Internship
