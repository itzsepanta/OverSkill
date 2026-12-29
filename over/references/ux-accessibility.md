# UX and accessibility

## Purpose and scope

Assess whether humans can complete relevant tasks using supported interaction modes. Applies to web/mobile/desktop UI, CLI flows and human-facing documentation; visual browser checks may be irrelevant to a pure library.

## Methodology

Follow critical journeys, error/recovery states and first-use paths. For UI inspect semantic names/roles, keyboard navigation, focus order/visibility, dialogs, labels, contrast, zoom/reflow and status announcements. Use project accessibility requirements and relevant WCAG criteria, naming version/level when used. For CLIs inspect help, exit status, readable errors, noninteractive behavior and assistive output. Inspect scripts before invoking browser/test tools.

## Required evidence

Actual interaction steps and outcomes, viewport/platform, keyboard sequence, accessible-tree or assistive observations and precise element/source locations. Source-only review can identify likely missing labels but cannot claim rendered contrast or screen-reader success.

## Common failure patterns

Keyboard traps, lost dialog focus, unlabeled controls, color-only errors, inaccessible dynamic feedback and flows that discard user input after validation failure.

## Severity criteria and verification

A blocked critical journey for keyboard/assistive users can be high; localized friction medium/low. Verify with the relevant interaction mode and separate automated scanner indications from confirmed user impact.

## Reporting and limitations

Record affected users, journey, reproduction, criterion and remediation. Automated tools cover a subset; absent browser/assistive technology means not-run checks and explicit limits, not a clean accessibility verdict.

## Operational checkpoints and confidence

- Complete the critical task with keyboard alone, including failure recovery and dialog focus restoration.
- Inspect accessible names and dynamic announcements against actual rendered state.
- For CLI-only projects test exit status, redirected output and noninteractive errors instead of browser criteria.

Apply the shared [confidence and finding-state rules](evidence-verification.md#finding-states) to these observations. Direct decisive or repeatable evidence supports high confidence; missing runtime steps reduce confidence/state and remain explicit limits. Confidence never reduces impact severity or grants execution permission.
