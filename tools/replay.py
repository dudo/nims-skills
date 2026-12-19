"""Replay synthetic incident events. No operational side effects."""
import argparse
import json
import sys
from datetime import datetime

class InvalidEvent(ValueError):
    pass

def require(condition, message):
    if not condition:
        raise InvalidEvent(message)

def string(data, key):
    value = data.get(key)
    require(isinstance(value, str) and bool(value.strip()), f"{key} must be a nonempty string")
    return value

def strings(data, key):
    value = data.get(key)
    require(isinstance(value, list) and bool(value) and
            all(isinstance(v, str) and bool(v.strip()) for v in value),
            f"{key} must be a nonempty list of strings")
    return value

def instant(value):
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
        require(result.utcoffset() is not None, "time must include an offset")
        return result
    except (ValueError, AttributeError, TypeError) as exc:
        raise InvalidEvent("invalid time (use ISO 8601 with offset)") from exc

def replay(events):
    seen = set()
    incident = command = last_time = None
    closed = False
    reports, relationships, objectives, plans = {}, {}, {}, {}
    resources, assignments = {}, {}
    decisions = []
    for index, event in enumerate(events, 1):
        try:
            require(isinstance(event, dict), "event must be an object")
            eid = string(event, "id")
            kind = string(event, "type")
            actor = string(event, "actor")
            scope = string(event, "incident")
            time = instant(string(event, "time"))
            data = event.get("data")
            require(isinstance(data, dict), "data must be an object")
            require(eid not in seen, "duplicate event id")
            require(not closed, "incident is closed")
            require(last_time is None or time >= last_time, "record time moved backward")
            if incident is None:
                require(kind == "incident-opened", "first event must open an incident")
                require(actor == "facilitator", "only the synthetic facilitator can open an exercise")
                require(data.get("mode") == "exercise", "only exercise mode is supported")
                incident = scope
                command = string(data, "command")
            else:
                require(scope == incident, "incident scope changed")
                require(kind != "incident-opened", "incident is already open")
                if kind in {"relationship-verified", "objective-approved", "plan-approved",
                            "resource-registered", "assignment-ordered", "command-transferred",
                            "incident-closed"}:
                    require(actor == command, "actor lacks recorded command authority")
                    decisions.append({"event": eid, "actor": actor, "type": kind})
                if kind == "report-received":
                    for key in ("source", "location", "condition", "original"):
                        string(data, key)
                    at = string(data, "observation_time")
                    if at != "unknown":
                        require(instant(at) <= time, "observation occurs after receipt")
                    reports[eid] = {**data, "record_time": event["time"], "reporter": actor}
                elif kind == "relationship-proposed":
                    a, b = string(data, "from_report"), string(data, "to_report")
                    require(a in reports and b in reports and a != b, "relationship endpoints must be distinct reports")
                    string(data, "relation")
                    string(data, "reason")
                    relationships[eid] = {**data, "status": "proposed", "proposer": actor}
                elif kind == "relationship-verified":
                    proposal = string(data, "proposal")
                    require(proposal in relationships, "unknown relationship proposal")
                    require(relationships[proposal]["status"] == "proposed", "relationship is already verified")
                    evidence = strings(data, "evidence")
                    require(all(ref in reports for ref in evidence), "unknown evidence report")
                    edge = relationships[proposal]
                    require({edge["from_report"], edge["to_report"]}.issubset(evidence), "evidence must include both endpoints")
                    edge.update(status="verified", evidence=evidence, reviewer=actor, verification_event=eid)
                elif kind == "objective-approved":
                    for key in ("objective", "result", "measure"):
                        string(data, key)
                    objectives[eid] = dict(data)
                elif kind == "plan-approved":
                    string(data, "plan")
                    string(data, "period")
                    refs = strings(data, "objectives")
                    require(all(ref in objectives for ref in refs), "plan contains an unapproved objective")
                    plans[eid] = dict(data)
                elif kind == "resource-registered":
                    resource = string(data, "resource")
                    require(resource not in resources, "resource already exists")
                    capabilities = strings(data, "capabilities")
                    qualification = string(data, "qualification_evidence")
                    require(qualification.lower() != "unknown", "qualification evidence is unknown")
                    resources[resource] = {"capabilities": capabilities,
                        "qualification_evidence": qualification, "status": "registered"}
                elif kind in {"resource-checked-in", "resource-checked-out", "assignment-ordered"}:
                    rid = string(data, "resource")
                    require(rid in resources, "unknown resource")
                    resource = resources[rid]
                    require(actor in {command, rid}, "actor lacks recorded resource authority")
                    if kind == "resource-checked-in":
                        require(resource["status"] == "registered", "resource cannot check in")
                        resource["status"] = "available"
                    elif kind == "resource-checked-out":
                        require(resource["status"] == "available", "resource cannot check out while assigned or absent")
                        require(not any(a["status"] == "active" and a["supervisor"] == rid
                                        for a in assignments.values()), "resource supervises an active assignment")
                        resource["status"] = "checked-out"
                    else:
                        objective = string(data, "objective")
                        plan = string(data, "plan")
                        capability = string(data, "capability")
                        supervisor = string(data, "supervisor")
                        require(resource["status"] == "available", "resource is not available")
                        require(plan in plans and objective in plans[plan]["objectives"],
                                "assignment lacks approved plan and objective")
                        require(capability in resource["capabilities"], "resource lacks recorded capability")
                        require(supervisor != rid and (supervisor == command or
                            (supervisor in resources and resources[supervisor]["status"] in {"available", "assigned"})),
                            "supervisor is not active")
                        assignments[eid] = {**data, "status": "active", "ordered_by": actor}
                        resource.update(status="assigned", assignment=eid)
                elif kind == "assignment-completed":
                    aid = string(data, "assignment")
                    require(aid in assignments and assignments[aid]["status"] == "active", "assignment is not active")
                    assignment = assignments[aid]
                    rid = assignment["resource"]
                    require(actor in {command, rid}, "actor lacks recorded assignment authority")
                    assignment["status"] = "completed"
                    resources[rid].update(status="available")
                    resources[rid].pop("assignment")
                elif kind == "command-transferred":
                    incoming = string(data, "incoming")
                    require(incoming != command, "incoming command must differ")
                    string(data, "briefing")
                    require(data.get("incoming_confirmed") is True and data.get("notified") is True,
                            "transfer requires confirmation and notification")
                    require(not any(a["status"] == "active" and a["supervisor"] == command
                                    for a in assignments.values()), "reconcile active reporting relationships before transfer in this example")
                    command = incoming
                elif kind == "incident-closed":
                    string(data, "disposition")
                    require(all(r["status"] == "checked-out" for r in resources.values()), "resources remain unreconciled")
                    closed = True
                else:
                    raise InvalidEvent(f"unsupported event type: {kind}")
            seen.add(eid)
            last_time = time
        except InvalidEvent as exc:
            raise InvalidEvent(f"record {index}: {exc}") from exc
    require(incident is not None, "empty event log")
    return {
        "mode": "exercise", "incident": incident, "command": command,
        "status": "closed" if closed else "open", "event_count": len(seen),
        "reports": reports, "relationships": relationships, "objectives": objectives,
        "plans": plans, "resources": resources, "assignments": assignments, "decisions": decisions,
        "attention": {
            "unknown_locations": [key for key, r in reports.items() if r["location"] == "unknown"],
            "unverified_relationships": [key for key, r in relationships.items() if r["status"] == "proposed"],
            "available_resources": [key for key, r in resources.items() if r["status"] == "available"],
            "registered_not_checked_in": [key for key, r in resources.items() if r["status"] == "registered"],
        },
    }

def read_log(path):
    with open(path, encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log")
    args = parser.parse_args()
    try:
        snapshot = replay(read_log(args.log))
        print(json.dumps(snapshot, indent=2, sort_keys=True))
    except (OSError, ValueError) as exc:
        print(f"Invalid log: {exc}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
