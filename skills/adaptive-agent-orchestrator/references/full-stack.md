# Full-stack engineering

Use for a change or defect whose outcome depends on a contract between application components. For a local change with no crossing at risk, use focused native checks.

## Trace the affected path

1. Name the user action, expected outcome, relevant role and starting state. Identify the owners and current contracts at the boundaries that can affect that outcome. Include known consumers or stored data that must remain compatible.
2. Follow the smallest failing or changed path. Observe the relevant input and output across each suspected boundary. For a save, that might be UI state, the request and its error handling, the server decision, and the value read back after reload. Follow an additional layer only to explain a discrepancy or verify a requirement. Reuse the repair playbook only if a diagnosis gap calls for it.
3. State the invariant before changing the contract. Check which component should enforce it. Keep permissions enforced by the service that owns the action. For a versioned contract, exercise an existing client or data sample when compatibility matters. Use authorized test identities and disposable state for denied actions, failures, retries and overlapping operations.

## Match the check to the risk

| Risk | Useful check |
| --- | --- |
| UI interaction or state is wrong | Exercise the affected journey in an available browser. Inspect user-visible state after the action, response or reload as applicable. |
| API request, response or error shape changes | Test the relevant consumer and provider contract, including the error path. Use the existing API or test runner. |
| Isolated components pass but the seam fails | Run the real affected components together in an authorized test environment. Keep mocked checks as evidence for the paths they simulate. |
| A write or retry leaves incorrect state | Read it back through a fresh request or reload. Check that a failure leaves the expected state and repeated or reordered operations obey the contract. Use controlled ordering for concurrency when it matters. |
| A role or account boundary changes | Check both allowed and denied actions under the intended identities, and check for unintended writes on denial. |

Use the smallest set of checks that covers the risks. Start with focused tests where they can isolate a cause. Report the actual runtime, components and substitutes exercised, observed results, and checks that could not run. A build covers building. A mock covers its simulated boundary. Local checks cover the local environment. If browser, credentials or deployment access is missing, run useful authorized checks and leave the affected requirement open.
