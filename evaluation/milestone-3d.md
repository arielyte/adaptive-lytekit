# M3D · Frontend and visual engineering

## Research and decision

Local HEAD was 7c6ee0b with M3A–C changes and evidence in the working tree. M3B demonstrated selective reading on a cache repair, with mixed whole-session efficiency. M3C covers tracing an interaction across the affected service and persistence boundaries. Neither milestone measured visual engineering.

The remaining gap was deciding when visual guidance adds value, grounding a change in the project's design system, and identifying what each UI check can establish. The orchestrator now links one optional visual guide for meaningful requirements when project checks or an installed method leave a gap. The controller adds a short rule for accurately reporting UI evidence. Keep the existing activation, routing, full-stack and task-state mechanisms.

- Browser automation can assert interaction and state independently from screenshot comparisons. Compare visuals in a controlled render environment and review the result against the intended design. [Playwright assertions](https://playwright.dev/docs/test-assertions) · [Visual comparisons](https://playwright.dev/docs/test-snapshots)
- Automated accessibility tools can catch some failures. Manual evaluation is needed for broader conformance. Reflow testing should reflect the applicable requirement and changed content. [W3C accessibility evaluation](https://www.w3.org/WAI/test-evaluate/) · [WCAG 2.2 reflow guidance](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) · [Playwright accessibility testing](https://playwright.dev/docs/accessibility-testing)
- Coding clients already inspect code and run project tools. Browser support depends on the surface and permission profile. Prefer the installed runner or supported browser tooling in the selected client. [Codex CLI](https://learn.chatgpt.com/docs/cli) · [Claude Code tools](https://code.claude.com/docs/en/tools-reference) · [Antigravity CLI reference](https://antigravity.google/docs/cli/reference/)
- Local inventory found Chromium and the Playwright browser-automation skill. A standalone Playwright command was absent from PATH. Impeccable already covers design system, responsive and accessibility work. The installed design skill covers extracting an existing website's design system. These observations are inventory only. No browser runner or skill was activated for visual work.

## Scenario walkthroughs

| Scenario | Expected selection and evidence |
| --- | --- |
| Trivial CSS correction | Inspect the affected rule and use the closest relevant check. Skip the optional guide and broader redesign. |
| Existing design system | Read the nearest tokens and representative component. Preserve the requested design direction and surrounding conventions. Check the changed view within those conventions. |
| Build passes, responsive layout fails | Render at the failing width and a relevant comparison width. Inspect overflow, hierarchy and surrounding layout. A build pass leaves rendering open. |
| Missing loading or error state | Exercise the affected state with controlled input, observe the visible result and recovery, and label a mocked service response. Use the full-stack guide only if the service contract also needs testing. |
| Visually correct but nonfunctional control | Activate it through the relevant input and assert its result. A screenshot or a DOM node with the correct label leaves the action unverified. |
| Accessibility regression | Check the affected requirement, such as keyboard operation and focus visibility. Record the automated checks and any outstanding manual or assistive technology review. |
| Browser unavailable | Run useful source and local checks. Mark the affected render or interaction check blocked or unexecuted. |
| Subjective design requirement | Compare a rendered proposal with the agreed reference. Ask the authorized user to resolve remaining subjective choices and leave human acceptance pending. |

The [focused deterministic test](../tests/test_m3d.py) reuses the unchanged task evidence validator with synthetic observations. Capture does not fill the separate layout-inspection criterion. Build and automated scan results leave interaction and keyboard checks open. Actual synthetic browser evidence still leaves the human criterion open until a separate review result is supplied. This tests evidence bookkeeping. It cannot authenticate visual observations or prove agent adherence.

## Practical evaluation

Use this method during a separately authorized responsive form or settings-panel correction in a real project. Start from the existing component and tokens. Agree on the specific visual defect and expected behavior. Use the project's existing browser setup to reproduce the issue at the failing and representative widths. After the fix, inspect the affected view and exercise its primary control with keyboard input. Where relevant, observe loading or a reproducible error and recovery. Keep deployment and subjective approval separate, and leave unaffected components alone.

Record the measured viewport and state, what was visually inspected, the actual interaction result, verification limits, and any unnecessary reference load or repair cycle. Compare before and after against the agreed criteria. This milestone ran no live visual implementation or model evaluation.
