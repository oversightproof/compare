# Changelog

What changed for someone using the verifier, newest first. Each entry is one export into this
repository, or a change made here directly.

## How releases are tagged

The maintainer tags releases. A release is identified by its tag and the commit the tag points
to; the entry below with the same date is its release notes. Until a tag exists, use a commit.

## Unreleased

- `resources/`, plain documents for people who receive, request or prepare evidence: questions to
  ask, checklists, a glossary and a note to send with a packet. They have their own licenses.

## 2026-12-22

Release 1.0.2. The first release in this repository.

- `verify.py`, the standalone verifier: standard library only, and it runs offline.
- The browser verifier, at <https://compare.oversightproof.com/verify.html>. Nothing is uploaded.
- The v1 format specifications, with JSON Schemas where a format has one.
- The conformance kit, with vectors that give any verifier the verdict it should reach.
- A GitHub Action that runs the verifier over a kit.
- Signed release tags, with the command that checks one in `SECURITY.md`.
- Tested against adversarial kits: path traversal, symbolic links, malformed and oversized JSON,
  duplicate keys, and forged or swapped hashes. Includes a coverage-guided fuzzer for the
  verifier, scheduled to run weekly.
