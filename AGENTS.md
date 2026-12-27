# AGENTS.md

Unraid Community Applications Docker templates for self-hosted apps.

## Layout

- `templates/<app>.xml` — one Unraid container template per file
- `templates/docker_icons/` — local template icons
- `README.md` — one section per app with template table, setup notes, and links
- `ca_profile.xml` — Community Applications profile text
- `scripts/template_to_docker_run.py` — helper to test a template without Unraid
- `scripts/start-rocm-older-amd.sh` — runs inside the container of `immich-machine-learning-rocm`. Installed containers download it from `main`, so do not move or rename it.
- `.env` — local environment values (gitignored, never commit or push)
- `.env.example` — documented template for `.env` with placeholders and comments

## Local environment

- Local values live in `.env` (gitignored — never commit or push it). `.env.example` documents all variables with placeholders and comments.
- On a fresh clone where `.env` is missing, ask the user to initialise it from `.env.example` (`cp .env.example .env`) and fill in their local values.
- Variables: `GITHUB_USER`, `GITHUB_REPO`, `GITHUB_REPO_URL`, `GITHUB_BRANCH`, `UNRAID_HOST`, `UNRAID_IP`, `UNRAID_TAILSCALE_IP`, `UNRAID_URL`, `UNRAID_SSH`, `UNRAID_TEMPLATES_DIR`.
- Load before running commands: `set -a; source .env; set +a`

## Template rules

- Root element: `<Container version="2">`
- `<Name>` matches the filename (lowercase, e.g. `fakearr` → `templates/fakearr.xml`)
- Use explicit closing tags everywhere, e.g. `<WebUI></WebUI>` and `<Config ...></Config>` — never self-closing `/>`
- `<TemplateURL>` and `<Icon>` point to `https://raw.githubusercontent.com/$GITHUB_USER/$GITHUB_REPO/$GITHUB_BRANCH/...`
- Put local icons in `templates/docker_icons/`
- Escape XML special characters (`&lt;`, `&gt;`, `&amp;`)
- Required settings use `Display="always"`, optional/advanced settings use `Display="advanced"`
- Secrets use `Mask="true"`
- If needed, use user `99:100` (`nobody:users`): add `--user 99:100` to `<ExtraParams>` (see `immich-power-tools.xml`, `logseq-selfhost-sync.xml`) or set `PUID=99` / `PGID=100` env vars where supported (see `photomigrator.xml`, `wger-*.xml`)
- When adding an app, also add its README section and mention it in `ca_profile.xml`
- Do not commit cloned upstream application source into this repo

## Validate

```bash
xmllint --noout templates/*.xml
shellcheck scripts/*.sh
```

CI (`.github/workflows/lint.yml`) runs the same checks. GitHub Actions use a commit hash, with the version as a comment. Dependabot opens pull requests for new versions.

## Testing without Unraid

`scripts/template_to_docker_run.py` converts a template into a `docker run` command. It places all host paths below a test folder, and it only prints the command:

```bash
docker network create test
scripts/template_to_docker_run.py templates/immich-valkey.xml --root /tmp/test --network test | bash
docker ps --filter name=test-   # the container must become "healthy"
```

Run it with `--help` for ports, variables and names. The helpers that test an Immich upgrade and the video codecs of a GPU are in the guide repository: https://github.com/rorar/immich-unraid-manual/blob/main/scripts/README.md

## Testing on Unraid

Copy the template to `$UNRAID_TEMPLATES_DIR/my-<app>.xml` on the server via `$UNRAID_SSH` (default path: `/boot/config/plugins/dockerMan/templates-user/my-<app>.xml`).  
Check for blocked ports on the server; if a port is blocked, recommend a free port to the user.  
If secrets like login credentials are needed, ask the user to manually install the service via Docker → Add Container (prompt the user the URL: $UNRAID_URL/Docker/AddContainer).

## VPN services

- After setup, ask the user via the question dialog whether to put the Docker service behind a VPN service, using **Network Type → Container → `<VPN-Service>`** (e.g. `GluetunVPN`).
- Never set the VPN container network in the published template XML – just locally.

If a service needs to communicate with or be reachable from containers routed through a VPN container (e.g. `GluetunVPN`):

- Inspect the VPN service template XML on Unraid (e.g. `$UNRAID_TEMPLATES_DIR/my-GluetunVPN.xml`).
- Ask the user via the question dialog (`AskUserQuestions` / `question`) whether to add the needed exception rule to the VPN service XML file:
  - a published port mapping (`<Config ... Type="Port" ...>`) when a container shares the VPN network stack
  - `FIREWALL_INPUT_PORTS` / `FIREWALL_VPN_INPUT_PORTS` for firewall-allowed ports
  - `FIREWALL_OUTBOUND_SUBNETS` when VPN-routed containers must reach LAN or Docker bridge subnets
- Also ask whether the VPN service should be restarted with the new exception rule. Note that port/env changes require recreating the container in Unraid (apply the updated template), not just a plain restart.
- Do not modify or restart the VPN service without the user's confirmation.

## GitHub environment

- Values come from `.env` (`GITHUB_USER`, `GITHUB_REPO`, `GITHUB_REPO_URL`, `GITHUB_BRANCH`)
- `gh` CLI is available and authenticated as `$GITHUB_USER`
- Repository: `$GITHUB_USER/$GITHUB_REPO` (remote `origin` = `$GITHUB_REPO_URL`), default branch `$GITHUB_BRANCH`
- GitHub Actions:
  - `.github/workflows/lint.yml` — runs `xmllint` on `templates/*.xml` for every pull request and for pushes that touch templates
  - `.github/workflows/update-template.yml` — updates a template's `<Repository>` and `<Date>` via `workflow_dispatch` or `repository_dispatch` (`docker-image-published`), then opens a PR
- `TemplateURL`, `Icon`, and `ca_profile.xml` URLs rely on raw files from `https://raw.githubusercontent.com/$GITHUB_USER/$GITHUB_REPO/$GITHUB_BRANCH/...` — changes are only live after pushing to `$GITHUB_BRANCH`
- Unraid Community Applications consumes `ca_profile.xml` and the templates on `$GITHUB_BRANCH`

## Commits

- `main` is protected. Use a branch and a pull request. No approval is needed, but the check `validate` must be green.
- A merge reaches all users at once, because Unraid loads the templates from `main`
- Conventional style: `feat: add <app> template`, `fix(<app>): ...`
