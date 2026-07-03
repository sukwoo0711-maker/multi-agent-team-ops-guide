# Team Topologies

## Selection Rule

Choose the smallest topology that can produce independent evidence and review.

```text
team_size = smallest set of roles that covers:
  facts + proposal + adversarial review + verification
```

If a role does not reduce uncertainty, remove it.

## Topology A: Solo Orchestrator

Use for:

- simple edits;
- short explanations;
- one-command status checks;
- tasks with no meaningful independent evidence.

Team:

- Orchestrator only.

Risk:

- Fast, but low independent challenge.

## Topology B: Fast Loop

Use for:

- small research;
- small public docs;
- decisions where one hard review is enough.

Team:

- Orchestrator
- Scout
- Adversarial Reviewer

Why it works:

- Scout prevents guessing.
- Adversarial Reviewer prevents overclaiming.
- Orchestrator keeps decision authority.

## Topology C: Decision Board

Use for:

- public guide documents;
- architecture decisions;
- policies;
- durable project rules.

Team:

- Orchestrator
- Scout
- Proposer
- Adversarial Reviewer
- Supportive Reviewer
- Verifier

Why it works:

- Proposer creates a coherent plan.
- Adversarial Reviewer tries to break it.
- Supportive Reviewer prevents useful ideas from being discarded.
- Verifier checks evidence.

## Topology D: Implementation Pod

Use for:

- code changes;
- test additions;
- documentation generation with validation.

Team:

- Orchestrator
- Patch Worker
- Test Worker or Verifier
- Adversarial Reviewer
- Integrator

Rules:

- Only one Worker owns a file at a time.
- Use a branch or worktree for each code-producing Worker when the tool supports isolated
  workspaces.
- Verifier must not be the same role as Patch Worker.

## Topology E: Research Council

Use for:

- trend reports;
- market scans;
- high-stakes recommendations;
- evidence-heavy public writing.

Team:

- GitHub Scout
- Official Docs Scout
- Community Scout
- Security Scout
- Evidence Verifier
- Orchestrator

Rules:

- Keep primary and secondary evidence separate.
- Rank by observable signals.
- Record collection date and limits.
- Do not convert community enthusiasm into normative rules without primary support.

## Cost Guardrails

Set these before starting:

- max agents;
- max turns per agent;
- max runtime;
- max tool calls;
- max context size;
- rework limit;
- escalation condition.

Default:

```yaml
max_agents: 5
max_turns_per_agent: 3
max_rework_rounds: 2
max_parallel_writers_per_file: 1
stop_if:
  - evidence is missing
  - reviewers disagree on a blocking risk
  - verifier cannot reproduce a claim
```
