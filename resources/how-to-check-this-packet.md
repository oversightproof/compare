# How to check this packet

> **Sender, before you send this:** fill in the blanks in [square brackets], but leave the two that
> begin with "verification code" as they are. The recipient fills those in. Do not write the code
> in this note. Send it by another route, such as a ticket, a contract or a separate email. Then
> delete this box.

From [your organization], [date]

You have received an evidence packet about [what the packet covers]. It is in the folder
`[kit folder]`. This note shows how to check, on your own computer, that nothing in it has changed.
The check is free and needs no account.

## Before you start

- **Have the verification code ready.** It is 64 characters long, using the digits 0 to 9 and the
  letters a to f. It was sent to you separately, by [how the code was sent]. If you do not have it,
  ask [contact].
- **Unpack the folder** if it came as a .zip file. The folder to check is the one that holds
  `provenance.json` and a folder named `packet`.

Then check it in a browser or with Python. You do not need to do both.

## Check it in a browser

1. Open <https://compare.oversightproof.com/verify.html>.
2. Paste the verification code into the box on the page. Do this first, because the check starts as
   soon as you choose the folder.
3. Select **Choose the kit folder** and choose `[kit folder]`. Your browser may ask whether the page
   can view or upload the files. Allow it: the page reads them in your browser and uploads nothing.
4. The page shows PASS or FAIL, and the details below it.

## Check it with Python

You need Python 3.11 or later, and nothing else.

1. Download `verify.py` from <https://github.com/oversightproof/compare> and save it beside
   `[kit folder]`, not inside it. The folder also holds a copy, but one you download yourself cannot
   have been changed along with the packet.
2. Open a terminal in the place where you saved it. Run this command, replacing
   `[verification code]`, brackets included, with the code you were sent. On macOS and Linux, type
   `python3` instead of `python`.

   ```
   python verify.py "[kit folder]" --expect-root [verification code]
   ```

   If nothing has changed, the first line is:

   ```text
   PASS: every file matches the manifest, and the root matches the one you supplied ([verification code]).
   ```

3. To see that the check can fail, change one character of the code and run it again.

   ```
   python verify.py "[kit folder]" --expect-root [verification code with one character changed]
   ```

   The first line is now:

   ```text
   FAIL: the evidence packet did not verify.
   ```

## What PASS means

Every file in the packet matches its seal, and the packet is the one whose code you were given.

PASS does **not** mean that:

- the records behind the packet were complete or true;
- the reports follow from those records, because re-deriving the reports needs OversightProof
  itself;
- the human review was adequate, or any regulation has been met. That judgment belongs to the
  accountable owner.

You may also see:

- **`PASS (internally consistent)`**: the check ran without the code. It shows only that the packet
  agrees with itself, which someone who altered it could arrange. Add the code and check again.
- **`PASS with redaction`**: the sender withheld the records behind the packet. Every other file was
  checked.
- **`header:`**: the code covers the packet's files. It does not cover the date and format version
  written in the packet's manifest.
- **`not checked:`**: a file that is in the folder but outside the packet. PASS says nothing about
  it.

## What to do about a FAIL

A FAIL names each file that does not match, or shows both codes when they differ. It does not say
who changed something, or why. Check that you copied the whole code. If it still fails, do not rely
on the packet, and tell [contact] what the check printed.

Copyright 2026 Oversight Proof LLC. You may copy, change and use this text for any purpose, without credit.
