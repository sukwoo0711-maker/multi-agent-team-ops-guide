# Multi-Agent Team Ops Guide

A practical, model-agnostic guide for running efficient AI agent teams without turning
every task into an expensive swarm.

Research window: 2026-06-03 through 2026-07-03 KST.
Last checked: 2026-07-03 KST.

## Core Conclusion

The sampled signals do not support "spawn more agents" as a universal rule. The
strongest practical pattern is:

> Keep one accountable Orchestrator. Add a small number of specialized agents only when
> they have separate evidence to gather, separate judgments to make, or separate artifacts
> to verify.

The sources sampled across official docs, GitHub metadata, YouTube, and community
discussion point in the same direction:

- High-star, recently active GitHub repositories cluster around agent platforms, skills
  frameworks, orchestration frameworks, and testing/red-team tools.
- Sampled high-view YouTube videos cluster around practical workflows: local agentic
  workflows, Claude subagents, Codex, and agent loops.
- Reddit, Hacker News, and GeekNews discussions focus on cost, usage limits, worktrees,
  AGENTS.md, skills, hooks, and explicit subagent instructions.
- Official docs emphasize specialized instructions, separate context, tool permissions,
  handoffs, guardrails, tracing, and human review.

## The Default Team

Use this team for serious work. Shrink it for small tasks.

| Role | Count | Purpose | Primary Documents |
|---|---:|---|---|
| Orchestrator | 1 | Owns goal, decomposition, budget, final decision. | `AGENTS.md`, task brief, `docs/team-topologies.md` |
| Scout | 1 | Finds facts, source links, files, constraints. | `roles/scout.md`, source docs, target repo docs |
| Proposer | 1 | Turns facts into a concrete plan or patch strategy. | `roles/proposer.md`, task brief, Scout packet |
| Adversarial Reviewer | 1 | Looks for failure, overclaiming, missing tests, risk. | `roles/adversarial-reviewer.md`, acceptance criteria |
| Supportive Reviewer | 1 | Finds what is strong and how to preserve it. | `roles/supportive-reviewer.md`, acceptance criteria |
| Verifier | 1 | Runs tests/checks and verifies evidence. | `roles/verifier.md`, commands, logs, artifacts |
| Patch Worker | optional | Applies bounded code or document changes. | `roles/patch-worker.md`, task brief, assigned files |
| Test Worker | optional | Runs or extends checks independently from the patch author. | `roles/test-worker.md`, acceptance criteria |
| Integrator | 1 optional | Merges decisions into final output. | `roles/integrator.md`, review packets |

Minimum useful setup:

- Small task: Orchestrator only.
- Small code/document change: Orchestrator + Verifier.
- Research task: Orchestrator + Scout + Adversarial Reviewer.
- Design decision: Orchestrator + Scout + Proposer + Adversarial Reviewer + Supportive
  Reviewer.
- Implementation: Orchestrator + Patch Worker + Test Worker/Verifier + Adversarial Reviewer.

## Team Operating Rule

Do not add agents for drama. Add agents for independence.

Spawn or assign a role only when all are true:

1. It has a distinct question.
2. It can work with a bounded context packet.
3. It returns structured evidence.
4. Its output can be checked without trusting its own summary.
5. Its cost is lower than the risk or delay it reduces.

## Efficiency Caveat

Multi-agent operation does not guarantee lower total token use. It often adds overhead:
briefing, context packaging, result review, and rework. The efficiency target is narrower:
protect the most capable Orchestrator's attention and context, move bounded labor to
cheaper or separate workers, and improve verification when the task is large enough to
justify coordination cost.

## Role Decision Flow

1. Orchestrator writes a task brief.
2. Scout gathers facts and ranks sources.
3. Proposer creates a plan.
4. Adversarial Reviewer tries to break the plan.
5. Supportive Reviewer identifies what should be kept.
6. Verifier checks commands, links, artifacts, or acceptance criteria.
7. Orchestrator resolves disagreements and approves.

## Recommended Team Shapes

### 1. The 3-Agent Fast Loop

Use for most practical work.

```text
Orchestrator -> Scout -> Adversarial Reviewer -> Orchestrator
```

Best when: you need facts and a hard challenge, but not a committee.

### 2. The 5-Agent Decision Board

Use for durable docs, architecture, product policy, or public guidance.

```text
Scout -> Proposer -> Supportive Reviewer
                      Adversarial Reviewer
                      Verifier
                      -> Orchestrator
```

Best when: the result will be reused by others.

### 3. The Implementation Pod

Use for code changes with tests.

```text
Orchestrator -> Patch Worker
              -> Test Worker
              -> Adversarial Reviewer
              -> Integrator
```

Best when: implementation and verification are separable.

### 4. The Research Council

Use for trend reports and evidence-heavy documents.

```text
GitHub Scout
Community Scout
Official Docs Scout
Security Scout
Evidence Verifier
-> Orchestrator
```

Best when: sources have different trust levels.

## What Each Role Must Return

Every role returns a packet, not a chatty essay.

```yaml
role: scout
task_id: "T-001"
claim: "AGENTS.md-style persistent instructions are a major trend."
evidence:
  - source: https://agents.md/
    type: "primary"
    note: "Open format for guiding coding agents."
confidence: "high"
limits:
  - "Does not prove quality improvement by itself."
next_action: "Use role-specific instructions plus validation tests."
```

## Source Trust Policy

Use sources in this order:

1. Official docs and product docs.
2. GitHub repositories with high stars and recent activity.
3. Survey data and security research.
4. High-view videos and practitioner writeups.
5. Reddit, Hacker News, GeekNews, and other community signals.

Community sources can reveal adoption, friction, and failure modes. They do not establish
normative rules by themselves.

## Key Findings From The Research Window

1. Agent teams need role-specific instruction files.
2. Durable project rules such as `AGENTS.md`, `CLAUDE.md`, skills, hooks, and configs are
   becoming more important than one-off prompts.
3. The most reliable default for efficiency is small: one Orchestrator, one Scout, one hard
   reviewer, and a Verifier for consequential work.
4. Positive and adversarial reviewers are better than two generic reviewers.
5. Worktree/branch isolation is a recurring practical pattern for parallel coding agents.
6. Subagents are useful for parallel search, log analysis, reviews, and bounded patches.
7. Subagents do not automatically save tokens.
8. Lower-tier or local agents should receive narrower briefs and stronger output schemas.
9. Security risk rises when agents can run setup scripts, network calls, shell commands, or
   package installs.
10. Teams need evidence logs, not just final answers.

See [docs/research.md](docs/research.md) for ranked sources and [docs/team-topologies.md](docs/team-topologies.md)
for the full operating model.

## Quick Start

1. Copy `AGENTS.md` into a project.
2. Copy the relevant files from `roles/`.
3. Use `docs/team-topologies.md` to choose the smallest team that fits the task.
4. Require every agent to return the packet format above.
5. Run the validation checklist in [docs/validation.md](docs/validation.md).

## Validation

This repository includes standard-library tests:

```bash
python -m unittest discover -s tests
```

The tests are contract checks. They confirm that the guide contains ranked research, role
instructions, source trust rules, team topologies, validation gates, source links, and no
unfinished placeholders. They do not prove that every research conclusion is correct.

## Final Operating Sentence

> Run the smallest agent team that can produce independent evidence, adversarial review,
> and verifiable output. One accountable Orchestrator owns the decision; every other agent
> earns its place by reducing uncertainty.
