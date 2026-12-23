<h1 align="center">Open UI Animations</h1>

<p align="center">
  Design and test UI motion with real interaction references.<br>
  An Agent Skill for Codex, Claude Code, Cursor and GitHub Copilot.
</p>

<p align="center">
  <a href="https://github.com/mpakus/open-ui-skill/actions/workflows/check.yml"><img src="https://github.com/mpakus/open-ui-skill/actions/workflows/check.yml/badge.svg?branch=main" alt="Check skill on main"></a>
  <a href="https://github.com/mpakus/open-ui-skill/releases/tag/v0.2.0">v0.2.0</a> ·
  <a href="LICENSE">MIT</a> ·
  <a href="https://agentskills.io/specification">Agent Skills</a>
</p>

[![Cuebook on desktop. An illustrated sunset cover sits beside a waveform with a cue at 1 minute 4 seconds.](docs/screenshots/cuebook.png)](#try-cuebook)

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#try-cuebook">Interactive demo</a> ·
  <a href="docs/examples.md">12 prompts</a> ·
  <a href="#search-the-catalog">Catalog search</a> ·
  <a href="https://github.com/mpakus/open-ui-skill/releases/download/v0.2.0/open-ui-animations-v0.2.0.zip">Download ZIP</a>
</p>

What should happen if you change recordings while a save is still running? What if you swipe halfway and change your mind?

**Open UI Animations** helps a coding agent answer those questions before changing your component. It compares two interactions from [21ar/open-ui](https://github.com/21ar/open-ui), checks what moves and what stays anchored, then adapts the behavior to your existing components and design tokens. Ask for an implementation, a design comparison or a review.

## Install

Run this from your project with Node.js, npm and Git available.

```sh
npx skills add mpakus/open-ui-skill --skill open-ui-animations -a codex claude-code cursor
```

Keep only the agents you use, or add `github-copilot`. For a personal installation, append `--global`. If you already have v0.1.0, run `npx skills update open-ui-animations` in the same scope to restore search against the current Open UI catalog.

<details>
<summary><strong>Manual installation, paths and invocation</strong></summary>

1. Download [open-ui-animations-v0.2.0.zip](https://github.com/mpakus/open-ui-skill/releases/download/v0.2.0/open-ui-animations-v0.2.0.zip) and extract it. If you cloned this repository, use [skills/open-ui-animations](skills/open-ui-animations) instead.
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

</details>

<details>
<summary><strong>Inspect, verify or remove a CLI installation</strong></summary>

The [skills CLI](https://github.com/vercel-labs/skills) can list the published skill, check the installed copy and remove it. Use the same scope you installed into.

```sh
npx skills add mpakus/open-ui-skill --list
npx skills list
npx skills check
```

If discovery fails, look for duplicate installs or a nested `open-ui-animations/open-ui-animations/` folder. Start a new session in the target project after correcting the path.

To uninstall, run `npx skills remove open-ui-animations`. For a manual installation, remove just the copied skill folder.

</details>

## Try a prompt

**Codex · implement a swipe gesture**

```text
$open-ui-animations Add swipe navigation to our recording covers. Keep the
title and saved cue unchanged until release. Preserve vertical scrolling
and the arrow buttons. Test cancellation, keyboard input and reduced motion.
```

**Claude Code or Cursor · debug a race**

```text
/open-ui-animations Our filter sheet disappears if I reopen it while it
is closing. Reproduce the issue, fix it in the current component, and
check where focus lands after reopening and dismissal.
```

**Any compatible agent · review without editing**

```text
Use open-ui-animations to review our Save button. Compare two examples,
check repeated clicks and failed requests, and give reproduction steps.
Leave the files unchanged.
```

[Explore 12 prompts with reference pairs and acceptance checks](docs/examples.md), including timeline scrubbing, pinch zoom, long press, async tabs, download progress and reduced motion.

## Try Cuebook

[Download the standalone HTML demo](https://github.com/mpakus/open-ui-skill/releases/download/v0.2.0/cuebook.html) or open [examples/cuebook.html](examples/cuebook.html) from a checkout in your browser. It runs offline. The recordings and network delays are simulated, and cues reset on reload.

| Preview a swipe | Recover from failure | Confirm a save |
| :---: | :---: | :---: |
| ![Two covers share the frame while Evening tide stays selected.](docs/screenshots/swipe.png) | ![Pine valley with a failed save and a retry button at 47 seconds.](docs/screenshots/retry.png) | ![Blue hour with a saved cue at 2 minutes 39 seconds.](docs/screenshots/saved.png) |

1. **Drag the cover, then turn back.** The title and timestamp stay with the selected recording. Release near the starting point to cancel. Use the arrow buttons to reach the same recordings without swiping.
2. **Choose a cue.** Drag the waveform or focus it and use the arrow keys, Home or End. The saved time stays separate from the current position.
3. **Try a failed save.** Select **Fail next save**, then **Save cue**. Choose **Retry save** and immediately switch recordings. Return to the first recording to see its saved cue.
4. **Enable reduced motion.** Switch recordings again. You get the same selection and controls without lateral travel.

These screenshots show the included demo. Its illustrations and interactions are original. The following guides informed the design questions.

| Decision | References | Cuebook behavior |
| --- | --- | --- |
| When does a swipe commit? | [Bevel](https://github.com/21ar/open-ui/blob/main/guides/references/1641945550/DESIGN.md) · [Plasma](https://github.com/21ar/open-ui/blob/main/guides/references/1647747428/DESIGN.md) | A drag must pass 22% of the cover width at release. A cancelled pointer leaves the selection intact. |
| What changes during a scrub? | [SoundCloud](https://github.com/21ar/open-ui/blob/main/guides/references/1365151233/DESIGN.md) · [Quartr](https://github.com/21ar/open-ui/blob/main/guides/references/1872124092/DESIGN.md) | The waveform, thumb and accessible time update together. |
| When can the UI show success? | [Strava](https://github.com/21ar/open-ui/blob/main/guides/references/1732845544/DESIGN.md) · [Plasma](https://github.com/21ar/open-ui/blob/main/guides/references/1930968970/DESIGN.md) | The result belongs to the recording and timestamp captured when the save began. |

The 22% threshold and simulated 700 ms delay are demo choices. An agent should label estimates, link the references it consulted and say which recordings and input paths it actually checked.

## Search the catalog

Browse [interaction tags](https://github.com/21ar/open-ui/blob/main/browse/tags.md), [apps](https://github.com/21ar/open-ui/blob/main/APPS.md), [motion](https://github.com/21ar/open-ui/blob/main/browse/motion.md) or the [gallery](https://openui.lol/). For reproducible searches, use the optional Python 3.9+ helper from the skill folder. It requires only the standard library.

```sh
cd skills/open-ui-animations
python3 scripts/lookup.py carousel swipe onboarding --limit 2
python3 scripts/lookup.py "bottom sheet" drag --limit 4
python3 scripts/lookup.py --text waveform
python3 scripts/lookup.py --app Bevel --text swipe
python3 scripts/lookup.py --code 1641945550
python3 scripts/lookup.py --id motion/097
```

**What changed in v0.2.0.** Open UI now indexes guides by [ten-digit reference codes](https://github.com/21ar/open-ui/blob/main/AI.md). The helper resolves both formats. These two examples from the onboarding query illustrate the mapping.

| App | Reference code | Legacy ID |
| --- | --- | --- |
| Bevel | [`1641945550`](https://github.com/21ar/open-ui/blob/main/guides/references/1641945550/DESIGN.md) | `shots/2202` |
| Plasma | [`1647747428`](https://github.com/21ar/open-ui/blob/main/guides/references/1647747428/DESIGN.md) | `shots/2149` |

Each online lookup reads the [guide index](https://raw.githubusercontent.com/21ar/open-ui/main/guides/index.json) and [inventory](https://raw.githubusercontent.com/21ar/open-ui/main/library/index/inventory.csv). The helper filters locally and prints JSON with identifiers, titles, tags and links. It never sends search terms or downloads videos. All supplied tags must match. For an empty array, try fewer tags or use `--text`.

### Offline use

```sh
python3 scripts/lookup.py --root /path/to/open-ui --code 1641945550
```

Search needs only `guides/index.json` and `library/index/inventory.csv` under that root. For offline analysis, point the agent at any locally available guides and recordings. The [lookup guide](skills/open-ui-animations/references/lookup.md) explains missing media, older catalogs and app profiles.

## Verify changes

From the repository root, run the offline tests and check skill discovery.

```sh
python3 -m unittest discover -s tests -v
npx skills add . --list
```

The [CI workflow](.github/workflows/check.yml) tests catalog compatibility, unpacks the skill and compares its license with the repository copy. For UI work, use the [interaction checklist](skills/open-ui-animations/references/checks.md) to exercise repeated input, interruption, focus, layout changes and reduced motion.

## Credits and license

Independent project by [Renat "MpaK" Ibragimov](https://aomega.co). Thanks to [21ar/open-ui](https://github.com/21ar/open-ui) for the interaction library and [agent guide](https://github.com/21ar/open-ui/blob/main/AI.md). External recordings, guides and product artwork remain with their respective owners.

[MIT License](LICENSE) · Copyright (c) 2026 [Renat "MpaK" Ibragimov](https://aomega.co)
