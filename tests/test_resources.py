# SPDX-License-Identifier: Apache-2.0
# Copyright (c) 2026 Oversight Proof LLC
# Licensed under the Apache License, Version 2.0. See the LICENSE file in this repository, or
# http://www.apache.org/licenses/LICENSE-2.0
"""The documents in ``resources/`` keep their links, licenses, wording and commands right.

Run from the top of the repository, with nothing installed:

    python -m unittest discover -s tests -v

READS SOURCE, except ``Commands``, which CALLS CODE: it runs every ``verify.py`` command the
documents show against the sample kit and compares the result with the one printed under it.

It opens no network connection: an external link is only read, never followed.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import shlex
import subprocess
import sys
import unicodedata
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESOURCES = ROOT / "resources"
SAMPLE_KIT = "examples/kit/reference_packet"
REPOSITORY = "github.com/oversightproof/compare"

CC_BY = (
    "Copyright 2026 Oversight Proof LLC. Licensed under CC BY 4.0 "
    "(https://creativecommons.org/licenses/by/4.0/). Credit: OversightProof, "
    "https://www.oversightproof.com. The license does not cover our name or logo."
)
FREE = (
    "Copyright 2026 Oversight Proof LLC. You may copy, change and use this text for any purpose, "
    "without credit."
)
SHARE = (
    "Copyright 2026 Oversight Proof LLC. You may share this file unchanged. All other rights "
    "reserved."
)
#: The lines a document ends with. A document not named here ends with ``CC_BY`` alone.
LICENSE_LINES = {
    "how-to-check-this-packet.md": [FREE],
    "export-request.md": [
        "The request and the worksheet: " + FREE,
        "The readiness check: " + CC_BY,
    ],
    "security-answers.md": [SHARE],
    "format-versions.md": [SHARE],
}
#: What resources/README.md calls the license each file ends with.
LICENSE_NAMES = {
    "how-to-check-this-packet.md": "Free to use",
    "export-request.md": "Request and worksheet: free to use. Readiness check: CC BY 4.0",
    "security-answers.md": "Share unchanged",
    "format-versions.md": "Share unchanged",
    "LICENSE": "Creative Commons' own text",
}

BANNED = (
    "compliant",
    "certified",
    "guarantee",
    "unhackable",
    "proves oversight",
    "the standard for",
)

GLOSSARY_TERMS = {
    "accountable owner",
    "advisory evidence",
    "agent action log",
    "approver identity",
    "conformance kit",
    "coverage",
    "decision log",
    "drift",
    "edit, override and stop",
    "evidence packet",
    "evidence status",
    "fail",
    "floor",
    "gated and unattended",
    "integrity manifest",
    "local-first",
    "pass",
    "recipient",
    "rubber-stamping",
    "second reviewer",
    "tamper-evident",
    "timestamp",
    "verification code (root hash)",
    "verification kit",
    "verifier",
}

#: The official text of CC BY 4.0, https://creativecommons.org/licenses/by/4.0/legalcode.txt.
CC_BY_SHA256 = "9ba9550ad48438d0836ddab3da480b3b69ffa0aac7b7878b5a0039e7ab429411"
#: The text of format-versions.md, without its license line and the blank line before it.
FORMAT_VERSIONS_SHA256 = "b75cfdac54ec73858e63107489a3095902d3911e43a19142ec4ba5e73d24aa2c"

FENCE = re.compile(r"^ *```(\w*)\n(.*?)^ *```$", re.MULTILINE | re.DOTALL)
CODE_SPAN = re.compile(r"`([^`\n]+)`")
LINK = re.compile(r"\]\(([^)\s]+)\)")
BLANK = re.compile(r"\[[^\]\n]*\]")


def read(path: Path) -> str:
    return path.read_bytes().decode("utf-8")


def files() -> list[Path]:
    return sorted(RESOURCES.iterdir())


def documents() -> list[Path]:
    return [path for path in files() if path.name != "LICENSE"]


def without_code(text: str) -> str:
    return CODE_SPAN.sub("", FENCE.sub("", text))


def anchors(text: str) -> set[str]:
    """The anchors GitHub gives a document's headings."""
    found: set[str] = set()
    for title in re.findall(r"^#{1,6} +(.+?) *$", FENCE.sub("", text), re.MULTILINE):
        title = LINK.sub("", title.replace("[", "")).lower()
        slug = "".join(c for c in title if c.isalnum() or c in " -_").replace(" ", "-")
        name, number = slug, 0
        while name in found:
            number += 1
            name = f"{slug}-{number}"
        found.add(name)
    return found


