# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Oversight Proof LLC
# Licensed under the Apache License, Version 2.0. See the LICENSE file in this repository, or
# http://www.apache.org/licenses/LICENSE-2.0
"""CALLS CODE. The kit builder itself, ``kitcases``: two things its random changes must not do.

Run from the top of the repository, with nothing installed:

    python -m unittest discover -s tests -v

* ``seal()`` leaves a ``provenance.json`` that an earlier change made a link exactly as it is, and
  the file the link names too. Following it would write outside the kit, and a link that names
  nothing would stop the run.
* ``_edit_manifest()`` does not raise on a manifest entry that is not an object, in any of the
  three branches that read an entry.

Deterministic: every kit is a copy of the committed reference kit, and every "random" choice is a
number written in the test; nothing is timed.
"""

from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import kitcases  # noqa: E402


class Scripted:
    """A ``kitcases.Source`` that returns the numbers it was given, in order."""

    def __init__(self, *numbers: int) -> None:
        self.numbers = list(numbers)

    def randrange(self, start: int, stop: int | None = None, /) -> int:
        number = self.numbers.pop(0)
        assert 0 <= number < start, f"{number} is not below {start}"
        return number


class _KitTest(unittest.TestCase):
    def setUp(self) -> None:
        self.base = Path(tempfile.mkdtemp(prefix="kitcases-test-"))
        self.addCleanup(shutil.rmtree, self.base, True)
        self.kit = kitcases.fresh_kit(self.base)

    def resealed(self) -> dict[str, object]:
        """The manifest with one entry dropped, so sealing it gives a root the kit did not have."""
        manifest = kitcases.load_manifest(self.kit)
        del manifest["files"][0]
        return manifest


class SealAndALinkedProvenance(_KitTest):
    def test_a_provenance_reported_as_a_link_is_not_rewritten(self) -> None:
        """Runs everywhere: ``is_link`` is told that provenance.json is a link."""
        provenance = self.kit / kitcases.PROVENANCE
        before = provenance.read_bytes()
        old_root = kitcases.load_manifest(self.kit)["root_hash"]
        with mock.patch.object(kitcases, "is_link", lambda path: path == provenance):
            kitcases.seal(self.kit, self.resealed())
        self.assertNotEqual(kitcases.load_manifest(self.kit)["root_hash"], old_root)
        self.assertEqual(provenance.read_bytes(), before, "seal() rewrote a linked provenance.json")

    def test_the_file_a_linked_provenance_names_is_not_rewritten(self) -> None:
        if not kitcases.can_symlink(self.base):
            self.skipTest("this machine does not let an ordinary user create a symlink")
        provenance = self.kit / kitcases.PROVENANCE
        outside = self.base / "provenance-outside.json"
        shutil.move(str(provenance), str(outside))
        os.symlink(outside, provenance)
        before = outside.read_bytes()
        kitcases.seal(self.kit, self.resealed())
        self.assertEqual(outside.read_bytes(), before, "seal() wrote through the link")
        self.assertTrue(kitcases.is_link(provenance), "seal() replaced the link")

    def test_a_linked_provenance_that_names_nothing_does_not_stop_the_run(self) -> None:
        if not kitcases.can_symlink(self.base):
            self.skipTest("this machine does not let an ordinary user create a symlink")
        provenance = self.kit / kitcases.PROVENANCE
        provenance.unlink()
        os.symlink(self.base / "no-such-file.json", provenance)
        # choice 4 (the root), index 0, the first root in its list, then "re-seal".
        kitcases._edit_manifest(Scripted(4, 0, 0, 1), self.kit)
        self.assertTrue(kitcases.is_link(provenance))


class EditManifestAndAnEntryThatIsNotAnObject(_KitTest):
    def _manifest_with_entry(self, entry: object) -> None:
        manifest = kitcases.load_manifest(self.kit)
        manifest["files"] = [entry]
        (self.kit / kitcases.MANIFEST).write_bytes(json.dumps(manifest).encode("utf-8"))

    def _files(self) -> object:
        return kitcases.load_manifest(self.kit)["files"]

    def test_duplicating_it_does_not_raise(self) -> None:
        entries: tuple[object, ...] = (7, [[]], "ab")
        for entry in entries:
            with self.subTest(entry=entry):
                self._manifest_with_entry(entry)
                # choice 0 (a duplicated entry), index 0, then "do not re-seal".
                kitcases._edit_manifest(Scripted(0, 0, 0), self.kit)
                self.assertEqual(self._files(), [entry, entry])

    def test_replacing_its_path_does_not_raise(self) -> None:
        self._manifest_with_entry(7)
        # choice 2 (a path trick), index 0, the first trick, then "do not re-seal".
        kitcases._edit_manifest(Scripted(2, 0, 0, 0), self.kit)
        self.assertEqual(self._files(), [{"path": kitcases._PATH_TRICKS[0], "sha256": None}])

    def test_changing_its_hash_does_not_raise(self) -> None:
        self._manifest_with_entry(7)
        # choice 3 (another hash), index 0, the first hash, then "do not re-seal".
        kitcases._edit_manifest(Scripted(3, 0, 0, 0), self.kit)
        self.assertEqual(self._files(), [7])

    def test_an_object_entry_is_still_duplicated_as_before(self) -> None:
        """COUNTER-CASE: the ordinary entry, so the guard above is not passing over nothing."""
        entry = {"path": "a.json", "sha256": "0" * 64}
        self._manifest_with_entry(entry)
        kitcases._edit_manifest(Scripted(0, 0, 0), self.kit)
        self.assertEqual(self._files(), [entry, entry])


if __name__ == "__main__":
    unittest.main()
