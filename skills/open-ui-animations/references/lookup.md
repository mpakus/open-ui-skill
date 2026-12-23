# Finding an interaction

## Browse by hand

Start at [tags](https://github.com/21ar/open-ui/blob/main/browse/tags.md) for a component or gesture, [apps](https://github.com/21ar/open-ui/blob/main/APPS.md) for a product, or [motion](https://github.com/21ar/open-ui/blob/main/browse/motion.md) for visual transitions. The [gallery](https://openui.lol/) can help narrow a visual search.

A tag link such as `shots-76.md#entry-1647747428` carries a ten-digit reference code after `#entry-`. Use `1647747428` as the lookup key. The page number can change.

Resolve the code in `entries` and the product name in `apps` in [guides/index.json](https://raw.githubusercontent.com/21ar/open-ui/main/guides/index.json). Both mappings return paths from the repository root. For a legacy ID such as `motion/097`, use `legacy_entries`, or `entries` in older checkouts. Preserve the section and leading zeros. The [code index](https://github.com/21ar/open-ui/blob/main/library/index/reference-codes.csv) connects both identifiers.

Follow **Play recording** from the guide. Resolve relative links against its directory. In the [collection metadata](https://github.com/21ar/open-ui/tree/main/library/index), media paths start inside `library/`. For image notes, look up the exact `media[].file` in `images`.

## Optional Python lookup

Run the [helper](../scripts/lookup.py) with Python 3.9+ from the installed skill directory, or use the absolute path to the script. It reads the guide index and inventory CSV. It prints JSON with reference links and leaves media retrieval to you.

```sh
python3 scripts/lookup.py carousel swipe onboarding --limit 2
python3 scripts/lookup.py "bottom sheet" drag --limit 4
python3 scripts/lookup.py --text "swipe" --app "Bevel"
python3 scripts/lookup.py --code 1641945550
python3 scripts/lookup.py --id motion/097
python3 scripts/lookup.py --root /path/to/open-ui --id shots/2202
```

Each positional argument must match a whole interaction tag. The search ignores case and keeps catalog order. Use quotes around multiword tags. The optional `--text` filter looks for a phrase in titles and descriptions. It can find entries without tags. `--app` matches a complete app name. All filters must match.

Prefer the returned `reference_code` for citations. The `id` field retains the legacy identifier. Older snapshots may report `null` for the code. A direct code lookup can return an app profile with `recording: null`. Follow a related interaction to find a playable example.

An empty result is `[]`. Remove the least important tag or try a phrase. If the helper cannot run, follow the manual route. With `--root`, the helper reads only local `guides/index.json` and `library/index/inventory.csv`. The output still includes upstream URLs for attribution. To inspect a local guide, open the corresponding path under the checkout.

## Compare two candidates

For a swipeable onboarding flow, try these two guides.

| Guide | What its text describes | What to check in the recording |
| --- | --- | --- |
| [Bevel · 1641945550](https://github.com/21ar/open-ui/blob/main/guides/references/1641945550/DESIGN.md) | A new selection settles in the center as supporting content changes. | Does the text follow the finger or wait for the new selection? |
| [Plasma · 1647747428](https://github.com/21ar/open-ui/blob/main/guides/references/1647747428/DESIGN.md) | A walkthrough coordinates its page, progress dots, and final action. | When does the action label change relative to the moving page? |

A possible design for the target app keeps a fixed footer and updates the label and dots from one committed page index. A cancelled drag keeps the current action. This is a proposed implementation. Check the target project's behavior before adopting it.
