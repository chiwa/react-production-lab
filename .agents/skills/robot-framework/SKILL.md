---
name: robot-framework
description: Author or repair Robot Framework RequestsLibrary API and Browser Library UI acceptance suites. Use for business acceptance and multi-user evidence; skip unit tests and raw protocol-only assertions.
metadata:
  version: "2.0"
---

# Robot Framework

## When to use

Use for user/API acceptance scenarios, fixture isolation and redacted Robot reports. Do not use as primary for unit tests, load tests or low-level SSE/STOMP parser assertions.

## Composition

Primary for acceptance suites. Add `spring-boot-development` for API fixture/contract changes, `react-development` for UI hooks/selectors, `sse-development` / `websocket-development` for protocol helpers, or `security-review` for test credential/policy design.

## Minimal context

Inspect existing runner/config, suite/resources layout, supported Python/Robot/Browser/Node versions and feature acceptance. Read [Robot conventions](../../../docs/TESTING_STRATEGY.md#robot-framework-conventions). IDs: NFR-08 and scenario-specific FR/NFR.

## Workflow

1. Translate acceptance into tagged independent scenarios. Use tests/robot/api/, tests/robot/browser/ and tests/robot/resources/ when initializing the approved suite; retain an established layout if it differs and document the mapping.
2. Apply proposed tag taxonomy: chapter:NN, req:FR-xx or req:NFR-xx, layer:api or layer:browser, and smoke/regression; add security/recovery for those cases. Keep taxonomy tool-independent until runner selection is confirmed.
3. Create per-test synthetic resource IDs and independent authorized identities/branches/rooms. Obtain API credentials through the reviewed fixture auth flow, not a weaker production SPA/password grant. Cleanup only owned data and always close contexts/connections.
4. RequestsLibrary asserts explicit status and contract body for allowed and denied cases. Browser Library uses accessible/stable selectors, one context per user and separate pages for tab behavior; assert nonrecipient isolation as well as delivery.
5. Wait on observable event IDs/counts/job state with bounded polling/assertions; replace sleeps with readiness conditions. Keep business keywords reusable without hiding key assertions; isolate raw protocol helpers when needed.
6. Prove credential redaction using harmless sentinels in logs, output.xml, screenshots and traces before publishing artifacts. Keep tokens out of visible keyword args; redaction must include failure paths. Pin tool/browser binaries and record environment/results.

## Decisions and failure handling

If test identity provisioning or runner commands are missing, return a fixture/runner plan and execute only available checks. A flaky test is a defect to diagnose, not rerun-until-green. Do not share mutable login/data across parallel tests or duplicate full standalone Playwright suites without a reason.

## Verification

Run the targeted API/UI suite with isolated data, verify teardown after forced assertion failure and inspect redacted artifacts. Verify both positive and cross-branch/recipient negative results; low-level protocol gaps go to integration/helpers rather than claims about RequestsLibrary streaming.

## Output contract

Return scenario/requirement tags, fixture/context isolation, exact runner/tool versions, actual pass/fail/not-run counts, redacted report locations and unresolved gaps.

## Acceptance and review

- Scenarios wait deterministically on business state and remain independent across users/parallel runs and failure teardown.
- Artifacts prove the specified allowed/denied journeys without credentials; missing runners/services are reported as not run, never passing acceptance.
