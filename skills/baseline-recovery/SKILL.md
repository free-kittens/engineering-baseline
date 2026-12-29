---
name: baseline-recovery
description: Backups, recovery, incidents and learning from failure for the engineering baseline (BL-10 and BL-11) - back up everything that isn't in Git, prove the way back, tell the people who depend on a project when it's down, and write down what happened so neither people nor the next AI session repeat it. Use when setting up backups, planning a rebuild, after an outage, incident or failed deploy, when fixing a bug that hurt, or when asked for a post-mortem.
---

# Backups, recovery, incidents and learning from failure (BL-10, BL-11)

## BL-10 Backups and recovery

**Decision:** anything that isn't in Git is backed up somewhere else, and the way back has been tried.

1. **List what isn't in Git.** Infrastructure state, databases and volumes, secrets and their files, uploaded content, the runner's configuration. Ask the person about anything the repo can't show.
2. **Back each one up off the device.** A script in the repo that copies it to another machine or object storage, with encrypted output where the data is sensitive. Secrets are backed up only in encrypted form.
3. **Write the rebuild in the README:** from a new machine, what to install, which backups to restore, in what order, and how to check it worked. Cover data, infrastructure and credentials, and what depends on this project. Point out single points of failure, such as a runner, its state and its services all on one machine.
4. **Try it, at least once a year.** Restore to a scratch location or a spare machine and check the result. A backup that has never been restored is a hope, not a backup. Record the date of the last successful restore in the README, and update the plan when something new is added.
5. **Plan for not getting it back (Lead).** Say what happens if it can't be restored in a reasonable time: what the people using it do instead, and what's rebuilt first.

Levels:

- **Learn:** if the disk dies, start over.
- **Practice:** state, secrets and data backed up off the device, a written plan to rebuild in the README, and the restore tried at least once a year.
- **Lead:** rebuilding is mostly running the infrastructure code and restoring the backups, and the plan says what happens if it can't be restored in time.

## BL-11 Incidents and learning from failure

**Decision:** when something breaks, the people who depend on it hear about it, and what happened and what changed because of it is written down.

### Before anything breaks

Write in the README who depends on the project (users, other services, the family) and how they'll be told when it's down: a status note, a message in the channel they use, a pinned issue. Write down where to start looking: the dashboards, the logs, the alerts (`baseline-observability`).

### While it's broken

Tell the people affected that it's known and being worked on. Keep a short log of times, what was seen and what was tried, in the issue for the incident, so someone else could pick it up.

### Afterwards

After an outage, a failed deploy or a bug that hurt:

1. **Fix it first.** Write down only what's needed to fix it while it's happening: times, what was seen, what was tried.
2. **Write it up**, blameless and short, from [templates/post-mortem.md](templates/post-mortem.md): what happened, the impact, the cause as far as it's known (say "suspected" when it isn't proven), what fixed it, and what changes so it doesn't happen again.
3. **Make the lesson stick.** Every write-up ends with at least one change in the repo: a test that reproduces it (BL-02), an alert that would have caught it sooner (BL-09), a check in CI, or a line in the AI's instructions (BL-12). The next AI session has no memory of this one, so a lesson that isn't written where it reads will be repeated.
4. **Keep it where people look:** `docs/post-mortems/YYYY-MM-DD-<name>.md`, linked from the issue or change request that fixed it.

Don't speculate about causes as if they were facts, and don't blame a person, including the one asking.

Levels:

- **Learn:** it gets fixed and forgotten, and nobody knows who depends on it.
- **Practice:** who depends on it and how to tell them is written down, and after anything that hurt there's a blameless note on what happened, its cause and the actions, with a test or check so it doesn't happen again.
- **Lead:** write-ups are published for others to learn from, a post-mortem is closed only when its actions are done, and the lessons go into the AI's instructions.
