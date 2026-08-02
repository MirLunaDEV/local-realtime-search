# Security Policy

## Supported Versions

Security fixes are applied to the latest `0.2.x` release and the `main` branch.

## Reporting A Vulnerability

Do not open a public issue for a vulnerability, secret, private URL, or report containing personal data. Use GitHub's private vulnerability reporting for this repository:

https://github.com/MirLunaDEV/local-realtime-search/security/advisories/new

Include the affected version, reproduction steps, impact, and any suggested mitigation. Please allow a reasonable period for validation and a coordinated fix before public disclosure.

## Security Boundaries

This project fetches public web pages from the user's machine. It blocks localhost, private, link-local, multicast, and reserved network targets by default and resolves hostnames before fetching. Users should keep `ALLOW_PRIVATE_NETWORK_FETCH=false` unless they intentionally accept the additional SSRF risk.

The project does not require a paid search API or cloud LLM. Optional LM Studio credentials and local configuration should never be committed to the repository.
