# AgentContract

[![Latest release](https://img.shields.io/github/v/release/MuhammadBilalKhan267/AgentContract?label=version&color=70e4c1)](https://github.com/MuhammadBilalKhan267/AgentContract/releases/latest)

**Choose how far your coding agent can go and how much it explains.**

“Edit locally, leave the commit to me, and tell me what changed.” Save that once as `A30 T30` in `AGENTS.md`. Next time, just describe the task.

[Install](#install) · [Try it](#try-it-without-installing) · [Autonomy](#autonomy) · [Transparency](#transparency)

<p>
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (max-width: 680px)" srcset="assets/one-task-compact.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="assets/one-task.svg">
    <img src="assets/one-task.gif" width="100%" alt="For the same leaderboard bug, A20 suggests a patch and A30 edits locally. T30 summarizes the tests, T10 reports only the outcome, and T70 explains each line.">
  </picture>
</p>

AgentContract is a Markdown skill. **Autonomy** (`A`) sets what the agent can do on its own. **Transparency** (`T`) sets how much it reports. Change either one independently in `AGENTS.md` or in a prompt.

## Install

Paste this into a coding agent that reads local files and loads a global `AGENTS.md`.

```text
Clone the GitHub repository
MuhammadBilalKhan267/AgentContract
into a dedicated folder.

Follow INSTALL.md to set A30 T30
in my global AGENTS.md. Enable
automatic updates and preserve my
existing instructions.
```

Start a fresh session and ask **“Which AgentContract levels are active, and where did each come from?”** In a project without overrides, expect `A30 T30` from your global file.

The installer defaults to A30 T30. Automatic updates check the dedicated checkout once per session. For offline use, request `Updates: off`. See the [installation guide](INSTALL.md) for manual setup, project settings and removal.

## Try it without installing

Open a local copy of [AgentContract](https://github.com/MuhammadBilalKhan267/AgentContract) in your agent and paste this prompt. No setup command is needed.

```text
Read skills/agent-contract/SKILL.md
Use A20 T50 for this task.

Highest scores should come first.
Suggest a fix.

def rank(scores):
    return sorted(scores)
```

Expect a proposed patch using `reverse=True` and an explanation of the ordering. Your files stay unchanged. Replace `T50` with `T70` to get a line-by-line explanation, including how `sorted()` works.

## Autonomy

Each level includes the earlier permissions. The task determines which actions are needed.

| Level | What the agent can do independently |
| --- | --- |
| [A10 Review](skills/agent-contract/autonomy/A10.md) | Inspect code, cite findings and describe a remedy. |
| [A20 Suggest](skills/agent-contract/autonomy/A20.md) | Propose patches or commands. Test only in an isolated copy. |
| [A30 Edit](skills/agent-contract/autonomy/A30.md) | Edit local files, manage project dependencies, build and test. |
| [A40 Commit](skills/agent-contract/autonomy/A40.md) | Manage local working branches, stage and commit task changes. |
| [A50 Share](skills/agent-contract/autonomy/A50.md) | Push working branches, open pull requests and run validation checks. |
| [A60 Operate](skills/agent-contract/autonomy/A60.md) | Merge, release, deploy and operate authorized systems. |

## Transparency

These levels cover progress updates and the final report. Even at T10, you still get requested deliverables, necessary approval requests and material warnings.

| Level | What you hear from the agent |
| --- | --- |
| [T10 Status](skills/agent-contract/transparency/T10.md) | Completed, partially completed or blocked. |
| [T20 Exceptions](skills/agent-contract/transparency/T20.md) | Status on success. Otherwise, what remains, why and how to proceed. |
| [T30 Summary](skills/agent-contract/transparency/T30.md) | Significant changes, decisions, test results and risks. |
| [T40 Explanation](skills/agent-contract/transparency/T40.md) | Why each significant change was necessary and how it works. |
| [T50 Code walkthrough](skills/agent-contract/transparency/T50.md) | Key snippets, unfamiliar functions and uncommon arguments. |
| [T60 Detailed walkthrough](skills/agent-contract/transparency/T60.md) | Every changed function and every added, modified or deleted line. |
| [T70 Comprehensive](skills/agent-contract/transparency/T70.md) | Every line in scope, including unchanged code, syntax, standard functions and parameters. |

## Overrides

**Global → Project → Session → Task**

Each scope overrides only the fields you set. Starting from A30 T30, try these instructions in order.

| Tell your agent | What happens |
| --- | --- |
| “Set T40 globally.” | Saves T40 in your global `AGENTS.md`. |
| “Set A50 for this project.” | Saves A50 in the repository's `AGENTS.md`. The project still inherits T40. |
| “Use T20 for this session.” | Uses A50 T20 until the session ends. |
| “Use A20 for this task.” | Uses A20 T20 for this task, then returns to A50 T20. |

**A direct request leaves your levels unchanged.** At A20, “Push this branch” authorizes that push to the known upstream. At T10, “Explain this function” still gets you the explanation.

## Permissions and trust

AgentContract guides behavior. Your agent's tools, sandbox and approval rules enforce access. If a push also deploys to production, the agent needs permission for that deployment.

Review the `## AgentContract` section in unfamiliar repositories. Anyone who can edit it can influence the levels your agent reads. See the [shared rules](skills/agent-contract/SKILL.md) for how the agent resolves settings and handles missing permissions.

## Verify and contribute

From the repository root, run `python -B -m unittest discover -s tests -v` to check installation and all 42 level pairs. Use the [behavior scenarios](tests/scenarios.md) to check how an agent follows the rules.

Found a mismatch? [Open an issue](https://github.com/MuhammadBilalKhan267/AgentContract/issues) with the agent name, active levels, a minimal prompt and what happened versus what you expected. Remove secrets and private code.

## License

[MIT License](LICENSE)
