# How we treat packet format versions

Packets made with version 2 or later of the integrity format record that version.

**What we intend.** Once a format version is released, we intend to keep its file layout and the
way it is checked the same, and to keep our current verifier able to check it. If we need a change
that would break this, we plan to give the format a new version number and leave the old one as it
was.

**When that could change.** We may need to act differently to fix a security problem or an error,
or because something we depend on changes. For example, a security fix may make the verifier refuse
a packet that an earlier release accepted.

**What we would do.** We would aim to describe the change in the changelog, say which versions it
affects, and explain what to do with packets you already have.

**What you can do.** Keep a copy of the verifier release you used alongside your packet, outside the
`packet/` folder. It runs offline, so it does not depend on us to keep working.

This describes our intended practice. It is not a warranty or a contract term, and it may change.
If you have a signed agreement with us, that agreement controls.

Copyright 2026 Oversight Proof LLC. You may share this file unchanged. All other rights reserved.
