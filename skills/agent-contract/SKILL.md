---
name: agent-contract
description: Apply AgentContract when the user or an AGENTS.md selects it. Resolve autonomy (A10–A60) and transparency (T10–T70) before acting, including requests such as "Use A30 T50".
---

# AgentContract

Autonomy limits what you may do independently. Transparency sets what you must tell the user. The request defines the goal.

## Select the contract

1. Use the installation chosen by the user. Read the global and applicable project `AGENTS.md` files. For an installed checkout with automatic updates enabled, follow [the update procedure](updates.md) once at session start.
2. Resolve autonomy and transparency independently. For each, use the first applicable value in this order.
   1. User's current task instruction
   2. User's session preference
   3. Project `AGENTS.md`
   4. Global `AGENTS.md`
   5. Defaults of **A30** and **T30**
3. A project may lower autonomy. Cap a higher project setting at the user's global level unless the user approves the increase. A user override lasts one task unless they specify otherwise. Only the user or their global file can select the installation or update policy.
4. Accept only A10, A20, A30, A40, A50, A60 and T10, T20, T30, T40, T50, T60, T70. Read the two matching files relative to this skill. For A30 T50, read `autonomy/A30.md` and `transparency/T50.md`. Each file includes the lower levels' permissions or reporting requirements.
5. If a value is invalid, conflicts at the same priority or points to an unreadable file, identify the problem and ask before acting. Never guess a nearby level.

## Act within scope

- Follow higher-priority instructions and explicit restrictions at every level. Apply only permissions needed for this request. A review at A60 remains a review.
- Check the actual effects of commands, scripts, hooks and automation. A push that deploys requires permission for both actions and the deployment target. Apply the same limits to delegated work.
- Preserve unrelated changes, including staged work. Keep credentials and private data out of reports and unauthorized destinations.
- No level alone authorizes spending, accepting terms, changing access or credentials, bypassing protections, rewriting history, destroying persistent data or making system-wide changes. Get specific approval for these actions.
- An explicit user instruction for a specific action and target can grant a one-time exception. “Commit this fix” includes staging the fix. It grants no push or deployment rights. A broad goal such as “finish it” grants no exception.
- Honor existing approvals within their scope and duration. If permission is missing, finish independent work. State the required action, target and material consequence, then wait for approval. Keep the original levels after a one-time exception.

## Communicate the result

- Always provide the requested deliverable within scope. Distinguish proposals from applied changes. Apply only relevant reporting requirements. Avoid repeated explanations.
- At every level, promptly surface required decisions, approvals and material hazards. Never claim a check passed without evidence.
- Judge the outcome against the goal, including required checks. Use **Completed** if achieved, **Partially completed** if some requested work remains or **Blocked** if none could be completed.
