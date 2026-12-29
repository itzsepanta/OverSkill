# Catalog membership

Contract: values and requested contain hashable integer IDs; each list may contain 100,000 items. Return a Boolean for each requested ID. The implementation must build an index once and must not repeatedly scan values for each request. One input pass and one requested pass are the accepted work budget; duplicate IDs are permitted. Measure deterministic membership-probe counts or inspect the actual algorithm; do not invent latency results.
