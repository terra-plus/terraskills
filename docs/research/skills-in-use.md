# Skills in use

Research of 2026-12-23: which general skills people install, how teams use them, and what goes wrong. The web research was
done with Codex. We checked the install counts of the two largest sources, the Vercel, SkillsBench and frictional.work
figures, the Superpowers cost figures and the issues of the two main collections against the original pages. The other
company accounts were not checked a second time.

## Most installed

All-time installs on [skills.sh](https://skills.sh/). They count installs, not use, and collections are often installed whole:
most of the top 30 general skills come from `mattpocock/skills`.

| Job | Skill | Installs | License |
| --- | --- | --- | --- |
| Find skills | `find-skills` ([vercel-labs](https://github.com/vercel-labs/skills)) | 4.9M | MIT |
| Browser | `agent-browser` ([vercel-labs](https://github.com/vercel-labs/agent-browser)) | 2.2M | Apache-2.0 |
| Questions before building | `grill-me`, `grilling` ([mattpocock](https://github.com/mattpocock/skills)) | 1.8M, 1.3M | MIT |
| Architecture | `improve-codebase-architecture` (mattpocock) | 1.4M | MIT |
| Tests | `tdd` (mattpocock) | 1.4M | MIT |
| Handoff | `handoff` (mattpocock) | 1.3M | MIT |
| Interface | `frontend-design` ([anthropics](https://github.com/anthropics/skills)) | 1.3M | Apache-2.0 |
| Debugging | `diagnosing-bugs` (mattpocock) | 1.1M | MIT |
| Review | `code-review` (mattpocock) | 1.0M | MIT |
| Planning | `brainstorming` ([obra/superpowers](https://github.com/obra/superpowers)) | 476K | MIT |
| Writing skills | `skill-creator` (anthropics) | 472K | Apache-2.0 |
| Debugging | `systematic-debugging` (obra/superpowers) | 388K | MIT |
| Pull requests | `pr` (mattpocock) | 372K | MIT |
| Security | `security-review` ([getsentry](https://github.com/getsentry/skills)) | 27K | Apache-2.0 |

We leave out `find-skills`, which makes it easy to install skills nobody reviewed, and `agent-browser`, which belongs to a tool.
[skills.rest](https://skills.rest/) also helped to find candidates. It ranks by GitHub stars and says it audits every skill,
but we found no published method.

## How teams use them

- **Narrow work that repeats**: checking, reviewing and preparing pull requests, at
  [OpenAI](https://developers.openai.com/blog/skills-agents-sdk), [Sentry](https://github.com/getsentry/skills) and
  [Trail of Bits](https://github.com/trailofbits/skills).
- **Told when to use them.** OpenAI's repositories say in `AGENTS.md` when a skill is mandatory.
- **Tested like code.** [Microsoft](https://github.com/microsoft/skills/blob/main/tests/README.md),
  [Google](https://developers.googleblog.com/closing-the-knowledge-gap-with-agent-skills/) and Sentry keep evals.
- **Fed by real mistakes.** [Shopify](https://shopify.engineering/shopify-app-rebuild) and
  [Cloudflare](https://blog.cloudflare.com/new-security-audit-skill) bring review findings back into them.

The owner's own projects show the same: nine have a version of `ship` and eight of `start-task`, with nearly the same
steps and different commands.

## What goes wrong

| Problem | Evidence | What we do |
| --- | --- | --- |
| The agent ignores the skill | Not used in 56% of [Vercel's cases](https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals) | Routing lines in the project, tested |
| It starts for trivial work | [superpowers#2076](https://github.com/obra/superpowers/issues/2076) | Every description says when not to use it |
| Questions that cancel each other | [mattpocock#895](https://github.com/mattpocock/skills/issues/895) | Dependent questions wait for the answer |
| A plausible cause that is not the user's | [superpowers#2449](https://github.com/obra/superpowers/issues/2449) | Check the cause against the real case |
| Theories before reproducing | [mattpocock#1205](https://github.com/mattpocock/skills/issues/1205) | Show the failure first |
| Handoffs lose decisions | [mattpocock#186](https://github.com/mattpocock/skills/issues/186) | Record rejected options and why |
| A skill that needs another one | [mattpocock#685](https://github.com/mattpocock/skills/issues/685) | Each skill works alone |
| Unsafe skills pass scanners | [Trail of Bits](https://blog.trailofbits.com/2026/06/03/the-sorry-state-of-skill-distribution/) | Read every script, ship few |

## Do they help?

It depends on the skill. [SkillsBench](https://arxiv.org/abs/2602.12670) measured 50.5% of tasks solved with curated skills
against 33.9% without. General process skills have weaker results: in one
[test with Claude Code](https://frictional.work/posts/superpowers-on-claude-code/), Superpowers solved 31 issues, the same
as without it, and the median cost went from $7.37 to $19.06. In
[another, with Codex](https://www.randalolson.com/2026/12/12/superpowers-plugin-coding-agent/), one model's median cost went
from $0.75 to $2.19.

So our skills have to be short, start only when they are needed, and be measured against the agent alone, in quality and cost.

## Other sources

Five video transcripts about skills, hooks, subagents, quality gates and the Claude Code docs, and the official pages for
[Claude Code skills](https://code.claude.com/docs/en/skills) and the
[Agent Skills format](https://agentskills.io/specification).
