# AgentContract

Choose what your AI agent can do independently and how much it must explain.

> Use A30 T50. Fix the ranking bug and run the tests.

The agent can edit local files and run tests. It leaves the project's Git history and staging area unchanged and explains the important code with snippets. Switch to **T10** for a status-only report or **T70** for a walkthrough from first principles.

AgentContract is a Markdown skill. It guides agents that can read your instructions and local files. Your agent's tools, sandbox and approval rules enforce access.

## Get started

For one task without installation, give your agent the path to [SKILL.md](skills/agent-contract/SKILL.md) and both levels.

To install once for future tasks, send this to your agent.

> Install AgentContract from https://github.com/MuhammadBilalKhan267/AgentContract in a dedicated checkout. Add it to my global `AGENTS.md` with automatic updates. Preserve my existing instructions.

The installer saves both levels in your global `AGENTS.md`. Omitted levels start at **A30** and **T30**. Automatic updates check the installation once per session and apply reviewed fast-forwards. For offline use, request `Updates: off`. See [installation](INSTALL.md) for setup and verification.

## Autonomy

Higher levels include the earlier permissions. The task still determines which actions are necessary.

| Level | What the agent can do |
| --- | --- |
| [A10 Review](skills/agent-contract/autonomy/A10.md) | Inspect, diagnose and describe a remedy. |
| [A20 Suggest](skills/agent-contract/autonomy/A20.md) | Draft a patch or commands. Test only in an isolated copy. |
| [A30 Edit](skills/agent-contract/autonomy/A30.md) | Change local files and dependencies, build and test. |
| [A40 Commit](skills/agent-contract/autonomy/A40.md) | Manage local working branches, stage and commit task changes. |
| [A50 Share](skills/agent-contract/autonomy/A50.md) | Push working branches, manage pull requests and run validation checks. |
| [A60 Operate](skills/agent-contract/autonomy/A60.md) | Merge, release, deploy and operate authorized systems. |

Permissions cover consequences. If pushing a branch deploys to production, A50 alone cannot authorize that push. Explicit restrictions apply at every level.

## Transparency

These levels govern progress updates and final reports. You still get the requested work, approval requests and material warnings at every level.

| Level | What the agent reports |
| --- | --- |
| [T10 Status](skills/agent-contract/transparency/T10.md) | Completed, partially completed or blocked. |
| [T20 Exceptions](skills/agent-contract/transparency/T20.md) | If incomplete, what remains, why and how to proceed. |
| [T30 Summary](skills/agent-contract/transparency/T30.md) | Significant changes, decisions, verification and risks. |
| [T40 Explanation](skills/agent-contract/transparency/T40.md) | Why each significant change was necessary and how it works. |
| [T50 Code walkthrough](skills/agent-contract/transparency/T50.md) | Key snippets, unfamiliar functions and uncommon arguments. |
| [T60 Detailed walkthrough](skills/agent-contract/transparency/T60.md) | Every changed function and every added, modified or deleted line. |
| [T70 Comprehensive](skills/agent-contract/transparency/T70.md) | Every line in scope, including existing code, syntax, standard functions and parameters. |

## Set levels by scope

Start with the saved global levels. Each scope overrides only the settings it specifies.

**Global → Project → Session → Task** (most specific wins)

| Tell your agent | What happens |
| --- | --- |
| “Set A50 for this project.” | The agent saves `Autonomy: A50` in the repository's `AGENTS.md`. Transparency stays unchanged. |
| “Use A60 for this task.” | A60 applies immediately. The next task returns to A50 in this project. |
| “Use T50 for this session.” | T50 lasts until the session ends. No file changes. |
| “Set T40 globally.” | The agent saves T40 in your global `AGENTS.md` for projects that inherit it. |

Only you can instruct the agent to change a level. It uses saved settings without asking again. Review the `## AgentContract` section in unfamiliar repositories because anyone who edits that section can affect the agent's behavior.

**Direct requests work at any level.** At A20, “Push this branch” tells the agent to push once and keep A20. At T10, “Explain this function” still gets you the explanation. Neither request changes your settings.

## Verify a checkout

Run `python -B -m unittest discover -s tests -v` from the repository root to check setup and all 42 level pairs. Use the [behavior scenarios](tests/scenarios.md) to evaluate how an agent applies the instructions.

## License

[MIT License](LICENSE)
