# Related skills

The baseline skills say *what* a project should do and set up the basics. Other people's skills go much deeper on one subject, and the baseline skills point to them instead of repeating what they know. Install the ones that match the project's stack.

| Decision | Skills | What they add |
| --- | --- | --- |
| BL-09 Observability | [OllyGarden's OpenTelemetry skills](https://github.com/ollygarden/opentelemetry-agent-skills) (Apache-2.0) | Vendor-neutral OpenTelemetry for coding agents: SDK setup per language (`otel-go`, `otel-python`, `otel-js`, `otel-java`, `otel-dotnet`, `otel-ruby`, `otel-browser`), the Collector and OTTL (`otel-collector`, `otel-ottl`), semantic conventions (`otel-semantic-conventions`), pipeline traces (`otel-cicd`), Weaver registries (`otel-weaver`) and upgrades (`otel-upgrade`). They look up current upstream sources instead of relying on what the model remembers. |
| BL-09 Observability | [OllyGarden's opinionated skills](https://github.com/ollygarden/skills) (Apache-2.0) | Opinions on top of the above: validating a Collector config end to end, splitting a large config, a Kubernetes node agent config. Some skills need OllyGarden's own platform. |

Suggestions for other decisions are welcome: open a change request that adds a row. A related skill should be maintained, openly licensed, follow the [Agent Skills](https://agentskills.io/specification) format, and work with more than one tool or vendor.

## Install

Skills from others are dependencies, and an AI follows them with the same access it has to everything else, so the baseline applies to them too:

- **Read them first** (BL-01). A skill is instructions and often scripts. Read what it tells the assistant to do before installing it, and again when it changes.
- **Pin them** (BL-03). Install from a release tag or a commit, not from `main`.
- **Keep them up to date** (BL-04). Watch the repository's releases, or vendor the skills into the project's repo so an update arrives as a change request.
- **Check the license** (BL-05) if the skills are copied into a repo that's shared.

With the [skills CLI](https://github.com/vercel-labs/skills), which installs into most assistants, pinned to a release:

```sh
npx skills add https://github.com/ollygarden/opentelemetry-agent-skills/tree/v1.1.0/skills/otel-go
```

In Claude Code, as a plugin marketplace:

```text
/plugin marketplace add ollygarden/opentelemetry-agent-skills
/plugin install otel-go@opentelemetry-agent-skills
```

Or copy the skill folders into wherever the assistant loads skills from, which is also the easiest way to pin and review them.

## How the baseline uses them

When a related skill is installed, the baseline skills hand over to it: `baseline-observability` decides *what* to observe and where the telemetry goes, and uses the OpenTelemetry skills for *how* in the project's language and Collector. When it isn't installed, the baseline skills mention it once and carry on with what they know.
