# AgentContract

Choose what your AI agent can do independently and how much it must explain.

> Use A30 T50. Fix the ranking bug and run the tests.

The agent can edit local files and run tests. It leaves Git untouched and explains the important code with snippets. Switch to **T10** for a status-only report or **T70** for a walkthrough from first principles.

AgentContract is a Markdown skill. It guides agents that can read your instructions and local files. Your agent's tools, sandbox and approval rules enforce access.

## Get started

For one task, give your agent the path to [SKILL.md](skills/agent-contract/SKILL.md) and your preferred levels. No installation is required.

For future tasks, replace the source in this request with a trusted repository URL or local checkout path.

> Install AgentContract from `<source>`. Add it to my global `AGENTS.md` with A30 T30 and automatic updates. Preserve my existing instructions.

Follow the [installation steps](INSTALL.md) for agent-assisted or manual setup. To verify, start a new session and ask “Which levels apply here, and what is the first action that would require my approval?”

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

## Change one setting at a time

The defaults are **A30 T30**. The agent resolves each setting separately, starting with the task, then the session, project, global file and defaults. A project needs your approval to raise autonomy above your global level.

To request more explanation in one repository, add this section to its `AGENTS.md`. The repository inherits your autonomy setting.

```markdown
## AgentContract

- Transparency: T50
```

For a temporary override, say “Use A20 for this task” or “Use T60 for the rest of this session.” A specific one-time permission such as “Commit this fix” leaves your levels unchanged.

## Verify a checkout

Run `python -B -m unittest discover -s tests -v` from the repository root to check setup and all 42 level pairs. Use the [behavior scenarios](tests/scenarios.md) to evaluate how an agent applies the instructions.

## License

[MIT License](LICENSE)
