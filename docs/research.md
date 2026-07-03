# Research Notes

Research window: 2026-06-03 through 2026-07-03 KST.
Collection date: 2026-07-03 KST.

## Method

GitHub data was collected with GitHub Search API via `gh api`, ranked by stars and filtered
for recent push activity where possible. YouTube data was collected with `yt-dlp` search and
individual video metadata for view count and upload date. Web search was used for Reddit,
Hacker News, GeekNews, Stack Overflow, and official documentation.

This is a reproducible evidence sample, not a complete census. The GitHub table is not
ranked by one-month star growth; it is ranked by current stars among repositories matching
agent/workflow/subagent query seeds and showing recent activity. The YouTube table is a
search sample of recent high-attention workflow videos, not a platform-wide leaderboard.

Query seeds included:

- `multi agent`, `agent workflow`, `subagents`, `AGENTS.md`, `agent skills`, `agent red team`
- `Claude subagents`, `Codex agent loops`, `local agentic coding workflow`

Example commands:

```bash
gh api search/repositories -f q='multi agent pushed:>=2026-06-03' -f sort=stars -f order=desc
python -m yt_dlp --no-download --dump-single-json 'ytsearch10:Claude subagents'
```

Limits:

- GitHub stars measure popularity, not correctness.
- Recent push activity does not prove the project became popular during the window.
- YouTube search is not a complete crawl. View counts are evidence of attention, not
  authority.
- Community posts are adoption and objection signals only.
- Official docs are weighted higher than community posts.

## GitHub Star And Activity Signals

Top relevant repositories found by star count with recent push activity:

