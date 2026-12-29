# Capability handling

Capabilities belong to the host session, model, workspace and permission configuration. Native skill support alone does not guarantee any row below. OVER requests no tool preapproval and contains no execution helper.

| Available capability | Audit behavior | Missing capability |
| --- | --- | --- |
| Project file reads | Inspect bounded sources and configuration | Cannot substantiate source findings; record limitation |
| Bundled reference reads | Load selected modules, templates and schemas relative to installed skill | Report loading failure; do not invent reference contents |
| Terminal in authorized isolation | Run inspected approved checks; record cwd/exit/output | Static-only evidence and not-run execution checks |
| Browser or UI inspection | Observe actual interactions and accessible state | Source observations only; rendered UI checks not-run |
| Network | Only within explicit task scope/authorization | Normal skill use remains offline; external checks not-run |
| Test hardware/production-like dependencies | Verify relevant target behavior in approved environment | No fabricated hardware, capacity or live integration claims |
| Independent reviewer | Review plan completeness and evidence | Release decision remains unapproved |
| JSON validator | Validate schema and semantic invariants | Label output unvalidated; do not claim validator success |

Permission denials are respected. Do not replace missing approved capabilities by uploading private code, installing a tool, bypassing host trust, enabling auto-approval or silently using another account. Continue safe independent work within the available evidence scope.
