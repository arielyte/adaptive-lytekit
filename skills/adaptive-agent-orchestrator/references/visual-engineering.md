# Visual engineering

Use for an affected screen or interaction with meaningful layout, design, responsive or accessibility requirements when the project checks or an existing design method leave a gap. For a routine CSS correction, use the closest targeted check and skip this guide.

## Establish the intended result

- Identify the user journey, design direction and affected components. Inspect the nearest representative screen, relevant tokens and components. Preserve surrounding conventions and explicit direction. Check layout, hierarchy, typography, spacing and color only where they affect the requested outcome.
- Identify relevant viewport widths and states before editing. Include loading, empty, error or disabled behavior when the change can affect them. Name applicable accessibility requirements. If a state depends on a service or persistence contract, use the [full-stack guide](full-stack.md) only for the seam that needs investigation.
- Reuse an existing design or browser method where it fits. Check the necessary tool once. Use deterministic fixtures or intercepted responses for UI states when permitted, and label those substitutes. Keep subjective choices that lack an agreed reference open for user review.

## Collect evidence for the changed behavior

| Requirement | Evidence |
| --- | --- |
| Responsive layout and visual intent | Render the affected screen at meaningful widths, including the failing width or breakpoint when known. Inspect hierarchy, spacing, overflow and adjacent components. If using screenshots, inspect them against the agreed reference or expected result and record viewport and state. Capture alone establishes an artifact. |
| An interaction or state transition | Operate the control and assert the resulting visible state, navigation or side effect. Include keyboard input when relevant. Static appearance or DOM presence alone leaves functional behavior open. |
| Accessibility | Check relevant semantics, accessible names, focus order and visibility, keyboard operation, contrast or reflow as applicable. Use available automated checks and state their scope. Record any remaining manual or assistive technology evaluation required for conformance. |
| Subjective design acceptance | Show the rendered result and ask the authorized reviewer about the unresolved choice. Preserve objective checks while approval is pending. |

Reuse existing runtime and project checks. Record the environment, affected state, observed result and any unexecuted check. A build result alone provides no rendered evidence. DOM inspection can verify structure or measured geometry without establishing the overall appearance. Local observations apply to the local runtime. If the browser or screenshot inspection is unavailable, run independent useful checks and state which claims remain unverified.

Correct a specific observed mismatch and rerun the affected checks. Use the existing correction bound and stop at the agreed result, an unresolved subjective decision or a blocker. Avoid unrelated redesigns and repeated aesthetic revisions without new evidence.
