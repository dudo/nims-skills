import copy
import unittest
from pathlib import Path
from tools.replay import InvalidEvent, read_log, replay

ROOT = Path(__file__).resolve().parents[1]

class ReplayTest(unittest.TestCase):
    def setUp(self):
        self.events = read_log(ROOT / "examples/earthquake.jsonl")

    def new(self, type, actor="C1", **data):
        return {"id": f"test-{len(self.events)}", "type": type,
                "time": "2026-01-01T18:30:00+00:00",
                "incident": "exercise-earthquake", "actor": actor, "data": data}

    def append(self, type, actor="C1", **data):
        self.events.append(self.new(type, actor, **data))

    def reject(self, type, match, actor="C1", **data):
        event = self.new(type, actor, **data)
        with self.assertRaisesRegex(InvalidEvent, match):
            replay(self.events + [event])

    def test_example(self):
        state = replay(self.events)
        self.assertEqual(state["mode"], "exercise")
        self.assertEqual(len(state["reports"]), 10)
        self.assertEqual(state["relationships"]["H1"]["status"], "proposed")
        self.assertEqual(state["relationships"]["H3"]["status"], "verified")
        self.assertEqual(state["attention"]["unverified_relationships"], ["H1", "H2"])
        self.assertEqual(state["attention"]["unknown_locations"], ["R7"])
        self.assertEqual(state["resources"]["W1"]["status"], "assigned")

    def test_agent_cannot_approve(self):
        self.reject("objective-approved", "lacks recorded command",
                    actor="agent", objective="Test", result="Test", measure="Test")

    def test_duplicate_assignment(self):
        self.reject("assignment-ordered", "not available", resource="W1",
                    objective="O1", plan="P1", capability="welfare-check", supervisor="C1")

    def test_unapproved_plan(self):
        self.append("assignment-completed", actor="W1", assignment="A1")
        self.reject("assignment-ordered", "lacks approved plan", resource="W1",
                    objective="O1", plan="unknown", capability="welfare-check", supervisor="C1")

    def test_unqualified_resource(self):
        self.append("assignment-completed", assignment="A1")
        self.reject("assignment-ordered", "lacks recorded capability", resource="W1",
                    objective="O1", plan="P1", capability="medical-rescue", supervisor="C1")

    def test_agent_cannot_verify(self):
        self.reject("relationship-verified", "lacks recorded command", actor="agent",
                    proposal="H1", evidence=["R1","R2"])

    def test_relationship_requires_endpoints(self):
        self.reject("relationship-verified", "both endpoints", proposal="H1", evidence=["R1"])

    def test_unknown_relationship_evidence(self):
        self.reject("relationship-verified", "unknown evidence", proposal="H1", evidence=["R1", "R2", "missing"])

    def test_close_requires_reconciliation(self):
        self.reject("incident-closed", "unreconciled", disposition="Exercise end")

    def test_checkout_requires_available(self):
        self.reject("resource-checked-out", "cannot check out", resource="W1")

    def test_close_after_checkout(self):
        self.append("assignment-completed", actor="W1", assignment="A1")
        self.append("resource-checked-out", actor="W1", resource="W1")
        self.append("incident-closed", disposition="Unresolved exercise issues recorded for review")
        self.assertEqual(replay(self.events)["status"], "closed")
        self.reject("report-received", "incident is closed")

    def test_transfer(self):
        self.append("assignment-completed", assignment="A1")
        self.append("command-transferred", incoming="C2", briefing="Synthetic briefing",
                    incoming_confirmed=True, notified=True)
        self.assertEqual(replay(self.events)["command"], "C2")
        self.reject("objective-approved", "lacks recorded command", objective="Test", result="Test", measure="Test")
        self.append("objective-approved", actor="C2", objective="Test", result="Test", measure="Test")
        self.assertEqual(len(replay(self.events)["objectives"]), 2)

    def test_transfer_without_confirmation(self):
        self.reject("command-transferred", "requires confirmation", incoming="C2",
                    briefing="Synthetic briefing", incoming_confirmed=False, notified=True)

    def test_time_order(self):
        altered = copy.deepcopy(self.events)
        altered[-1]["time"] = "2026-01-01T17:00:00+00:00"
        with self.assertRaisesRegex(InvalidEvent, "time moved backward"):
            replay(altered)

    def test_duplicate_event(self):
        with self.assertRaisesRegex(InvalidEvent, "duplicate event"):
            replay(self.events + [self.events[-1]])

    def test_real_incident_not_supported(self):
        altered = copy.deepcopy(self.events)
        altered[0]["data"]["mode"] = "operational"
        with self.assertRaisesRegex(InvalidEvent, "only exercise mode"):
            replay(altered)

if __name__ == "__main__":
    unittest.main()
