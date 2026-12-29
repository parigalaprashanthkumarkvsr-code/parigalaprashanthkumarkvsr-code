import json
import unittest
from copy import deepcopy
from unittest.mock import patch, MagicMock
from billing import Billing, INVOICES, ORDERS, POSTED, RECEIVED
from support import Support
from engine import run, ollama_selector
from demo import investigate


class TicketTests(unittest.TestCase):
    def test_four_queues(self):
        for query, expected in [("My account is locked", "Identity"), ("Wi-Fi is slow", "Network"),
                                ("Printer shows paper jam", "Printing"), ("Outlook mail delayed", "Email")]:
            with self.subTest(query=query):
                result = run(Support(query))
                self.assertIn(expected, result["action"])
                self.assertEqual(result["status"], "Draft handoff")

    def test_vague_ticket(self):
        for q in ["It stopped working", "broken again", "slow", "I need help"]:
            self.assertEqual(run(Support(q))["status"], "Clarify")

    def test_conflicting_services(self):
        self.assertEqual(run(Support("vpn printer offline"))["status"], "Clarify")

    def test_incident_shortcut(self):
        r = run(Support("VPN disconnected for the whole team"))
        self.assertIn("INC-17", r["action"])
        self.assertIn("multiple users", r["action"])
        self.assertNotIn("lookup_article", [step["tool"] for step in r["trace"]])

    def test_article_when_no_incident(self):
        self.assertIn("KB-31", run(Support("printer offline"))["action"])

    def test_bad_input(self):
        for q in ["  ", None, "x"*601]:
            with self.assertRaises(ValueError):
                Support(q)


class BillingTests(unittest.TestCase):
    def test_clean(self):
        self.assertEqual(run(Billing("INV-101"))["status"], "Checks passed")

    def test_duplicate_ends_early(self):
        r = run(Billing("INV-102"))
        self.assertEqual(r["status"], "Duplicate")
        self.assertEqual(len(r["trace"]), 2)

    def test_multiple_exceptions(self):
        a = run(Billing("INV-103"))["action"]
        self.assertIn("+800.00", a)
        self.assertIn("received 3", a)

    def test_missing_reference_needs_human(self):
        r = run(Billing("INV-104"))
        self.assertEqual(r["status"], "Missing order")
        self.assertIn("confirm PO-71", r["action"])

    def test_vendor_mismatch(self):
        self.assertEqual(run(Billing("INV-105"))["status"], "Order mismatch")

    def test_excess_units(self):
        self.assertIn("above order: 1", run(Billing("INV-106"))["action"])

    def test_missing_receipt(self):
        with patch.dict(RECEIVED, {}, clear=True):
            self.assertIn("Missing delivery", run(Billing("INV-101"))["action"])

    def test_no_mutation(self):
        tables = [INVOICES, ORDERS, RECEIVED, POSTED]
        before = deepcopy(tables)
        for key in INVOICES:
            run(Billing(key))
        self.assertEqual(tables, before)


class ControllerTests(unittest.TestCase):
    def test_mandatory_checks_survive_reordering(self):
        for key in INVOICES:
            local = run(Billing(key))
            reordered = run(Billing(key), lambda choices, observations: choices[-1])
            self.assertEqual(local["action"], reordered["action"])

    def test_unlisted_action_rejected(self):
        r = run(Billing("INV-102"), lambda *_: "post_payment")
        self.assertTrue(r["warnings"])
        self.assertEqual(r["status"], "Duplicate")

    def test_model_unavailable(self):
        r = run(Support("printer offline"), MagicMock(side_effect=TimeoutError))
        self.assertTrue(r["warnings"])
        self.assertIn("KB-31", r["action"])

    @patch("engine.urlopen")
    def test_chat_adapter(self, send):
        message = {"message": {"content": '{"tool":"assess_scope"}'}}
        send.return_value.__enter__.return_value.read.return_value = json.dumps(message).encode()
        r = run(Support("vpn connection"), ollama_selector)
        self.assertEqual(r["trace"][1]["via"], "Ollama")
        self.assertEqual(r["trace"][1]["tool"], "assess_scope")

    def test_budget(self):
        self.assertEqual(run(Billing("INV-101"), limit=1)["status"], "Incomplete")

    def test_reject_unknown(self):
        for kind, q in [("billing", "INV-900"), ("other", "hello")]:
            with self.assertRaises(ValueError):
                investigate(kind, q)


if __name__ == "__main__":
    unittest.main()
