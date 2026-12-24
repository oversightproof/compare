# Security and privacy answers

These answers restate two pages of our website, as they read on December 24, 2026:
[Trust and security](https://www.oversightproof.com/trust-and-security) and the
[Data Processing Statement](https://www.oversightproof.com/data-processing). If a page has changed since then,
go by the page. The Data Processing Statement describes OversightProof 1.0.0 and is not a contract
term.

## Your data

### Do you receive our data?

We receive nothing about your decisions, your reviewers or your underlying data unless you choose to
send it to us, for example in a support request.

Source: [Data Processing Statement](https://www.oversightproof.com/data-processing), [Trust and security](https://www.oversightproof.com/trust-and-security)

### Where does our data stay?

- **App:** on your computer. It listens only at 127.0.0.1 and keeps a local encrypted profile. A
  packet you export is an ordinary file you control.
- **Enterprise server:** in your own environment, in your own data volume.
- **Command-line engine:** on your systems. It reads and writes the folders you choose, or a folder
  in the current directory if you name none. It also uses temporary folders, which it removes when
  it finishes normally. An interrupted run can leave one behind.
- **Verifier (`verify.py`):** it writes no files.

Source: [Data Processing Statement](https://www.oversightproof.com/data-processing)

### Do you use subprocessors?

None for product data. We do not appoint anyone to handle it on our behalf. Destinations you choose
yourself may receive data, depending on how you configure the software. We do handle ordinary
business information, such as messages and support requests, which our website's Privacy Policy
covers.

Source: [Data Processing Statement](https://www.oversightproof.com/data-processing)

### Can we share a packet without sharing the records behind it?

Yes. A packet holds the records it was built from, and you can withhold them when you share it. The
recipient can then check that nothing changed, but cannot re-derive the reports.

Source: [Trust and security](https://www.oversightproof.com/trust-and-security)

## Network connections

### Does the software send telemetry or check for updates?

The app, enterprise server, command-line engine and verifier have no telemetry, usage reporting or
update checks of their own. Microsoft WebView2, the Windows component that draws the app's window,
makes its own update and settings requests to Microsoft.

Source: [Data Processing Statement](https://www.oversightproof.com/data-processing)

### What network connections can the software make?

| Connection | On by default? | What leaves | Where it goes |
| --- | --- | --- | --- |
| App window, made by Microsoft WebView2 and not by our code | Yes, while the app's window is open | WebView2's version, the Windows version and Microsoft's identifiers for the installation. In our tests, no name, password, record or result from the app was sent. | Microsoft. In our tests: edge.microsoft.com, config.edge.skype.com and ecs.nel.measure.office.net. |
| Timestamp, command line only | No. Someone has to run it. | The packet's verification code (root hash), or for a renewal one hash computed from it and the earlier timestamps, with a random number. Not the packet. | The timestamp authority that person names |
| Connectors, enterprise server only | No. You have to set one up. | A request for your own system's export, with the sign-in value you configured, if any. No review records. A connector that copies from a local folder sends nothing. | The address you set, or the one it redirects to, without your sign-in value if that is a different system |
| Sign-in key check, enterprise server only | Only behind an AWS load balancer that handles sign-in, when keys are not preloaded | A request for AWS's public signing key. No customer records. | AWS's public key service |

Microsoft, the timestamp authority and AWS also see ordinary network information, such as an IP
address.

Source: [Data Processing Statement](https://www.oversightproof.com/data-processing)

### Does it work with the network turned off?

Yes. The engine makes no network calls of its own and the app listens only on your computer. Turn
the network off and it still works. Verification is fully offline.

Source: [Trust and security](https://www.oversightproof.com/trust-and-security)

### Does it send our data to an AI model?

No. The engine makes no model or API calls. It sends nothing anywhere unless you start the optional
timestamp yourself.

Source: [Trust and security](https://www.oversightproof.com/trust-and-security)

## Passwords and keys

### How are credentials handled?

Your local profile password protects history that is encrypted on disk, and it is never
transmitted. The optional integrity key is read from an environment variable only. It is never
written to disk or into a report.

Source: [Trust and security](https://www.oversightproof.com/trust-and-security)

## Checking a packet

### How can someone tell whether a packet was changed?

Every packet carries a hash-chained integrity manifest. A changed file breaks the chain and fails
verification. Comparing the root hash with one received separately confirms that it is the packet
that was sent.

Source: [Trust and security](https://www.oversightproof.com/trust-and-security)

### Can the source code be inspected?

The verifier, the packet formats and the conformance kit are open source under Apache-2.0. The
engine, the desktop app and the enterprise server are proprietary and licensed under the EULA.

Source: [Trust and security](https://www.oversightproof.com/trust-and-security)

### Has the verifier been reviewed against an outside checklist?

It holds the [OpenSSF Best Practices passing badge](https://www.bestpractices.dev/projects/18167),
project 18167. The badge covers the public verifier repository only. Anyone can read its record.

Source: [Trust and security](https://www.oversightproof.com/trust-and-security)

## Limits and contact

### Does using OversightProof mean that we meet a regulation?

No. It produces advisory evidence of human oversight. It is not a compliance determination or legal
advice. The accountable human owner decides.

Source: [Trust and security](https://www.oversightproof.com/trust-and-security)

### How do we report a security concern?

Email info@oversightproof.com, or use "Report a vulnerability" on our GitHub repository.

Source: [Data Processing Statement](https://www.oversightproof.com/data-processing)

Copyright 2026 Oversight Proof LLC. You may share this file unchanged. All other rights reserved.
