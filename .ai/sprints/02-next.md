# Sprint 02 — Fix deployment configuration errors

## Sprint Goal

Fix `deploykit.yaml` schema (wrong structure, wrong key casing) and `.github/workflows/deploy.yaml` (wrong org, wrong workflow filename, missing permissions block) to match the deploykit specification exactly.

## Tasks

- [x] Fix deploykit.yaml schema
  - [x] python-coder: Rewrite `deploykit.yaml` to match the deploykit schema: top-level `name` and `team` keys (not nested under `app`), `components` as a map (not a list), `healthCheck` (camelCase, not `health_check`), and include `src: .`. The corrected file should be: `name: first-responder-test-1`, `team: platform-test@yubico.com`, components map with `app` key containing `src: .`, `port: 8080`, `subdomain: first-responder-test-1`, and `healthCheck.path: /health`. No infrastructure, secrets, or egress needed.
  - [x] _reviewer: Validate `deploykit.yaml` matches the deploykit schema exactly: top-level `name`/`team`, components is a map not a list, `healthCheck` is camelCase, `src: .` is present, no unnecessary fields

- [x] Fix deploy workflow
  - [x] python-coder: Update `.github/workflows/deploy.yaml` to reference `Yubico/infra-deploykit/.github/workflows/deploykit.yaml@main` (not `YubicoLabs` and not `deploy.yaml`). Add the required `permissions` block with `contents: read` and `id-token: write` to the deploy job.
  - [x] _reviewer: Validate workflow references `Yubico/infra-deploykit/.github/workflows/deploykit.yaml@main` exactly, and the `permissions` block includes `contents: read` and `id-token: write`

## Definition of Done

- [x] `deploykit.yaml` has top-level `name: first-responder-test-1` and `team: platform-test@yubico.com`
- [x] `deploykit.yaml` `components` is a map (key `app`), not a list
- [x] `deploykit.yaml` uses `healthCheck` (camelCase), not `health_check`
- [x] `.github/workflows/deploy.yaml` references `Yubico/infra-deploykit/.github/workflows/deploykit.yaml@main`
- [x] `.github/workflows/deploy.yaml` has `permissions: contents: read, id-token: write`
