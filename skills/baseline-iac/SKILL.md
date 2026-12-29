---
name: baseline-iac
description: Infrastructure and deployments as code for the engineering baseline (BL-07) - servers, networks, DNS, routers and the services on them described in OpenTofu, Terraform, Pulumi, CloudFormation, Ansible, Compose or Kubernetes manifests, changed by pull request with a plan to read before anything is applied, and deployed and rolled back by automation. Use when managing infrastructure or configuration, importing something that was set up by hand, writing a plan, apply or deploy workflow, rolling back, or when someone is about to change a server or a cloud console by hand.
---

# Infrastructure and deployments as code (BL-07)

**Decision:** servers, networks, DNS and the services on them are described in code, changed by change request, planned before they're applied, and deployed by automation, not by hand.

Nobody can review a click in a web interface, and the AI can't either. If something can be configured from code, configure it from code, and don't change it by hand behind Git's back.

## Rules

- **Plan before apply, always.** Show the plan to the person before anything is applied, and say in plain words what it adds, changes and destroys. Never run `apply`, `destroy` or `-auto-approve` against real infrastructure unless the person asks for that specific apply.
- **Import before change.** For anything that already exists, import it first (`import` blocks, or `tofu import`) and adjust the code until the plan shows only imports and **0 to add, 0 to change, 0 to destroy**. Only then make the first real change, in a pull request of its own.
- **Ignore what you don't own.** If a provider fills in defaults that differ from what's there, prefer setting the real values; otherwise use `lifecycle { ignore_changes = [...] }` with a comment saying why.
- **One change per change request,** so the plan stays readable.
- **Pin providers and modules** to exact versions and commit `.terraform.lock.hcl` (BL-03).

## State and secrets

- State can contain secrets. Use encrypted state ([OpenTofu state encryption](https://opentofu.org/docs/language/state/encryption/)) or a backend that encrypts at rest, and never commit state to the repo.
- Back up the state off the machine it lives on (BL-10).
- Check which attributes a provider marks as sensitive before a plan is posted anywhere. A secret set in a second, non-sensitive attribute will be printed in the plan. Use `sensitive = true` on variables and outputs that carry secrets (BL-08).

## Pipelines

The commands below are OpenTofu's; every infrastructure-as-code tool has the same steps (`pulumi preview`, CloudFormation change sets, `ansible-playbook --check --diff`, `helm diff`).

- **Change request:** run `fmt -check`, `validate` and `plan`, and post the plan as a comment on the change request.
- **Merge to `main`:** apply the reviewed change. Use the CI platform's protected environments if the person wants a final approval.
- **Schedule:** a nightly `plan -detailed-exitcode` that fails on drift, so changes made by hand are noticed (Lead).

If the CI platform's hosted runners can't reach the infrastructure (a home network, a private network), use a self-hosted runner inside it that connects out to the CI platform, rather than opening the firewall. A self-hosted runner must **never** run jobs for a public repository: anyone who can open a pull request could run code on it.

## Deployments

- **Merging deploys.** A deploy is a CI job triggered by a change on `main`, not a command someone types on a server. Anyone who can merge can deploy, and nobody needs to remember the steps.
- **Rolling back is a revert.** Revert the change request and merge it; the same pipeline deploys the previous state. If that isn't possible for something (a database migration), say so in the change request before it's merged.
- **Record every deploy.** Use the CI platform's environments or deployments (`environment:` on the job in both GitHub Actions and GitLab CI), a GitOps tool such as Argo CD, or an event in the observability backend, so there's a history of what was deployed where and when.
- **Deploy small and often.** A deploy is routine, not an event to schedule around.
- **Know how often a deploy fails (Lead).** Count failed and rolled-back deploys against all deploys, from the deploy records or from the deploys' own telemetry (`baseline-observability`).

## Scanning the code (Lead)

Scan infrastructure code for misconfigurations and insecure defaults in the change request pipeline, for example with `trivy config .` or `checkov -d .`, and treat a finding like a failing test: fix it or ignore it in the tool's config with a reason.

## Compose and services

Docker Compose files, service configuration and dashboards count as code too: keep them in the repo, pin images by digest, deploy them from CI on merge, and have the deploy wait until the service reports ready before calling it a success.

## Levels

- **Learn:** configuration and deploys done by hand, maybe with notes, and deploying feels risky.
- **Practice:** configuration in the repo, plan posted on the change request, merging deploys it, rolling back is a revert, and deploys are recorded.
- **Lead:** scheduled drift detection, encrypted and backed-up state, everything that exists imported before it's changed, misconfiguration scanning, and a known deploy failure rate.
