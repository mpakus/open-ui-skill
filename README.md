# Open UI Animations

An [Agent Skill](https://agentskills.io/specification) for designing, implementing, and reviewing UI motion in Codex, Claude Code, Cursor, and other coding agents.

A carousel can look smooth and still advance after a cancelled swipe. A dialog can fade out correctly and still steal focus when you reopen it. **Open UI Animations** helps your agent work through those cases using two real interactions from [21ar/open-ui](https://github.com/21ar/open-ui) and the components already in your project.

[Install](#install) · [Try a prompt](#try-a-prompt) · [Worked example](#worked-example) · [Search the catalog](#search-the-catalog) · [Download v0.1.0](https://github.com/mpakus/open-ui-skill/releases/tag/v0.1.0)

## Install

### With the skills CLI

Run this in the project where you want the skill. The [skills CLI](https://github.com/vercel-labs/skills) uses Node.js, npm, and Git.

```sh
npx skills add mpakus/open-ui-skill --skill open-ui-animations -a codex claude-code cursor
```

Keep only the agent names you use. Add `github-copilot` to the list for Copilot, or omit the entire `-a` option to use the installer's agent selection. For a personal installation across projects, add `--global`.

```sh
npx skills add mpakus/open-ui-skill --skill open-ui-animations -a codex --global
```

To inspect the available skill before installing, run `npx skills add mpakus/open-ui-skill --list`. To check a project installation, run `npx skills list`. Use `npx skills list --global` for a personal installation.

### From a ZIP or checkout

1. Download [open-ui-animations-v0.1.0.zip](https://github.com/mpakus/open-ui-skill/releases/download/v0.1.0/open-ui-animations-v0.1.0.zip) and extract it. If you cloned this repository, use [skills/open-ui-animations](skills/open-ui-animations) instead.
2. Copy the entire `open-ui-animations` folder into one of the directories below. Create the parent directory if needed. For example, Codex should see `.agents/skills/open-ui-animations/SKILL.md` in your project.
3. Start a new session in the project. Use the invocation in the last column or describe the interaction in plain English.

| Agent | Project directory | Personal directory | Try it |
| --- | --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `~/.agents/skills/` | `$open-ui-animations` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `~/.claude/skills/` | `/open-ui-animations` |
| [Cursor](https://cursor.com/docs/context/skills) | `.agents/skills/` or `.cursor/skills/` | `~/.agents/skills/` or `~/.cursor/skills/` | `/open-ui-animations` |
| [GitHub Copilot](https://docs.github.com/en/copilot/concepts/customizations/agent-skills) | `.agents/skills/` or `.github/skills/` | `~/.agents/skills/` or `~/.copilot/skills/` | Describe the task and name the skill |

One shared `.agents/skills/` copy can serve Codex, Cursor, and Copilot. For other Agent Skills clients, use their documented skill directory. The [entry point](skills/open-ui-animations/SKILL.md) is Markdown with YAML frontmatter. Codex also reads [optional interface metadata](skills/open-ui-animations/agents/openai.yaml).

The instructions work without a Python or JavaScript runtime. The optional catalog helper uses Python 3.9+ and its standard library. Your app keeps its existing framework and animation dependencies.

## Try a prompt

**Implement a gesture in Codex**

```text
$open-ui-animations Add horizontal swipe to our onboarding carousel. Keep
vertical scrolling usable and preserve the current Next button. A cancelled
swipe must leave the selection unchanged. Test keyboard and reduced motion.
```

**Investigate an interruption in Claude Code or Cursor**

```text
/open-ui-animations Our filter sheet sometimes disappears when reopened
during its closing animation. Reproduce the race, fix it in the existing
sheet component, and verify focus after reopening and dismissal.
```

**Review without changing files**

```text
Use open-ui-animations to review the save button's loading and success
states. Compare two examples, check rapid clicks and failed requests,
and report findings with reproduction steps. Leave the code unchanged.
```

Give the agent a route or component name, input method, and any behavior that must stay the same. For a design discussion, ask for a comparison and state transitions before writing code.

## Worked example

Suppose the last page of an onboarding flow changes **Next** to **Finish**. A user drags partway to that page and lets go. Should the button change?

The skill asks the agent to compare two relevant references. These observations come from the written guides.

| Reference | What the guide describes | Why it matters here |
| --- | --- | --- |
| [Bevel · shots/2202](https://github.com/21ar/open-ui/blob/main/guides/shots/2202/DESIGN.md) | The selected item settles in the center while its supporting details change. | Separate a moving preview from the selected item. |
| [Plasma · shots/2149](https://github.com/21ar/open-ui/blob/main/guides/shots/2149/DESIGN.md) | Progress dots and the primary action change with the walkthrough page. | Drive the dots and button from the same page value. |

For this project, keep the footer fixed and let the drag move only the preview. If the gesture cancels, **Next** stays visible and the active dot stays put. A completed swipe updates the page, dot, and button together. With reduced motion, reaching the last page still exposes **Finish** without lateral travel.

The agent should verify the interaction in the linked recordings when available. A whole clip's duration tells you little about the length of a single transition. Any proposed timing or threshold should be identified as a project choice unless measurements support it.

## What to expect from the agent

- Two linked references, each with a reason for choosing it and a clear distinction between the written guide and inspected footage.
- A description of what starts the motion, what stays anchored, how input affects the preview, and what happens on completion, cancellation, or reversal.
- For implementation requests, a focused change using your components and design tokens. For reviews, reproducible findings and their impact.
- Results for relevant [interaction checks](skills/open-ui-animations/references/checks.md), including repeat input, interruption, focus, keyboard access, reduced motion, and layout changes. The agent should identify anything it could not test.

## Search the catalog

You can browse [tags](https://github.com/21ar/open-ui/blob/main/browse/tags.md), [apps](https://github.com/21ar/open-ui/blob/main/APPS.md), the [motion catalog](https://github.com/21ar/open-ui/blob/main/browse/motion.md), or the [gallery](https://openui.lol/). For repeatable searches, run the helper from the skill folder.

```sh
cd skills/open-ui-animations
python3 scripts/lookup.py carousel swipe onboarding --limit 2
python3 scripts/lookup.py "bottom sheet" drag --limit 4
python3 scripts/lookup.py --app Bevel --text swipe
python3 scripts/lookup.py --id motion/097
```

The helper joins the [guide index](https://raw.githubusercontent.com/21ar/open-ui/main/guides/index.json) and [inventory](https://raw.githubusercontent.com/21ar/open-ui/main/library/index/inventory.csv) in memory. It downloads those two public metadata files on each online run. Search terms stay local. Results are a JSON array with section IDs, titles, tags, and links to guides and recordings. The helper never downloads videos.

All supplied tags must match. An empty array means no entries matched. Try fewer tags or `--text` for entries without tags. Keep leading zeros in IDs. See the [lookup guide](skills/open-ui-animations/references/lookup.md) for more examples.

### Offline use

If you have a local copy of Open UI, point the helper at its root. Only `guides/index.json` and `library/index/inventory.csv` are required for search.

```sh
python3 scripts/lookup.py --root /path/to/open-ui --id shots/2202
```

For a fully offline task, tell the agent which local guides and recordings it can inspect. If video playback is unavailable, it should attribute observations to the guides and mark timing estimates. Without any reference material it can still review your component and identify gaps in testing.

## Maintenance

For CLI installations, run `npx skills check` to check for updates and `npx skills update open-ui-animations` to update. To uninstall, run `npx skills remove open-ui-animations`. Use the same project or global scope you selected at install time. For a manual installation, replace or remove only the skill's directory.

If discovery fails, check for a nested `open-ui-animations/open-ui-animations/` directory, duplicate installations, or a missing `SKILL.md`. If an agent cannot reach GitHub, use a local checkout or provide the relevant guides.

From the repository root, run the offline tests and check skill discovery before contributing changes.

```sh
python3 -m unittest discover -s tests -v
npx skills add . --list
```

## Credits

This independent skill draws on [21ar/open-ui](https://github.com/21ar/open-ui) and its [guide for agents](https://github.com/21ar/open-ui/blob/main/AI.md). The catalog, product artwork, written guides, and recordings remain upstream. The release archive contains the skill instructions, reference notes, optional lookup helper, and Codex metadata.
