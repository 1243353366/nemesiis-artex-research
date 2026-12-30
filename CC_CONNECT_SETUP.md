# Gemini + cc-connect onboarding

Credit: Aadi Shankar. Instructions: Aadi Shankar.

## Purpose

Connect Gemini CLI to a private Telegram bot using cc-connect.

Repository:
https://github.com/1243353366/nemesiis-artex-research

Published reference:
https://1243353366.github.io/nemesiis-artex-research/

Bridge:
https://github.com/chenhg5/cc-connect

This setup runs Gemini locally. GitHub Pages is a published reference,
not a writable workspace.

## 1. Install prerequisites

Install Node.js and npm if not already installed.

Install Gemini CLI:

    npm install -g @google/gemini-cli

Install cc-connect:

    npm install -g cc-connect

Verify the package publisher and pin a known release where possible;
review release notes before upgrading. Do not install with unnecessary
administrator privileges.

Verify:

    gemini --version
    cc-connect --version

Authenticate Gemini interactively:

    gemini

Complete the Google authentication process before proceeding.

## 2. Clone the repository

Choose a local working directory.

    git clone https://github.com/1243353366/nemesiis-artex-research.git
    cd nemesiis-artex-research

Create a dedicated branch:

    git switch -c gemini/initial-review

Verify the current branch and working tree before starting Gemini.

## 3. Get your Telegram user ID first

Obtain your numeric Telegram user ID before starting cc-connect
(for example, via @userinfobot). With a placeholder allow_from,
the bot will block your messages, so /whoami cannot bootstrap
authorization. Plug the numeric ID into allow_from first, then
start cc-connect.

## 4. Create the cc-connect configuration

Create:

    ~/.cc-connect/config.toml

Use the following configuration as a starting point:

    language = "en"

    [log]
    level = "info"

    [[projects]]
    name = "nemesiis-artex-research"
    disabled_commands = ["shell", "restart", "upgrade", "cron"]

    [projects.agent]
    type = "gemini"

    [projects.agent.options]
    work_dir = "/ABSOLUTE/PATH/TO/nemesiis-artex-research"
    mode = "plan"
    cmd = "gemini"

    [[projects.platforms]]
    type = "telegram"

    [projects.platforms.options]
    token = "${TELEGRAM_BOT_TOKEN}"
    allow_from = "REPLACE_WITH_YOUR_NUMERIC_TELEGRAM_USER_ID"

Replace the work_dir with the actual absolute path.

Do not use "*" for allow_from.

Do not put admin_from under platform options.
This initial configuration intentionally omits admin_from, leaving
privileged commands blocked by default. Never set admin_from to "*".

Because admin_from is omitted, privileged slash commands such as
/config reload may stay blocked. Restarting the cc-connect process
after editing config.toml is the reliable way to apply changes.

Verify environment-variable substitution against your installed
cc-connect version (cc-connect config example) before relying on it.

## 5. Configure Telegram

1. Open Telegram.
2. Contact @BotFather.
3. Create a private bot.
4. Store its token in a local environment variable.
5. Never paste the token into GitHub, GEMINI.md, or a committed config file.
6. Restrict config-file permissions; rotate the token if exposed.

Example environment-variable setup:

    export TELEGRAM_BOT_TOKEN="YOUR_PRIVATE_BOT_TOKEN"

Start cc-connect:

    cc-connect -config ~/.cc-connect/config.toml

The cc-connect web command opens the configuration interface only;
it does not start the bridge daemon.

## 6. Initial onboarding sequence

Start in plan mode. Never use YOLO mode for this repository.

Ask Gemini to:

1. Read GEMINI.md.
2. Read README.md.
3. Read PROVENANCE_SPEC.md.
4. Read AI_ON_AI_DEFENSE.md.
5. Inspect the repository tree.
6. Identify the current branch and working-tree state.
7. Produce a repository architecture summary.
8. Identify outstanding code-review findings.
9. Produce a prioritized remediation plan.

Do not authorize code changes during the first review.

## 7. Review-first development

After the initial review:

- Work on a dedicated topic branch.
- Make small, independently reviewable changes.
- Preserve existing behavior unless a change is justified.
- Add or update offline tests.
- Inspect the full diff.
- Report regressions and uncertainty.
- Request approval before commits, pushes, or pull requests.

Do not modify main, GitHub Actions workflows, Pages configuration,
or repository settings without explicit approval.

## 8. Security and isolation

cc-connect is a messaging bridge, not an operating-system sandbox.
Command restrictions are not filesystem isolation, and disabling
bridge commands does not disable Gemini's own tools.

Three separate boundaries:
- Telegram authorization controls who can talk to the agent.
- Gemini permissions control what the agent can do.
- OS isolation controls what damage the agent can cause if the
  first two layers fail.

The Gemini process runs with the permissions of its operating-system user.
Use a dedicated local account or isolated environment, enable and verify
Gemini sandboxing where compatible, and inspect .gemini settings, MCP
servers, hooks, and extensions before granting trust. Keep GitHub
credentials and SSH keys outside the agent's accessible workspace.
Keep cc-connect and Gemini logs private.

Keep honeypot-tarpit/ and offline/ local-only.
Never start listeners or services from those directories.

## 9. Troubleshooting

Check:

    gemini --version
    cc-connect --version

Confirm Gemini authentication works interactively.
Check that work_dir exists and is absolute.
Check that the Telegram bot token is available to the cc-connect process.
Check that allow_from contains your numeric user ID.
Use the installed version's configuration example as the authority
for configuration options.