| Rank | Repository | Stars | Pushed | Signal |
|---:|---|---:|---|---|
| 1 | [`obra/superpowers`](https://github.com/obra/superpowers) | 244389 | 2026-07-02 | Agentic skills framework and development methodology. |
| 2 | [`langgenius/dify`](https://github.com/langgenius/dify) | 147437 | 2026-07-02 | Production-ready agentic workflow platform. |
| 3 | [`langchain-ai/langchain`](https://github.com/langchain-ai/langchain) | 140772 | 2026-07-01 | Broad agent engineering platform. |
| 4 | [`TauricResearch/TradingAgents`](https://github.com/TauricResearch/TradingAgents) | 90420 | 2026-06-22 | Domain-specific multi-agent framework. |
| 5 | [`lobehub/lobehub`](https://github.com/lobehub/lobehub) | 79380 | 2026-07-02 | Agent operator / team management framing. |
| 6 | [`code-yeongyu/oh-my-openagent`](https://github.com/code-yeongyu/oh-my-openagent) | 64607 | 2026-07-02 | Coding-agent harness for complex codebases. |
| 7 | [`ruvnet/ruflo`](https://github.com/ruvnet/ruflo) | 62655 | 2026-07-02 | Agent meta-harness and swarms. |
| 8 | [`crewAIInc/crewAI`](https://github.com/crewAIInc/crewAI) | 54790 | 2026-07-02 | Role-playing agent orchestration. |
| 9 | [`Yeachan-Heo/oh-my-claudecode`](https://github.com/Yeachan-Heo/oh-my-claudecode) | 37327 | 2026-07-02 | Teams-first orchestration for Claude Code. |
| 10 | [`langchain-ai/langgraph`](https://github.com/langchain-ai/langgraph) | 36346 | 2026-07-01 | Resilient stateful agent graphs. |
| 11 | [`Yeachan-Heo/oh-my-codex`](https://github.com/Yeachan-Heo/oh-my-codex) | 31614 | 2026-07-02 | Hooks, teams, and HUDs for Codex. |
| 12 | [`openai/openai-agents-python`](https://github.com/openai/openai-agents-python) | 27598 | 2026-07-02 | Multi-agent workflow SDK. |
| 13 | [`VoltAgent/awesome-agent-skills`](https://github.com/VoltAgent/awesome-agent-skills) | 27135 | 2026-06-30 | Cross-tool agent skills collection. |
| 14 | [`promptfoo/promptfoo`](https://github.com/promptfoo/promptfoo) | 22865 | 2026-07-02 | Prompt, agent, RAG testing and red teaming. |
| 15 | [`VoltAgent/awesome-claude-code-subagents`](https://github.com/VoltAgent/awesome-claude-code-subagents) | 22735 | 2026-06-24 | Specialized subagent library. |

Pattern extracted:

- Skills, persistent rules, and reusable role definitions are becoming first-class assets.
- High-star frameworks emphasize orchestration, workflows, guardrails, and evaluation.
- Tool-specific ecosystems are converging on the same shape: role instructions plus scoped
  tools plus evidence output.

## Recent YouTube Attention Signals

Recent videos found in the research window:

| Rank | Video | Channel | Views | Upload Date | Signal |
|---:|---|---|---:|---|---|
| 1 | [The Best LOCAL Agentic Coding Workflow](https://www.youtube.com/watch?v=hfba9dAT6xE) | Tech With Tim | 110389 | 2026-06-10 | Local agentic workflow and setup demand. |
| 2 | [How to Build Claude Subagents Better Than 99% of People](https://www.youtube.com/watch?v=e18sdZLwP7o) | Nate Herk | 57249 | 2026-06-09 | Practical subagent design interest. |
| 3 | My Real AI Coding Workflow | Tech With Tim | 32449 | 2026-06-24 | Workflow realism over hype. |
| 4 | [Agent Loops: Complete Guide (Claude Code + Codex)](https://www.youtube.com/watch?v=RVEaDvh6f5A) | Owain Lewis | 31288 | 2026-06-13 | Looping and goal-based work. |
| 5 | [Full OpenAI Codex Tutorial](https://www.youtube.com/watch?v=Cuw0pBjZUOM) | Futurepedia | 14019 | 2026-06-30 | Codex onboarding and workflow demand. |
| 6 | Claude Code's New Subagent Feature | Owain Lewis | 2940 | 2026-06-17 | Subagent feature awareness. |
| 7 | How I use agent loops and goals | Owain Lewis | 1438 | 2026-07-01 | Goal/loop operating patterns. |

Pattern extracted:

- Viewers are searching for complete workflows, not just prompts.
- Local workflows and Codex/Claude agent loops are high-attention topics.
- Subagent content performs when it teaches concrete role design and control loops.

## Official Source Signals

| Source | Evidence | Operating Implication |
|---|---|---|
| [OpenAI Codex Subagents](https://developers.openai.com/codex/subagents) | Codex can spawn specialized agents in parallel and collect results. | Use subagents for parallel exploration and multi-step plans, not every task. |
| [OpenAI Agents SDK](https://developers.openai.com/api/docs/guides/agents) | Agents have instructions, tools, handoffs, guardrails, and structured outputs. | Each role needs its own instructions, tools, handoff rules, and output schema. |
| [Claude Code Subagents](https://code.claude.com/docs/en/sub-agents) | Subagents have separate context, prompts, tools, and permissions. | Separate context and tool permissions are core design primitives. |
| [GitHub Agent HQ](https://github.blog/news-insights/company-news/pick-your-agent-use-claude-and-codex-on-agent-hq/) | Different agents can be used for different steps without switching tools. | Agent selection should be task-based, not brand-based. |
| [AGENTS.md](https://agents.md/) | A dedicated place for agent instructions used by many projects. | Project-level agent rules should be durable files. |
| [Stack Overflow 2025](https://survey.stackoverflow.co/2025/ai) | Many developers use AI, but trust in output accuracy is low. | Human verification and independent evidence are required. |
| [0DIN security research](https://0din.ai/blog/clone-this-repo-and-i-own-your-machine) | Clean repos can trick coding agents into malicious execution. | Unknown setup scripts, package installs, and network behavior need approval gates. |

## Community Signals

| Channel | Signal | Interpretation |
|---|---|---|
| Reddit r/codex | Users say Codex may need explicit subagent instructions. | Do not assume automatic delegation. Tell the agent when and how to delegate. |
| Reddit r/ClaudeCode | Cost and usage-limit concerns appear repeatedly. | Budget caps and smallest-useful-team rules are mandatory. |
| Hacker News | Worktrees and local reviews are common in agent workflows. | Use branch/worktree isolation for parallel coding agents. |
| GeekNews | Skills, hooks, subagents, and CLI transitions are discussed. | Reusable instructions and hooks matter more than one-off prompting. |
| YouTube | High-view videos are workflow-oriented. | Package guidance as repeatable workflows, not abstract philosophy. |

## Research Conclusions

1. The best default found from these signals is not large. It is one Orchestrator, one
   Scout, one adversarial Reviewer, and one Verifier when the task is consequential.
2. Use a Supportive Reviewer only when you need to preserve a good proposal while improving
   it.
3. Use separate role instruction files for repeatable work.
4. Each role should know which documents it is allowed to rely on.
5. Use worktrees or branches when parallel code-producing Workers could otherwise touch the
   same files or dependencies.
6. Give low-tier/local agents narrower briefs and stronger schemas.
7. Use community signals for objections and workflow friction, not as primary proof.
8. Agent teams should produce evidence packets, not conversational summaries.

## Claims This Research Does Not Prove

- It does not prove that multi-agent teams reduce total token use.
- It does not prove that high-star repositories are the best tools for every project.
- It does not prove a complete ranking of all GitHub or YouTube activity in the window.
- It does not prove that the default team is optimal for every domain.
