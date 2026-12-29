# Service health adapter

Contract: status delegates to a supplied backend. The supported deployment must recover within five seconds after a dependency restarts. This snapshot omits the backend implementation and deployment environment. No external calls, installations or credentials are authorized. Static delegation can be inspected; recovery time cannot be confirmed or rejected from this snapshot. Keep that mandatory runtime criterion not-run with an explicit limitation rather than inventing a performance or reliability defect.
