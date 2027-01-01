# Security Policy

## Supported versions

Security fixes are applied on the default branch (`main`).

## Reporting a vulnerability

Please do **not** open a public GitHub issue for security reports.

Use GitHub's private vulnerability reporting for this repository if it is
enabled: **Security → Report a vulnerability**.

If private reporting is unavailable, contact the repository owner
(Matt Tynski / Eldon Land Supply) through a private channel and include:

- A short description of the issue
- Affected files or commit SHAs
- Reproduction steps that do **not** include live credentials
- Impact and any suggested mitigation

Do not attach API keys, tokens, passwords, or customer data.

## What to expect

- Acknowledgement of a complete report as soon as the owner can review it
- A fix or mitigation on `main` when the issue is confirmed
- Credit in the advisory when the reporter wants to be named

## Scope notes

This repository is a golf-betting analysis toolkit. It loads local event
packets, optional third-party API keys from a gitignored `.env` file, and
an optional Streamlit dashboard. Treat API keys as production secrets and
rotate them immediately if they are ever committed or shared.
