---
name: baseline-observability
description: Observability for the engineering baseline (BL-09) - what we create or change, we observe. New and changed code comes with the metrics, logs or traces that show it working, every deploy is checked in the telemetry, and someone is alerted when it stops working. Use when writing a new service, feature or job, changing how something behaves, deploying, adding monitoring, dashboards or alerts, or asking "is it working".
---

# Observability (BL-09)

**Decision:** what we create or change, we observe. Everything that runs reports whether it's working and what it's doing, and someone is told when it isn't.

When the AI does the heavy lifting, the person runs code they only partly understand. The diff says what the code is supposed to do and the tests cover the cases someone thought of, but only the telemetry shows what it actually does once it's running. So observing a change is part of making it, not a project for later.

## With every change

- **Ask how we'll know it works.** Before writing code, say what will show that the change is working in production, and what would show that it isn't.
- **Instrument in the same change request.** New code comes with its telemetry:
  - a service or endpoint: request count, errors and duration, labeled by route and status;
  - a job or script: when it ran, whether it succeeded, how long it took and how much it did;
  - an integration with something else: calls, errors and latency of the dependency;
  - anything with a queue, cache or limit: how full it is.
- **Prefer standards.** [OpenTelemetry](https://opentelemetry.io) for traces, metrics and logs, so the backend can be changed later; Prometheus conventions for metric names (`_total`, `_seconds`, base units) and low-cardinality labels. Never put user data, IDs or secrets in labels or logs.
- **Logs are structured** (JSON or logfmt) with a level, a message and the fields that explain it.
- **Describe it in the change request:** which signals were added, what normal looks like, and which query or dashboard shows it.

## Going deeper

This skill decides what to observe and checks that it's there. For how, in the project's language, Collector or semantic conventions, use [OllyGarden's OpenTelemetry skills](https://github.com/ollygarden/opentelemetry-agent-skills) if they're installed (`otel-go`, `otel-python`, `otel-collector`, `otel-semantic-conventions`, `otel-cicd` and others). They look up current upstream docs instead of relying on what the model remembers, which matters for a project that changes as fast as OpenTelemetry. See [related-skills.md](../baseline/references/related-skills.md) for how to install them.

## After a deploy

Check the telemetry, not just the deploy status. Did the change do what it should, did the error rate or latency move, and did anything else change that shouldn't have? Say what was checked. If nothing can show it, that's the next thing to add.

A deploy that restarts a service waits until the service reports ready before it's marked as done.

## Alerts

- Alert on symptoms a user would notice (it's down, it's failing, it's slow, the job didn't run), not on every cause.
- Every alert says what's wrong and what to check first.
- A "didn't run" or "no data" alert for every scheduled job and every exporter, since silence looks the same as health.
- Keep alert rules in the repo, and test them where the tool allows it (`promtool test rules`).

## The deploys themselves (Lead)

CI runs are worth observing too: how long they take, which step failed, how often a deploy is rolled back. Sending pipeline runs as traces (the run, its jobs and its steps as spans) to the same backend makes slow and flaky pipelines visible, with OpenTelemetry's CI/CD conventions or the backend's own CI integration.

## Levels

- **Learn:** you find out it's broken when someone tells you.
- **Practice:** metrics or logs collected, a dashboard, an alert when it's down, problems noticed at about the same time as the people using it, and new or changed code comes with the telemetry that shows it working.
- **Lead:** problems usually noticed before the people using it, every change checked in the telemetry after it's deployed, the deploys themselves observed, alerts that lead straight to the data that explains them, and alerts based on what users experience, for example service level objectives.
