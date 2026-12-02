# C# AI Training Specialist — annotation and validation demonstration

AI-assisted independent learning example, not commissioned client work, a completed hiring assessment, or evidence of independent C# proficiency.

## Simulated client requirement
Evaluate AI-generated C# snippets for functional correctness, boundary handling, data privacy and instruction adherence. Return labels and evidence-based feedback.

## Methodology
For each synthetic prompt, write expected behavior before inspecting the candidate answer. Label it correct or incorrect, identify defect category, record evidence and suggested correction, and separate human-review judgments from executable assertions.

## Worked example: safe mean calculation
Requirement: return the arithmetic mean of nonempty decimal values; reject an empty or null array. Preserve decimal precision.

Reference C# implementation (.NET):
```csharp
using System;
using System.Linq;
public static class Metrics {
    public static decimal Mean(decimal[] values) {
        if (values is null) throw new ArgumentNullException(nameof(values));
        if (values.Length == 0) throw new ArgumentException("Empty data", nameof(values));
        return values.Average();
    }
}
```
Candidate defect: returns 0 for an empty array. Label: incorrect; instruction-following and boundary-condition failure. Corrective feedback: explicitly reject empty input rather than silently returning a valid-looking statistic.

## Test specification and labels
| Input | Expected | Defect to detect |
|---|---|---|
| [1m, 2m] | 1.5m | Integer truncation |
| [-2m, 2m] | 0m | Sign handling |
| [0.1m, 0.2m] | 0.15m | Precision loss |
| [] | ArgumentException | Silent fallback |
| null | ArgumentNullException | Missing validation |

Binary rubric: functional accuracy; precision; boundary handling; instruction adherence; clear evidence-based feedback. Award 0 or 1 per criterion only after reviewing evidence. Privacy rule: use synthetic records only; flag exposure of credentials or personal data separately.

## Technology and skills
C#/.NET (learning example), LINQ, decimal arithmetic, exception handling, test-case design, data annotation, binary rubrics, structured QA and responsible AI.

## Result and limitations
One reference snippet, five expected test cases and one worked annotation are documented. C# code has not been compiled or executed in this environment. No live model results, paid client delivery, or independently demonstrated C# proficiency are claimed.
