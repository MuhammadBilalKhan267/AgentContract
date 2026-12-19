# Install AgentContract

The agent needs read access to this checkout and a global `AGENTS.md` it loads for new tasks. For one task without a global file, provide [SKILL.md](skills/agent-contract/SKILL.md) and both levels.

## Set up the checkout

1. Use a dedicated checkout of [AgentContract](https://github.com/MuhammadBilalKhan267/AgentContract) or run `git clone https://github.com/MuhammadBilalKhan267/AgentContract.git` outside the project. Keep the checkout in place.
2. Locate the agent's global `AGENTS.md`. If the path is unclear, ask the user. Preserve unrelated instructions and any stricter approval rules.

## Add the global instructions

On first installation, save both [levels](readme.md#autonomy) in the global file. Use the user's values. Fill in only omitted fields with `Autonomy: A30`, `Transparency: T30` and `Updates: auto`. The skill reads the saved values at runtime.

If a `## AgentContract` section already exists, edit only the fields the user requested. Leave all other values intact.

**With Python 3.7 or later**, run the first command from the checkout to preview the exact block. To append it, replace the example path with the global file's path. Its parent directory must exist.

```sh
python install.py
python install.py --write "/path/to/global/AGENTS.md"
```

Add `--autonomy A40`, `--transparency T50` or `--updates off` to both commands as requested. The installer creates or appends to a regular UTF-8 file. It skips identical sections and rejects links, conflicting sections and unclosed code fences.

**Without Python**, copy [the template](templates/AGENTS.md) into the global file. Replace `$location` with the absolute checkout directory, `$autonomy` and `$transparency` with the chosen codes, and `$updates` with `auto` or `off`.

## Configure a project

Projects inherit global levels automatically. To save or change a project override, tell the agent “Set A50 for this project.” To create a new section yourself, run the following from the AgentContract checkout.

```sh
python install.py --project --autonomy A50 --write "/path/to/project/AGENTS.md"
```

The project now uses A50 and follows global transparency changes. Supply `--transparency` to override transparency too. With neither flag, `--project` writes an inheritance instruction without copying either level.

For manual setup, add `## AgentContract` to the repository's root `AGENTS.md` and list only the requested overrides, such as `- Autonomy: A50`. Keep the installation path and update policy in the global file. To restore inheritance, remove the corresponding project field.

## Verify and maintain

Start a fresh session without project overrides. Ask the agent to name the active levels and their files. For A30 T30, expect `skills/agent-contract/autonomy/A30.md` and `skills/agent-contract/transparency/T30.md` under the saved location. If they differ from your selections, check which global file the agent loaded and whether it can read the checkout.

With `auto`, the agent checks the trusted upstream once per session. It reviews the incoming changes before a fast-forward update. Local edits, unavailable upstreams and offline sessions keep the installed version. To disable checks later, set `Updates: off` in the global file. See the [update rules](skills/agent-contract/updates.md).

To disable AgentContract, remove only its section from the global file and any project overrides you control. Start a new session.
