"""LLM Integration & AI Workflow Engineer Project.
Synthetic European service desk: validated webhook, tool dispatch, approval gate,
idempotency, transient error retry, structured audit. No live API or client data.
Run: python workflow.py
"""
from dataclasses import dataclass, field

@dataclass
class Workflow:
    completed: dict = field(default_factory=dict)
    audit: list = field(default_factory=list)
    writes: int = 0

    def handle(self, event, tool):
        if not isinstance(event, dict) or not isinstance(event.get("event_id"), str) or not event["event_id"]:
            return {"status": "invalid"}
        key = event["event_id"]
        fingerprint = (event.get("action"), event.get("approved"), event.get("ticket"))
        if key in self.completed:
            previous, result = self.completed[key]
            return result if previous == fingerprint else {"status": "conflict"}
        if event.get("action") != "close_ticket" or not isinstance(event.get("ticket"), str):
            return {"status": "invalid"}
        if event.get("approved") is not True:
            self.audit.append((key, "blocked"))
            return {"status": "needs_approval"}
        for attempt in range(2):
            try:
                tool(key, event["ticket"])
                self.writes += 1
                result = {"status": "closed"}
                self.completed[key] = (fingerprint, result)
                self.audit.append((key, "closed"))
                return result
            except TimeoutError:
                self.audit.append((key, "timeout"))
        return {"status": "retry_exhausted"}

def main():
    w = Workflow()
    attempts = []
    def tool(key, ticket):
        attempts.append((key, ticket))
        if len(attempts) == 1:
            raise TimeoutError()
    base = {"event_id": "e1", "action": "close_ticket", "ticket": "T1", "approved": True}
    assert w.handle({}, tool)["status"] == "invalid"
    assert w.handle(dict(base, approved=False), tool)["status"] == "needs_approval"
    assert w.handle(dict(base, action="unknown"), tool)["status"] == "invalid"
    assert w.handle(base, tool)["status"] == "closed" and len(attempts) == 2
    assert w.handle(base, tool)["status"] == "closed" and w.writes == 1
    assert w.handle(dict(base, ticket="T2"), tool)["status"] == "conflict"
    def unavailable(*args):
        raise TimeoutError()
    assert w.handle(dict(base, event_id="e2"), unavailable)["status"] == "retry_exhausted"
    assert w.writes == 1
    print("8/8 regression checks passed")
    print(w.audit)
    print("Limit: simulated tools only. Production requires durable idempotency, auth and reconciliation of uncertain writes.")

if __name__ == "__main__":
    main()
