# Install AgentContract

The agent needs read access to this checkout and a global `AGENTS.md` it loads for new tasks. If the agent lacks global instructions, give it the path to [SKILL.md](skills/agent-contract/SKILL.md) directly.

## Set up the checkout

1. Use the user's trusted local checkout or clone their chosen source into a dedicated directory with `git clone "<source>" "<directory>"`. Keep this directory in place. Never replace an existing checkout.
2. Locate the agent's global `AGENTS.md`. If the path is unclear, ask the user. Preserve unrelated instructions and any stricter approval rules.
3. Choose the requested [levels](readme.md#autonomy). Use **A30 T30** and `Updates: auto` unless specified otherwise.

## Add the global instructions

Choose one method. If a `## AgentContract` section already exists, change only the requested settings in that section.

**With Python 3**, run the first command from the checkout to preview the exact block. To append it, replace the example path with the global file's path. Its parent directory must exist.

```sh
python install.py --autonomy A30 --transparency T30
python install.py --autonomy A30 --transparency T30 --write "/path/to/AGENTS.md"
```

Use `--updates off` on both commands to disable updates. The installer creates or appends to a UTF-8 file. It leaves an identical section unchanged and rejects conflicting sections.

**Without Python**, copy [the template](templates/AGENTS.md) into the global file. Replace `$location` with the absolute checkout directory, `$autonomy` and `$transparency` with the chosen codes, and `$updates` with `auto` or `off`.

## Verify and maintain

Start a fresh session outside a project with overrides. Ask the agent to identify the active levels and both file paths. They should match the global settings and point inside this checkout. If they don't, check which global file the agent loaded and whether it can read the checkout.

With `auto`, the agent checks the trusted upstream once per session. It reviews the incoming changes before a fast-forward update. Local edits, unavailable upstreams and offline sessions keep the installed version. See the [update rules](skills/agent-contract/updates.md).

To disable AgentContract, remove only its section from the global file and any project overrides you control. Start a new session.
