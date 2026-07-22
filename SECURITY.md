# Security Policy and Responsible Use

## Supported status

GhostLock Red Shield is a portfolio prototype and is not supported for production
security monitoring. It currently lacks authentication, authorization, hardened
deployment defaults, and real-world model validation.

## Responsible-use boundary

Use this project only on systems, networks, devices, accounts, and datasets you
own or are explicitly authorized to assess. Do not use it to intercept private
communications, evade controls, access credentials, disrupt services, or target
third parties.

The offense-context classifier is intended to model adversarial signals for
defensive prioritization. It does not authorize or implement offensive activity.

## Reporting a vulnerability

Do not include credentials, personal information, exploit payloads, or sensitive
production data in a public report. A future public repository should configure a
private reporting channel, such as GitHub private vulnerability reporting, before
accepting external security reports.

A useful report should contain:

- The affected component and version or commit
- Clear reproduction steps using non-sensitive test data
- Expected and observed behavior
- Security impact and plausible attack preconditions
- A suggested mitigation, if known

## Deployment checklist

Before exposing the service outside a local development environment:

- Add strong authentication and role-based authorization.
- Restrict CORS to known frontend origins.
- Terminate TLS at a trusted reverse proxy or platform edge.
- Store secrets outside source control and rotate them regularly.
- Apply request-size limits, rate limits, and timeouts.
- Run the container as a non-root user with a read-only filesystem where possible.
- Pin and scan dependencies and container images.
- Add structured security logs without recording secrets or raw sensitive data.
- Define backup, retention, deletion, and incident-response procedures.
- Evaluate models with representative approved data and document failure modes.

## Sensitive data

Wireless identifiers, Bluetooth identifiers, location permissions, network
telemetry, and model inputs may identify people or devices. Minimize collection,
record provenance and consent, encrypt data in transit and at rest, and retain it
only as long as necessary for an authorized purpose.

