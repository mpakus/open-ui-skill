# Twelve prompts for UI motion

[Back to the README](../README.md) · [Try the demo](../README.md#try-cuebook) · [Look up a reference](../skills/open-ui-animations/references/lookup.md)

Pick a prompt, substitute your component name, and invoke `$open-ui-animations` in Codex or `/open-ui-animations` in Claude Code or Cursor. Each pair of guides offers two things to investigate. The expected outcomes below are design choices for the example project.

## Swipe and scrub

### 1. Keep a swipe preview separate from the selection

> Add horizontal paging to the recording covers. A drag can expose the next cover, but the title, cue and save action belong to the current recording until release. Keep page scrolling and the existing arrow buttons.

Compare [Bevel's selection](https://github.com/21ar/open-ui/blob/main/guides/references/1641945550/DESIGN.md) with [Plasma's page indicators](https://github.com/21ar/open-ui/blob/main/guides/references/1647747428/DESIGN.md). Drag halfway, reverse to the start and release. The title and saved cue should stay put. Repeat with reduced motion.

### 2. Scrub an audio timeline

> Let me drag the waveform to choose a timestamp without saving it. Support arrow keys, Home and End. Keep the title and total duration visible throughout the gesture.

Study [SoundCloud's waveform](https://github.com/21ar/open-ui/blob/main/guides/references/1365151233/DESIGN.md) and [Quartr's timestamp and chapter labels](https://github.com/21ar/open-ui/blob/main/guides/references/1872124092/DESIGN.md). At either edge, compare the thumb position, displayed time and accessible value. Scrubbing must leave a saved cue intact.

### 3. Reveal a row action safely

> Add swipe-to-bookmark to the reading list. Show a preview under the row, keep the existing menu action, and make it possible to back out before release. Leave delete behavior untouched.

Compare [X's row actions](https://github.com/21ar/open-ui/blob/main/guides/references/1934557462/DESIGN.md) with [Strong's list editing](https://github.com/21ar/open-ui/blob/main/guides/references/1502040981/DESIGN.md). Swipe diagonally during a scroll. Verify row identity after sorting or filtering the list.

### 4. Adjust a value by dragging

> Our distance selector skips values on a slow drag. Fix the mapping from movement to increments. Keep the current units, let keyboard users make the same adjustment, and avoid announcing fractional preview values.

Compare [Runmo's distance picker](https://github.com/21ar/open-ui/blob/main/guides/references/1295500284/DESIGN.md) and [Baristro's adjustment dial](https://github.com/21ar/open-ui/blob/main/guides/references/1502766613/DESIGN.md). Exercise both bounds and reverse direction just after crossing a tick.

## Interruptions and focus

### 5. Reopen a closing sheet

> Reproduce the filter sheet disappearing when I reopen it during dismissal. Keep the active filters and typed search text. Restore focus to the opener only after a real dismissal.

Inspect [Recollect's expanding surface](https://github.com/21ar/open-ui/blob/main/guides/references/1547541080/DESIGN.md) and [Apple Music's collapsing controls](https://github.com/21ar/open-ui/blob/main/guides/references/1889105194/DESIGN.md). Reopen with a keyboard and wait past the original exit duration. Verify focus stays inside the new sheet.

### 6. Switch tabs while content loads

> Fix the selected indicator when users switch between three tabs faster than the panels load. Keep the existing activation model. The final tab, visible content and accessible selection must agree.

Compare [Airbnb's press feedback](https://github.com/21ar/open-ui/blob/main/guides/references/1382587954/DESIGN.md) with [Plasma's tier selector](https://github.com/21ar/open-ui/blob/main/guides/references/1775320981/DESIGN.md). Delay the first response, visit the third tab, then return to the second.

### 7. Cancel a long press

> Design a hold-to-confirm interaction for starting a focus session. Show progress, let the user slide away or release early to cancel, and provide an accessible confirmation button. Propose the states before editing code.

Study [Opal's progress fill](https://github.com/21ar/open-ui/blob/main/guides/references/1590015945/DESIGN.md) and [Unsplash's cancellation path](https://github.com/21ar/open-ui/blob/main/guides/references/1928029188/DESIGN.md). Cancel just before completion and check that the timer never starts.

### 8. Keep a zoom target anchored

> Review our gallery zoom behavior. Keep the photo under the pinch center when changing grid density. Include a keyboard-accessible zoom control. Report where the layout jumps and leave the files unchanged.

Compare [Apple Photos' grid](https://github.com/21ar/open-ui/blob/main/guides/references/1157047073/DESIGN.md) with [Biscuit's camera gestures](https://github.com/21ar/open-ui/blob/main/guides/references/1376051007/DESIGN.md). Try an off-center pinch, a reversal and a change of orientation.

## Loading, failure and recovery

### 9. Save a cue while navigating

> A slow save shows success on whichever recording happens to be open. Capture the recording ID and timestamp at submission. Prevent duplicate submissions, preserve a previous cue on error and let me retry.

Compare [Strava's save feedback](https://github.com/21ar/open-ui/blob/main/guides/references/1732845544/DESIGN.md) with [Plasma's setup progress](https://github.com/21ar/open-ui/blob/main/guides/references/1930968970/DESIGN.md). Save on one recording, switch to another, then return. Only the first should show the saved time.

### 10. Show honest download progress

> The export progress ring reaches 100% while the file is still being prepared. Show an indeterminate state until the server gives a total. Allow cancellation and retry without creating duplicate exports.

Compare [Super Story's progress ring](https://github.com/21ar/open-ui/blob/main/guides/references/1803585588/DESIGN.md) and [Unsplash's quick actions](https://github.com/21ar/open-ui/blob/main/guides/references/1928029188/DESIGN.md). Try an unknown total and a stalled final step. Leave the download link unavailable until a file exists.

### 11. Confirm a destructive gesture

> Review the photo deletion flow. A swipe should preview the action and open the existing confirmation dialog. Cancel should restore the image and focus. Do not run a real deletion.

Compare [Flashback's photo gesture](https://github.com/21ar/open-ui/blob/main/guides/references/1983327733/DESIGN.md) with [Strong's row management](https://github.com/21ar/open-ui/blob/main/guides/references/1502040981/DESIGN.md). Use a fixture and a mocked write. Verify that cancelling sends zero requests.

### 12. Reduce distracting feedback

> Audit the animated search field and selected tab on the results screen. Keep focus and selection obvious with reduced motion enabled. Recommend which effects to keep, shorten or remove, with reasons and no code changes.

Study [Uber's border highlight](https://github.com/21ar/open-ui/blob/main/guides/references/1920758992/DESIGN.md) and [Airbnb's tab press](https://github.com/21ar/open-ui/blob/main/guides/references/1382587954/DESIGN.md). Compare keyboard focus and selection with animations disabled. A user should be able to tell them apart in a single frame.
