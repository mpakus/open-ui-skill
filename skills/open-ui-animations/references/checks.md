# Interaction checks

Choose checks that can expose a failure in the target component. Record the starting state, input, and observable result. Inspect the middle of a transition as well as both endpoints.

| Exercise | Expected result |
| --- | --- |
| Repeat the action during settling, then reverse it | The last accepted intent wins. An old callback cannot commit a second action or steal focus. |
| Navigate away or unmount during motion | Pending work stops. Returning shows the state the product is meant to preserve. |
| Use keyboard or a visible alternative to the gesture | The same destination is reachable, with a visible focus indicator and a meaningful accessible name and state. |
| Enable reduced motion before the action | The same value, controls, focus, and announcements are available without decorative travel. Completion works even when no animation event fires. |
| Try the smallest supported width, a wide layout, and long text | The anchor stays stable. Labels wrap safely, focus remains visible, and targets remain usable. |

## Swipe, drag, or reorder

- Try a short release, a committed flick, a reversal, and an input cancellation. Compare the visible item with the selected value. A cancelled preview must leave persistent data intact.
- Start vertically over a horizontal swipe region. Confirm that the surrounding view can still scroll. Check the first and last items and the project's directionality rules.
- Move via buttons or keyboard. Verify that focus survives a content swap and assistive feedback describes the committed item once.

## Sheets, dialogs, and disclosure

- Reopen while closing. Verify that the earlier dismissal cannot remove the newly opened content or unlock background scrolling prematurely.
- Cancel a partial drag with the on-screen keyboard visible. Check the focused field, typed value, and scroll position.
- For a modal, keep focus inside while open and restore it to the opener or a logical successor on dismissal. For an inline disclosure, preserve normal tab order and update expanded state.

## Async feedback

Delay the response, repeat the action, then simulate failure and retry. Verify the number of submitted actions, the visible status, and the final value. A success animation must correspond to a successful result. Confirm that a late response cannot undo the latest accepted change.
