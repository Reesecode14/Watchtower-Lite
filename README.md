# Watchtower Lite

**Version 1.0 | Python Network Availability Monitor**

Watchtower Lite is a lightweight, terminal-based network
availability monitoring tool developed for personal home labs.

The project demonstrates practical Python programming,
network diagnostics, input validation, error handling,
and persistent event logging.

## Features

- IPv4 device availability monitoring
- Online and offline status detection
- User-provided IPv4 address input
- Timestamped monitoring results
- Persistent event logging
- IP address validation
- Command timeout protection
- Exception handling
- No third-party dependencies

## Technologies

- Python 3.13
- Windows
- ICMP / Ping
- Git
- Visual Studio Code

## Requirements

- Windows operating system
- Python 3 installed
- Access to authorized network devices

## Getting Started

Open a terminal in the project directory and run:

```bash
python watchtower.py
```

Enter the IPv4 address of a device you own or have
permission to monitor when prompted.

Watchtower performs one monitoring cycle and saves
timestamped results to a local log file.

## Screenshots

### Online Device Detection

![Online Test](screenshots/online-test.png)

### Offline Device Detection

![Offline Test](screenshots/offline-test.png)

### Warning Message

![Warning message test](screenshots/warning-message.png)

### Error Offline Test

![Error Offline Test](screenshots/error-offline.png)

## Status Definitions

| Status | Description |
|--------|-------------|
| ONLINE | Successful ping response detected |
| OFFLINE | No successful ping response detected |
| ERROR | Invalid input or command execution failure |

## Security and Privacy

Watchtower Lite is intended exclusively for authorized
network monitoring.

Local monitoring logs are excluded from version control.
Private network addresses are not hardcoded into the
source code or exposed in published screenshots.

## Current Limitations

- Designed for Windows and IPv4.
- Performs one monitoring cycle per execution.
- Devices that block ICMP may be reported as offline.
- Does not include automatic network discovery.

## Development Journal

See [DEVELOPMENT.md](DEVELOPMENT.md) for development
decisions, troubleshooting, testing, and lessons learned.

## Author

Makayla Reese

Computer Science Student | Cybersecurity Engineering

Developed as a hands-on project to strengthen practical
Python, networking, and troubleshooting skills.