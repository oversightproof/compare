# Security policy

## Reporting a vulnerability

If you find a security problem in this repository, please report it privately. Do not open a
public issue or pull request.

- Preferred: GitHub's "Report a vulnerability" button on this repository's Security tab.
- Or email: **info@oversightproof.com**

Please include:

- what you found, and which file it affects (`verify.py`, a format document, a schema, or a
  vector);
- the steps to reproduce it, ideally with a small packet or kit that shows it;
- the result you expected and the result you got.

We aim to acknowledge reports and keep you informed while we work on a fix, and to agree a
disclosure date with you before anything is made public. We read every report, but may not reply
individually to duplicates, out-of-scope reports, or automated scanner output. We will credit you
in the fix unless you ask us not to.

There is no bug bounty, and reports are not paid.

## How releases are signed

Every release tag in this repository, and every one of the OversightProof engine's, is
signed with one SSH key, the OversightProof release key:

```text
SHA256:tXdl4xNZ+jjnGegigCzfgS63cJkz6qKqJF3zrXidUB4
```

The key itself is in `allowed_signers`, beside this file. To check a tag in a clone, from the
repository's top folder:

```sh
git -c gpg.format=ssh -c gpg.ssh.allowedSignersFile=allowed_signers verify-tag v1.0.2
```

Git answers `Good "git" signature for info@oversightproof.com with ED25519 key` followed by that
fingerprint. Any other key, or no signature, is not a release of ours: do not use it, and tell us.

- The release key signs tags and nothing else. A commit merged through GitHub is signed by GitHub, and
  shows GitHub's key.
- If the key is lost or stolen, we remove it from GitHub, publish a new key and its fingerprint here,
  and name the first release signed with it in `CHANGELOG.md`.

Copies of the verifier obtained before 1.0.0 should be replaced with the current release.
Development history before this repository's first release is available on request at
info@oversightproof.com.

## What is in scope

- `verify.py`: anything that makes it report PASS for a packet that does not match its manifest
  or the root you supplied, that makes it read or write outside the kit folder, or that makes it
  crash or hang on a crafted input.
- The v1 format documents and JSON Schemas: anything that lets two different packets produce the
  same root, or lets a conforming verifier be misled.

## What is not in scope

- The examples and vectors in this repository. They are synthetic and contain no real data.
- The licensed OversightProof engine and apps, which are not published here. Reports about them
  are welcome at the same address.
