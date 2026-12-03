# Permission modes and plan mode

## In my own words (3 bullets)

- A permission mode is how much freedom Claude gets in a session: Manual asks before edits and shell commands, Accept edits edits without asking, Plan only reads and writes a plan, Auto lets a classifier block risky actions, Bypass asks nothing (isolated environments only).
- Plan mode: Claude reads and explores, writes a plan and edits nothing until I approve it.
- Permission rules (`deny`, `ask`, `allow`) are checked in that order and the first match wins, so an allow rule can't open a hole in a deny rule. Unlike CLAUDE.md, they are enforced by Claude Code, not just read by Claude.

## Experiments (2026-12-03, Claude Code 2.1.335, new `claude` session in the terminal)

Task in both runs: "add a one-line docstring to every function in `00-vscode-and-tools/08-running-python/playground/debug_sales.py`" (one function, `apply_discount`).

| | `--permission-mode plan` | `--permission-mode default` (Manual) |
|---|---|---|
| Before any edit | Read the file without asking; wrote its plan to `~/.claude/plans/…md` (outside the repo) | Read the file without asking |
| Source file changed? | No (`git status --short` did not list it) | Yes, after I approved the edit |
| What I was asked | Only "proceed with the plan?" (options: Yes + auto mode / Yes + manually approve edits / Tell Claude what to change); I pressed `Esc` | Approval for the edit, then for a Bash command that ran the file to test the docstring |

Note: in 2.1.335 the docs' "No, keep planning" option is labelled "Tell Claude what to change".

## My rules (`.claude/settings.local.json`, git-ignored via `.gitignore` line 80)

```json
{
  "permissions": {
    "deny":  ["Read(./.env)"],
    "ask":   ["Bash(rm *)"],
    "allow": ["Bash(git diff *)"]
  }
}
```

Checked with `/permissions` (tabs switched with ←/→): each rule appears in its tab, marked "From project local settings". Pressing Enter on a rule opens a delete dialog (I cancelled).

## Where I got stuck

- Didn't see why the settings file had to be created by hand. Answer: it is created once per repo (or once in `~/.claude/settings.json` for all projects); "Yes, don't ask again" adds allow rules to it automatically, but a deny rule I write myself.
- The `/permissions` screen: first copy showed only the header; the rules are listed in the Allow / Ask / Deny tabs.

## Summary (15.2, 2026-12-03)

**One picture:** a worker comes to your house. The *mode* is how they work today (ask me first = Manual; look and write a plan first = Plan). The *rules* are a list on the door: never touch (deny), ask me first (ask), free to do (allow). CLAUDE.md is a request that can be forgotten; rules are a lock.

**What to use where**
- **Permission mode:** Manual asks before edits and commands; Accept edits edits without asking; Plan reads and plans, no source edits before approval; Auto uses a classifier to block risky actions (no safety guarantee); Bypass asks nothing (isolated environments only). Switch with the mode indicator in VS Code, or `Shift+Tab` / `--permission-mode` in the terminal.
- **Plan mode:** for multi-file or unclear tasks; overkill for a one-line fix.
- **Permission rules:** always checked deny → ask → allow, first match wins, in every mode and across all settings files (merged; a deny anywhere wins). Written as `Tool(specifier)`.
- **Files:** `.claude/settings.local.json` personal (git-ignored), `.claude/settings.json` team, `~/.claude/settings.json` all projects. Created once. `/permissions` lists rules and their source file.

**When it's not enough:** Bash rules match command text, not a security boundary (`git -C . push` slips past `Bash(git push *)`); use a sandbox for real enforcement.

Sources: https://code.claude.com/docs/en/permission-modes · https://code.claude.com/docs/en/permissions (Claude Code 2.1.335)
