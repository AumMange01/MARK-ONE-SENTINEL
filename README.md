# MARK-ONE SENTINEL

**Security monitoring and threat detection within the MARK ecosystem.**

## Overview

MARK-ONE SENTINEL is a Python-based security monitoring project designed to analyse Linux authentication events, identify suspicious activity, and provide security visibility across self-hosted infrastructure.

It forms part of the broader MARK ecosystem, an initiative focused on self-hosted computing, infrastructure automation, cybersecurity, and centralised system management.

## Architecture

```text
Linux Authentication Logs
           |
      Log Collector
           |
       Log Parser
           |
    Detection Engine
           |
    Security Reporting
```

## Current Progress

- [x] Initial project structure
- [x] SSH log collection using journalctl
- [x] Prototype authentication log parser
- [ ] Structured event parsing
- [ ] Exception handling
- [ ] Brute-force detection
- [ ] Suspicious IP identification
- [ ] Automated security reporting
- [ ] MARK-II integration
- [ ] JARVIS dashboard integration

## Technology Stack

- Python
- Linux
- systemd / journalctl
- Regular expressions
- JSON
- Git

## Project Status

Early development — actively evolving through incremental implementation, testing, and documentation.

## Ecosystem

SENTINEL is intended to operate as the security monitoring layer of the MARK ecosystem, with future integration into its infrastructure, automation, and centralised management components.
