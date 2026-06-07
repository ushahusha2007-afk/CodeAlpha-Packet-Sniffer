# Network Packet Sniffer

## Overview

This project is a Python-based Network Packet Sniffer developed using Scapy. It captures live network traffic and displays useful packet information such as source IP address, destination IP address, protocol type, and packet details.

## Objective

The objective of this project is to understand how data flows through a network by capturing and analyzing packets in real time.

## Features

* Captures live network traffic
* Displays source IP addresses
* Displays destination IP addresses
* Detects TCP, UDP, and ICMP protocols
* Analyzes packet information
* Helps understand network communication

## Technologies Used

* Python 3
* Scapy
* Npcap
* Visual Studio Code
* Git
* GitHub

## Installation

### Clone the Repository

git clone <repository-url>

### Create Virtual Environment

python -m venv venv

### Activate Virtual Environment

venv\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

### Run the Program

python packet_sniffer.py

## Sample Output

Source IP: 10.35.123.175

Destination IP: 51.104.15.253

Protocol: TCP

Packet Summary:
IP / TCP 10.35.123.175:54323 > 51.104.15.253:https

## Concepts Learned

* Packet Sniffing
* Network Monitoring
* IP Addressing
* TCP Protocol
* UDP Protocol
* ICMP Protocol
* DNS Communication

## Future Improvements

* Protocol Filtering
* Packet Logging
* GUI Interface
* Traffic Reports

## Author

Usha H
