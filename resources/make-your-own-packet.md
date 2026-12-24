# Make your own packet

For an engineer who wants to write evidence packets without OversightProof. The format is open and
you may implement it in any language. In this guide you make a small packet, check it, and run the
conformance kit over the program that made it.

You need Python 3.11 or later and a copy of
[this repository](https://github.com/oversightproof/compare). Run every command from its top folder.
On macOS and Linux, type `python3` wherever a command says `python`. Keep the quotation marks:
PowerShell misreads the parts in braces without them.

## 1. Know what you are making

A packet is a folder of report files and one `integrity_manifest.json`. The manifest holds a SHA-256
hash of every other file, chained in path order, and the root hash the chain ends in. A packet
travels in a kit, which is the folder a recipient checks:

```text
my-kit/
  provenance.json              the root hash the verifier should expect
  packet/
    integrity_manifest.json    the hashes, the chain and the root
    ...                        your report files, with any names
```

The [integrity format specification](../docs/v1/integrity_manifest_spec.md) has every rule.

## 2. Start from the small producer

Copy `conformance/tests/hosts/toy_host.py` to the top folder and name the copy `my_producer.py`. It
reads an input file, which the format calls an envelope, and writes three small files and a
manifest. It is under the Apache License, Version 2.0, so you may build on it. The part to read is
`content_hash()` and `manifest()`: together they are the whole hash chain.

It writes version 1 of the format. Change it now to write version 2, which adds a hash over the
manifest's own fields. Find this line near the end of `build()`:

```python
    write_json(out / MANIFEST, manifest(out, str(envelope.get("as_of", ""))))
```

and replace it with these:

```python
    made = manifest(out, str(envelope.get("as_of", "")))
    made["integrity_spec"] = "2"
    header = {key: made[key] for key in made if key not in ("files", "records")}
    made["header_sha256"] = content_hash(header)
    write_json(out / MANIFEST, made)
```

**One thing is still missing.** The new hash covers `as_of`, which is a time. The format rewrites
every time into one form before hashing it, and the small producer does not. That does no harm in
this guide, because the input already uses that form: `2026-03-31T00:00:00Z`. With a time written
any other way, such as with another offset or with no `Z`, your packet would FAIL, and the message
would say that a header field was changed after the packet was written. Before you use your own data,
add the rule in
[section 1.2 of the specification](../docs/v1/integrity_manifest_spec.md#12-timestamp-normalization)
to `content_hash()`. The comment there, and the text at the top of the file, describe version 1, so
correct them in your copy.

## 3. Make a packet

```
python my_producer.py conformance/vectors/producer/v01_decisions_only/envelope.json my-kit/packet
```

It prints nothing when it works. It will not write over an existing packet: it stops with
`FileExistsError`. Delete `my-kit/packet` before you run it again.

## 4. Make it a kit

Open `my-kit/packet/integrity_manifest.json` and copy the value of `root_hash`. This is the
packet's verification code. Then create `my-kit/provenance.json` with this one line, putting the
code in place of the blank, brackets included:

```json
{"expected_manifest_root_hash": "[verification code]"}
```

Save it as UTF-8 without a byte-order mark. In Notepad, that is the encoding called UTF-8, not UTF-8
with BOM. The verifier refuses a file that starts with a byte-order mark.

If you make the packet again and its files change, its code changes too. Put the new one here.

## 5. Check it

In these commands, replace `[kit folder]` with `my-kit` and `[verification code]` with the code you
copied, brackets included.

```
python verify.py "[kit folder]"
```

The first line starts like this:

```text
PASS (internally consistent): every file matches the manifest and the root recorded in this kit ([verification code]). ...
```

That says the kit agrees with itself. The line that starts with `header:` says that the format
version and the date are not covered by the root. That is expected. The hash you added in step 2 sits
in the manifest beside those fields, so someone who edits them can work it out again.

A recipient also gives the code they received separately:

```
python verify.py "[kit folder]" --expect-root [verification code]
```

```text
PASS: every file matches the manifest, and the root matches the one you supplied ([verification code]).
```

Now open `my-kit/packet/summary.txt` in a text editor, change one character and run either command
again. The result is FAIL. It names `summary.txt`, and then says that the root does not match,
because the root depends on every file. Change that one character back, and nothing else, and it
passes.

## 6. Run the conformance kit

The conformance kit runs your producer, which it calls the host, several times. It reports on five
properties, such as writing the same bytes twice and using no network. It starts your producer in an
empty folder, so give the full path to it. Type `{envelope}` and `{output}` as they are: the kit
fills them in.

```
python conformance/kit.py -- python "[full path to my_producer.py]" "{envelope}" "{output}"
```

The last line is `result: PASS` when every property passed. The
[conformance README](../conformance/README.md) explains each property and what it cannot see. In
PowerShell, add quotation marks around the parts in braces in its commands too.

## 7. Make it yours

Replace the part of `build()` that writes `report.json` and `summary.txt` with your own reports, and
keep the manifest step last. Then watch for these:

- **Times.** Add the rule described at the end of step 2. The conformance kit will not tell you that
  it is missing, because the times in its own inputs are already in the right form.
- **The manifest's `note`.** It still says "toy host". Describe your own program there.
- **There are two ways of writing JSON.** Hashes use the compact form with sorted keys. Files on
  disk use a readable layout. Mixing them up is the most common mistake.
- **Sort files by path,** as plain text, with `/` between the parts on every system.
- **Leave out only the manifest at the top of the packet.** Every other file is hashed.
- **Do not write the current time into a report.** The same input should give the same bytes.

When you send a packet, send its verification code by a separate route.

## 8. Write your own verifier

You can also write the checking side. The conformance kit has a set of test kits, which it calls
vectors, each with the verdict a verifier should reach. It runs your program on each one, with the
folder in place of `{kit}`. For some it adds `--expect-root` and a code at the end. Your program
should exit with 0 for PASS and 1 for FAIL:

```
python conformance/run_verifier_vectors.py -- python my_verifier.py "{kit}"
```

The last line is `result: PASS` when every verdict was right. The conformance README says more under
[Checking a verifier](../conformance/README.md#checking-a-verifier).

Copyright 2026 Oversight Proof LLC. Licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Credit: OversightProof, https://www.oversightproof.com. The license does not cover our name or logo.
