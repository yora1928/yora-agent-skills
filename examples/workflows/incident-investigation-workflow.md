# Example Workflow: Defensive Log Investigation

## User request

> Summarize these sanitized application authentication logs into a timeline. Highlight anomalies, but do not identify or speculate about a person.

## Expected sequence

1. Record the source, time range, and timezone.
2. Parse timestamps while preserving source values.
3. Group related events using fields present in the logs.
4. Separate observed events from hypotheses.
5. Note missing context and alternative explanations.
6. Recommend safe follow-up checks for the system owner.

## Expected report shape

- Scope and data quality
- Timeline
- Direct observations
- Hypotheses and confidence
- Recommended follow-up
- Evidence gaps
