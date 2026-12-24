# Glossary

The words used in an evidence packet and in the documents here. Where our website or a file in this
repository defines a word, the entry follows that wording.

## Accountable owner

The person within your organization, not the software, who is the source of truth for every outcome.
Whether the oversight was adequate is a judgment for the accountable owner and their auditor.

## Advisory evidence

Evidence for a person to judge. It is not a compliance determination, not an audit opinion, and not
legal advice.

## Agent action log

One record per agent action, with the run, the step, whether it was gated, the gate outcome, the
approver and decision time for gated actions, and the agent's declared identity (model, version,
prompt and toolset hashes) per run.

## Approver identity

Who approved a gated action, and how far that was checked. If your approvers sign in through an
identity provider, you can supply the identity tokens that were in force when they decided. Each
gated action is then labeled *identity not captured* (no token covered it), *identity asserted* (a
token covered it but its signature was not checked) or *identity verified* (the signature checked
against the key set you supplied). Verified does not say that the key set is current or that the
person is who the provider says.

## Conformance kit

Tools and test cases for anyone writing their own producer or verifier of packets. It runs a
producer and reports which of the format's promises its packets keep, and its test cases give any
verifier the verdict it should reach. It is in the [conformance folder](../conformance/README.md).

## Coverage

The share of the items in scope that have at least one recorded decision by a person.

## Decision log

One record per reviewed decision, with the item, the reviewer, the outcome, the time, and whether
the reviewer edited, overrode, or stopped the automated recommendation.

## Drift

A change over time in an oversight measure, such as coverage.

## Edit, override and stop

Three things a reviewer can do with an automated recommendation instead of accepting it as it is. A
decision log says whether the reviewer edited, overrode or stopped it.

## Evidence packet

A directory of reports with a hash-chained integrity manifest, so anyone who receives it can confirm
it has not changed since it was made.

## Evidence status

The label a report gives each measure. There are five:

- **Evidenced:** measured on complete records, and the reading is at or above every floor shown.
- **Partially evidenced:** measured on complete records, and the reading is between the floors
  shown.
- **Insufficient evidence:** measured on complete records, and the reading is below the floor shown.
- **Additional data needed:** the field was recorded on too few records to read, so no number is
  given.
- **Not measured by this tool:** nothing in the packet bears on it.

## FAIL

The verifier's result when something does not match. A FAIL names each file that does not match, or
both roots when they differ.

## Floor

The number a metric is judged against. Floors you declared in your policy are labeled as yours.
Where you set none, the tool applies a default and labels it as a default, so you can replace it.

## Gated and unattended

In an agent action log, a gated action is one that reached a human before it ran, and records who
decided and when. An unattended action ran without a human gate.

## Integrity manifest

The file `integrity_manifest.json`: a SHA-256 hash of every other file in the packet, chained so
that each entry depends on the one before it, and a single root hash over them all.

## Local-first

Processing and verification run on your own systems, and your review data stays in your environment.

## PASS

The verifier's result when every file matches the manifest and, if you gave it a code you received
separately, the packet is the one that code belongs to. A PASS does not say that the oversight was
adequate or that any obligation has been met.

## Recipient

The person who receives an evidence packet. A recipient can check it on their own machine, without
the sender being involved.

## Rubber-stamping

Approving what the AI suggests without really considering it, often because the reviewer has come to
rely on it too much. This is sometimes called automation bias.

## Second reviewer

Another person who reviews a decision that needs more than one. A packet reports whether the
decisions that needed a second reviewer had one.

## Tamper-evident

A change shows. Every file in the packet is hashed and chained, so a changed file breaks the chain
and fails verification. This does not stop anyone from making a change.

## Timestamp

An optional request that you start yourself. It sends the packet's verification code (root hash),
not the underlying records, to an RFC 3161 timestamp authority you choose, so a third party can
confirm when your evidence existed.

## Verification code (root hash)

The single root hash over the packet's files. Comparing it with one you received separately confirms
that the packet is the one that was sent.

## Verification kit

The folder a packet travels in. It holds the packet, its manifest and a standalone verifier. With
it, a recipient can confirm offline, using Python, that nothing in the packet has changed.

## Verifier

The program that checks that nothing in a packet has changed since it was made. It is a single
Python file, `verify.py`, that works offline, and there is also a browser page that uploads nothing.
It does not re-derive the reports from the recorded input, which needs OversightProof itself.

Copyright 2026 Oversight Proof LLC. Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Credit: OversightProof, https://www.oversightproof.com. The license does not cover our name or logo.
