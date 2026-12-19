# Update the installed contract

Use the user's current `Updates` preference, then the global setting. Default to `auto`. With `off`, use the local files unchanged. For any other value, skip updates and ask the user to correct it.

Check once before the first task of a session. `auto` permits only the steps below in the dedicated AgentContract checkout, independently of the project's autonomy level. Respect explicit restrictions and approval requirements for Git and network access. Never update the project being worked on through this procedure.

1. If the checkout has local changes, no trusted upstream or no network access, keep the installed version. Never stash, reset or switch branches to update.
2. In the installation directory, run `git fetch` for the configured upstream. Record the incoming commit with `git rev-parse "@{upstream}"`. Stop on failure, if already current or if local commits prevent a fast-forward.
3. Inspect `git diff HEAD <commit>`. If changes broaden permissions, reduce required disclosures, change trust or update rules, or are unclear, keep the current version pending user approval.
4. Run `git merge --ff-only <commit>` using the inspected commit ID. These two Git steps split a fast-forward pull so the agent can review the exact changes before applying them.
5. On success, reload `SKILL.md` and the selected levels. On failure, keep the last usable version and report any action the user must take. If no usable version remains, pause for recovery.

Keep the same version for the rest of the session.