def exists_exactly(path: Path) -> bool:
    """True if ``path`` is in the repository under this exact spelling, letter case included."""
    here = ROOT
    for part in path.relative_to(ROOT).parts:
        if part not in {entry.name for entry in here.iterdir()}:
            return False
        here = here / part
    return True


def broken_links(document: Path) -> list[str]:
    text = without_code(read(document))
    targets = LINK.findall(text)
    broken = [] if len(targets) == text.count("](") else ["a link this test cannot read"]
    for target in targets:
        if re.match(r"[a-z]+:", target):
            continue
        name, _, anchor = target.partition("#")
        # normpath, not resolve(): on Windows resolve() corrects the letter case it is given.
        path = Path(os.path.normpath(document.parent / name)) if name else document
        if not path.is_relative_to(ROOT) or not exists_exactly(path):
            broken.append(target)
        elif anchor and (path.suffix != ".md" or anchor not in anchors(read(path))):
            broken.append(target)
    return broken


class Links(unittest.TestCase):
    def test_every_relative_link_and_anchor_resolves(self) -> None:
        for document in [*documents(), ROOT / "README.md"]:
            with self.subTest(document=document.name):
                self.assertEqual(broken_links(document), [])

    def test_there_are_links_to_check(self) -> None:
        targets = LINK.findall("".join(without_code(read(path)) for path in documents()))
        self.assertTrue(any(target.startswith("../") for target in targets))
        self.assertTrue(any("#" in target for target in targets))

    def test_every_github_link_is_to_this_repository(self) -> None:
        for path in documents():
            text = read(path)
            with self.subTest(document=path.name):
                for link in re.findall(r"github\.com[^\s)>\"`]*", text, re.IGNORECASE):
                    self.assertRegex(link, rf"^{re.escape(REPOSITORY)}(?![\w-])")
                for name in re.findall(r"\boversightproof/[\w.-]*", text, re.IGNORECASE):
                    self.assertRegex(name, r"^oversightproof/compare\b(?!-)")


class Licenses(unittest.TestCase):
    def test_every_document_ends_with_its_own_license_line(self) -> None:
        for path in documents():
            expected = LICENSE_LINES.get(path.name, [CC_BY])
            text = read(path)
            with self.subTest(document=path.name):
                self.assertTrue(text.endswith("\n\n" + "\n\n".join(expected) + "\n"))
                self.assertEqual(text.count("Copyright 2026"), len(expected))

    def test_the_license_file_is_the_official_text(self) -> None:
        data = (RESOURCES / "LICENSE").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), CC_BY_SHA256)

    def test_the_list_names_every_file_and_its_license(self) -> None:
        rows = re.findall(
            r"^\| \[([^\]]+)\]\(([^)]+)\) \| .+ \| ([^|]+) \|$",
            read(RESOURCES / "README.md"),
            re.MULTILINE,
        )
        listed = {name: license_name for name, target, license_name in rows if name == target}
        expected = {path.name: LICENSE_NAMES.get(path.name, "CC BY 4.0") for path in files()}
        self.assertEqual(len(rows), len(expected))
        self.assertEqual(listed, expected)


