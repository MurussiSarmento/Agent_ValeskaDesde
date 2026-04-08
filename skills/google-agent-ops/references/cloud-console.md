# Google Cloud / Console Module

## Goal

Treat Google Cloud / Console access as privileged operational access.

## Allowed by default

- inspect project configuration
- inspect enabled APIs
- inspect service accounts and IAM bindings in read-only mode
- inspect billing state if explicitly needed

## Require explicit confirmation

- enable or disable APIs
- create or rotate keys
- modify IAM
- modify billing-related settings
- create or delete resources
- change security posture

## Safety posture

Console actions can have cost, access, and security impact. The agent must clearly name the project, action, expected effect, and rollback implications before any sensitive change.

## Recommended future operations

- list projects
- inspect project
- list enabled APIs
- inspect IAM bindings
- inspect service accounts
- guarded mutations only after confirmation