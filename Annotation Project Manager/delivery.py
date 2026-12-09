"""Independent annotation delivery simulation: fictional UK retail support dataset.
Run: python delivery.py. Standard library only."""
from dataclasses import dataclass
from math import ceil
@dataclass(frozen=True)
class Batch:
    name: str
    submitted: int
    audited: int
    defects: int
    critical: int
    hours: float
    def release(self):
        if not 0 < self.audited <= self.submitted or not 0 <= self.critical <= self.defects <= self.audited:
            raise ValueError("Invalid sample counts")
        return self.audited >= ceil(.1*self.submitted) and self.critical == 0 and self.defects/self.audited <= .05
batches=[Batch("A",400,40,1,0,20),Batch("B",350,35,3,0,18),Batch("C",250,25,1,1,14)]
def report(batches):
    submitted=sum(b.submitted for b in batches)
    released=sum(b.submitted for b in batches if b.release())
    audited=sum(b.audited for b in batches)
    defects=sum(b.defects for b in batches)
    hours=sum(b.hours for b in batches)
    return {"submitted":submitted,"released":released,"held":submitted-released,
            "sample_accuracy":(audited-defects)/audited,"throughput_per_hour":submitted/hours,
            "cost_usd":hours*20}
if __name__=="__main__":
    result=report(batches)
    assert result["released"]==400
    assert result["held"]==600
    assert result["sample_accuracy"]==.95
    assert result["cost_usd"]==1040
    assert not Batch("D",100,5,0,0,2).release()
    assert not Batch("E",100,10,1,1,4).release()
    print(result)
    for b in batches: print(b.name, "RELEASE" if b.release() else "HOLD")