class Wording(unittest.TestCase):
    def test_no_banned_word(self) -> None:
        for path in documents():
            text = " ".join(read(path).split()).casefold()
            with self.subTest(document=path.name):
                self.assertEqual([word for word in BANNED if word in text], [])

    def test_no_local_path(self) -> None:
        local = re.compile(r"\b[a-z]:\\|[\\/](?:users|home)[\\/]|%\w+%\\|~[\\/]", re.IGNORECASE)
        for path in files():
            with self.subTest(document=path.name):
                self.assertEqual(local.findall(read(path)), [])

    def test_no_invisible_or_control_character(self) -> None:
        for path in files():
            hidden = {
                f"U+{ord(c):04X}"
                for c in read(path)
                if c not in "\n " and unicodedata.category(c)[0] in "CZ"
            }
            with self.subTest(document=path.name):
                self.assertEqual(hidden, set())

    def test_the_glossary_holds_the_agreed_terms(self) -> None:
        text = read(RESOURCES / "glossary.md")
        terms = [term.casefold() for term in re.findall(r"^#{2,6} +(.+)$", text, re.MULTILINE)]
        self.assertEqual(sorted(terms), sorted(GLOSSARY_TERMS))

    def test_every_column_name_is_in_the_snapshot_contract(self) -> None:
        word = re.compile(r"[A-Za-z_]\w*")
        contract = read(ROOT / "docs" / "v1" / "snapshot_contract.md")
        known = {name for span in CODE_SPAN.findall(contract) for name in word.findall(span)}
        text = read(RESOURCES / "export-request.md")
        used = {name for span in CODE_SPAN.findall(text) for name in word.findall(span)}
        used |= set(re.findall(r"\b[a-z]+(?:_[a-z]+)+\b", LINK.sub("", text)))
        self.assertLessEqual({"decision_id", "item_id", "reviewer_id", "decided_at"}, used)
        self.assertEqual(used - known, set())

    def test_format_versions_is_the_agreed_text(self) -> None:
        text = read(RESOURCES / "format-versions.md").removesuffix(f"\n{SHARE}\n")
        self.assertEqual(hashlib.sha256(text.encode()).hexdigest(), FORMAT_VERSIONS_SHA256)


def commands() -> list[tuple[str, str, str]]:
    """Each ``verify.py`` command shown, as (document, command, the result block after it)."""
    found = []
    for path in documents():
        blocks = FENCE.findall(read(path))
        for index, (kind, body) in enumerate(blocks):
            for line in body.splitlines():
                if kind != "text" and re.search(r"\bverify\.py\b", line):
                    after = blocks[index + 1] if index + 1 < len(blocks) else ("", "")
                    found.append((path.name, line.strip(), after[1] if after[0] == "text" else ""))
    return found


class Commands(unittest.TestCase):
    """Every ``verify.py`` command shown gives, on the sample kit, the result printed under it."""

    @classmethod
    def setUpClass(cls) -> None:
        manifest = json.loads(read(ROOT / SAMPLE_KIT / "packet" / "integrity_manifest.json"))
        code = manifest["root_hash"]
        cls.blanks = {
            "[kit folder]": SAMPLE_KIT,
            "[verification code]": code,
            "[verification code with one character changed]": ("1" if code[0] == "0" else "0")
            + code[1:],
        }

    def fill(self, text: str) -> str:
        for blank, value in self.blanks.items():
            text = text.replace(blank, value)
        self.assertEqual(BLANK.findall(text), [], "a blank this test does not know")
        return text

    def test_every_command_gives_the_result_shown(self) -> None:
        for name, command, result in commands():
            with self.subTest(document=name, command=command):
                self.assertTrue(result, "no ```text block with the result follows the command")
                program, *arguments = shlex.split(self.fill(command))
                self.assertIn(program, ("python", "python3"))
                done = subprocess.run(
                    [sys.executable, *arguments],
                    cwd=ROOT,
                    capture_output=True,
                    encoding="utf-8",
                    check=False,
                )
                shown = [line.strip() for line in self.fill(result).splitlines()]
                printed = done.stdout.splitlines()[: len(shown)]
                self.assertEqual(len(printed), len(shown), done.stderr)
                for expected, actual in zip(shown, printed, strict=True):
                    if expected.endswith(" ..."):
                        self.assertTrue(actual.startswith(expected[:-4]), actual)
                    else:
                        self.assertEqual(actual.strip(), expected)
                self.assertEqual(done.returncode, 0 if shown[0].startswith("PASS") else 1)

    def test_a_right_code_and_a_wrong_code_are_both_shown(self) -> None:
        shown = {
            (command.partition("--expect-root ")[2], result.strip()[:4])
            for _, command, result in commands()
        }
        self.assertIn(("[verification code]", "PASS"), shown)
        self.assertIn(("[verification code with one character changed]", "FAIL"), shown)

    def test_no_command_hides_in_a_sentence(self) -> None:
        """A command in running text would not be run by the test above, so none may be there."""
        for path in documents():
            spans = CODE_SPAN.findall(FENCE.sub("", read(path)))
            hidden = [s for s in spans if re.search(r"\bverify\.py\s+\S", s)]
            with self.subTest(document=path.name):
                self.assertEqual(hidden, [])


if __name__ == "__main__":
    unittest.main()
