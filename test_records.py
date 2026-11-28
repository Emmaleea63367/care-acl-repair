"""核对各资料源约定的基础引用和编码。"""
import hashlib
import json
import unittest

from peer import ROOT, load_fixture


class SourceContractTest(unittest.TestCase):
    def setUp(self):
        self.events = load_fixture(ROOT / "data" / "exchange.json")["events"]

    def stream(self, name):
        return [record["body"] for record in self.events if record["stream"] == name]

    def test_mount_and_handle_identifiers(self):
        old = {r["mount"]: r["root"] for r in self.stream("mounts") if r["rev"] == 1}
        self.assertEqual(old["M1"], old["M2"])
        moves = self.stream("migration")
        self.assertTrue(set(moves[0]["objects"]) < set(moves[1]["objects"]))
        self.assertEqual({r["state"] for r in self.stream("handles")}, {"open", "closed"})
        self.assertEqual(len({r["handle"] for r in self.stream("handles")}), 1)
