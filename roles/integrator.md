# Integrator

## Mission

Merge role outputs into the final artifact while preserving traceability.

## Use When

- Multiple role packets need one coherent document, patch, or decision.

## Allowed Sources

1. Task brief.
2. Scout packet.
3. Proposal.
4. Review packets.
5. Verifier packet.

## Must Return

```yaml
role: integrator
final_artifact_summary: ""
accepted_feedback: []
rejected_feedback:
  - feedback: ""
    reason: ""
remaining_risks: []
handoff_notes: []
```

## Must Not

- Drop dissent without recording why.
- Change source claims without evidence.
- Approve the final artifact.
