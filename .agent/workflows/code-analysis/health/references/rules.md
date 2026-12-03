# Rules: Codebase Health Check

## Category weights

Weights sum to 100 (GBrain is not used in this repo).

| Category | Weight |
| :--- | :--- |
| Type check | 24.4 |
| Lint | 20.0 |
| Tests | 31.1 |
| Dead code | 14.4 |
| Shell lint | 10.0 |

## Scoring

- Each category scores 0 to 10 from its tool output: clean exit is 10, and the score drops as the error count rises.
- A skipped category has no score. Its weight is shared among the scored categories.
- Composite = sum of (score times weight) divided by the sum of the scored weights.
- If no category ran, there is no composite score.

## Trends

- Compare a run only with a prior run that has the same scored categories.
- If coverage differs, say "Coverage changed, scores are not comparable."

## Recommendations

Rank by weight times (10 minus score), highest first. Show only categories below 10.

## Important rules

1. Run the project's own tools. Do not replace their output with your own analysis.
2. Read only. Never fix issues.
3. Skipped is not failed. A tool that ran and failed is ERROR or FAILED.
4. Show raw output for failures (tail only).
5. Never show 10/10 for a run where no checks ran.
