# How to check this packet

> **Sender, before you send this:** fill in the blanks in [square brackets], but leave the two that
> begin with "verification code" as they are. The recipient fills those in. Do not write the code
> in this note. Send it by another route, such as a ticket, a contract or a separate email. Then
> delete this box.

From [your organization], [date]

You have received an evidence packet about [what the packet covers]. It is in the folder
`[kit folder]`. It was made with OversightProof, which turns an organization's own review records
into evidence that other people can check. This note shows how to check, on your own computer, that
the reports in the packet have not changed. The check is free and needs no account.

## Before you start

- **Have the verification code ready.** It is 64 characters long, using the digits 0 to 9 and the
  letters a to f. The check calls it the root, or root hash. It was sent to you separately, by
  [how the code was sent]. If you do not have it, ask [contact].
- **Unpack the folder** if it came as a .zip file. The folder to check, also called the kit, is the
  one that holds `provenance.json` and a folder named `packet`.

Then check it in a browser or with Python. You do not need to do both.

## Check it in a browser

1. Open <https://compare.oversightproof.com/verify.html>.
2. Paste the verification code into the box on the page. Do this first, because the check starts as
   soon as you choose the folder. If you chose the folder first, paste the code and choose it again.
3. Select **Choose the kit folder** and choose `[kit folder]`. Your browser may ask whether the page
   can view or upload the files. Allow it: the page reads them in your browser and uploads nothing.
4. The page shows PASS or FAIL, and the details below it.

## Check it with Python

You need Python 3.11 or later, and nothing else. In the steps below, type `python3` instead of
`python` on macOS and Linux. On Windows, try `py` if `python` is not found.

1. Open <https://github.com/oversightproof/compare/blob/main/verify.py> and select **Download raw
   file**, the button with a down arrow above the file. Save the file beside `[kit folder]`, not
   inside it. The folder also holds a copy, but anyone who changed the packet could have changed that
   copy too. Get your own from the public repository, and type the address yourself if you are unsure
   of the link.
2. Open a terminal in the place where you saved it. On Windows 11, right-click an empty part of that
   folder and choose **Open in Terminal**. On a Mac, open the Terminal app, type `cd` and a space,
   drag the folder onto the window and press Return.
3. Run this command. Replace `[verification code]`, brackets included, with the code you were sent.

   ```
   python verify.py "[kit folder]" --expect-root [verification code]
   ```

   If nothing has changed, the first line is:

   ```text
   PASS: every file matches the manifest, and the root matches the one you supplied ([verification code]).
   ```

4. To see that the check can fail, replace the last character of the code with a different digit and
   run it again.

   ```
   python verify.py "[kit folder]" --expect-root [verification code with one character changed]
   ```

   The first line is now:

   ```text
   FAIL: the evidence packet did not verify.
   ```

## What PASS means

Every file the packet's manifest lists is unchanged since the code was made, and this is the packet
that code belongs to. The manifest is the packet's own list of its files.

PASS does **not** mean that:

- the records behind the packet were complete or true;
- the reports follow from those records, because re-deriving the reports needs OversightProof
  itself;
- the human review was adequate, or any regulation has been met. That judgment belongs to the
  accountable owner.

Read the rest of the first line, and the lines below it. They give the number of files checked and
the root, which should be your code. You may also see:

- **`PASS (internally consistent)`** means the check ran without the code. It shows only that the
  packet agrees with itself, which someone who altered it could arrange. Add the code and check
  again.
- **`PASS with redaction`** means the sender withheld the records behind the packet. Every other
  file was checked.
- **`header:`** says that the code does not cover the date and format version written in the
  manifest. Someone could change those two, and the separate hash of them called `header_sha256`,
  without changing the code.
- **`not checked:`** names a file that is in the folder but outside the packet. PASS says nothing
  about it. Four files are never checked and never named here: `LICENSE`, `VERIFY.md`,
  `provenance.json` and `verify.py`.

## If you do not see PASS

- **It says the root must be 64 characters.** Nothing was checked. The code is incomplete or
  mistyped, or the brackets are still there.
- **It says FAIL and names a file.** That file has changed, or is missing or extra. Lines that say
  the root does not match follow from it. The check does not say who changed the file, or why.
- **It says FAIL, names no file, and says the root does not match the one you supplied.** Compare
  your code with the one you were sent, character by character. If they are the same, this is not the
  packet the code belongs to.

Do not rely on a packet that fails. Tell [contact] what the check printed.

Copyright 2026 Oversight Proof LLC. You may copy, change and use this text for any purpose, without credit.
