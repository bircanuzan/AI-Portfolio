"""Deterministic QA of fictional answer fixtures; not a live LLM evaluator."""
import json
import math
from decimal import Decimal
from pathlib import Path


def reference(i):
    s=i["source"]; a=i["candidate_a"]; b=i["candidate_b"]
    def labels(c):
        return (c["city"]!=s["city"],any(c[k]!=s[k] for k in ("end_date","discount","colour")),c["register"]!=s["register"])
    x=labels(a); y=labels(b)
    return {"a_message_drift":x[0],"a_hallucination":x[1],"a_tone_issue":x[2],"b_message_drift":y[0],"b_hallucination":y[1],"b_tone_issue":y[2],"visual_attribute_mismatch":i["visual_description"]!=s["colour"]}


def match(actual, expected):
    if isinstance(expected, bool):
        return type(actual) is bool and actual == expected
    if isinstance(expected, (int, float)):
        return type(actual) in (int, float) and math.isclose(actual, expected, abs_tol=0.005, rel_tol=0)
    return type(actual) is type(expected) and actual == expected


def grade(candidate, expected, critical=None):
    errors = [k for k, v in expected.items() if not match(candidate.get(k), v)]
    return {"auto_points": round(40*(len(expected)-len(errors))/len(expected),2), "auto_max":40,
            "manual_points":None,"manual_max":60,"errors":errors,
            "critical_fail":critical is not None and critical in errors}


def load():
    return json.loads(Path(__file__).with_name("case.json").read_text(encoding="utf-8"))


def run():
    case=load()
    expected=reference(case["inputs"])
    if expected != case["reference"]:
        raise ValueError("Reference fixture does not reconcile")
    return [{"id":c["id"], **grade(c["answers"],expected,case["critical_field"])} for c in case["candidates"]]


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2))
