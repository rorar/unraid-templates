# Unraid Docker Templates

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Unraid Community Applications](https://img.shields.io/badge/Unraid-Community%20Apps-blue.svg)](https://ca.unraid.net)
[![GitHub repo size](https://img.shields.io/github/repo-size/rorar/unraid-templates)](https://github.com/rorar/unraid-templates)
[![Contributors](https://img.shields.io/github/contributors/rorar/unraid-templates)](https://github.com/rorar/unraid-templates/graphs/contributors)
[![Last commit](https://img.shields.io/github/last-commit/rorar/unraid-templates/main)](https://github.com/rorar/unraid-templates/commits/main)

Docker container templates for [Unraid Community Applications](https://ca.unraid.net).

## Templates

### Immich (Photo & Video Management)

[![GitHub stars](https://img.shields.io/github/stars/immich-app/immich?style=flat)](https://github.com/immich-app/immich/stargazers)
[![Docker Pulls](https://img.shields.io/docker/pulls/altran1502/immich-server)](https://hub.docker.com/r/altran1502/immich-server)

**Immich** - High-performance self-hosted photo and video management with ML-powered search, face recognition, and automatic organization.

| Template | Description |
|----------|-------------|
| `immich-server.xml` | Main server (CPU-only) |
| `immich-server-qsv-vaapi.xml` | Server with Intel QSV / AMD VAAPI transcoding |
| `immich-server-nvenc.xml` | Server with NVIDIA NVENC transcoding |
| `immich-machine-learning.xml` | Machine learning service (CPU) |
| `immich-machine-learning-cuda.xml` | ML with NVIDIA CUDA |
| `immich-machine-learning-rocm.xml` | ML with AMD ROCm (RDNA 2 or newer, older cards with the switch `ROCM_OLDER_CARD`) |
| `immich-machine-learning-openvino.xml` | ML with Intel OpenVINO |
| `immich-postgres-official.xml` | Official Immich PostgreSQL 19 image (recommended) |
| `immich-vectorchord-db.xml` | Deprecated: PostgreSQL 18 with VectorChord, for existing installations |
| `immich-valkey.xml` | Valkey (Redis-compatible) cache |
| `immich-power-tools.xml` | Advanced library management UI |

#### Setup Notes

> **New to Immich on Unraid?** Check out the **[Immich Unraid Manual](https://rorar.github.io/immich-unraid-manual/)** -- a complete step-by-step guide covering installation, GPU transcoding, storage layout, and troubleshooting. ([Source](https://github.com/rorar/immich-unraid-manual))

1. All Immich containers must be on the same Docker network (`immich_internal`)
2. Storage is split: HDD (Array) for uploads/backups, SSD (Cache) for thumbnails/encoded video
3. Create two Unraid shares before deploying: `immich` (Array) and `immich-gen` (Cache)

#### Documentation

- **[Immich Unraid Manual](https://rorar.github.io/immich-unraid-manual/)** -- Complete Unraid setup guide
- [Official Docs](https://docs.immich.app)
- [GitHub Repository](https://github.com/immich-app/immich)

---

### Vibe Kanban

[![Docker Image Size](https://img.shields.io/docker/image-size/rorar/vibe-kanban-docker/latest)](https://github.com/rorar/vibe-kanban-docker)
[![Docker Pulls](https://img.shields.io/docker/pulls/rorar/vibe-kanban-docker)](https://github.com/rorar/vibe-kanban-docker)
[![GitHub stars](https://img.shields.io/github/stars/rorar/vibe-kanban-docker?style=flat)](https://github.com/rorar/vibe-kanban-docker/stargazers)

**Vibe Kanban** - AI-first software development project management tool by [BloopAI](https://github.com/BloopAI/vibe-kanban).

| Template | Description |
|----------|-------------|
| `vibe-kanban.xml` | Main container with AI-powered project management |
| `vibe-kanban-cloud.xml` | Cloud edition with Docker-in-Docker (Postgres, ElectricSQL, Caddy) |

#### Setup Notes

1. `vibe-kanban.xml` runs on port **8085** by default
2. `vibe-kanban-cloud.xml` requires **Privileged mode** for its internal Docker daemon

#### Documentation

- [Official Docs](https://vibekanban.com/docs)
- [Self-Hosting Guide](https://vibekanban.com/docs/self-hosting/deploy-docker)
- [Docker Repository](https://github.com/rorar/vibe-kanban-docker)

---

### Hermes Agent

[![License](https://img.shields.io/github/license/NousResearch/hermes-agent)](https://github.com/NousResearch/hermes-agent/blob/main/LICENSE)
[![GitHub stars](https://img.shields.io/github/stars/NousResearch/hermes-agent?style=flat)](https://github.com/NousResearch/hermes-agent/stargazers)

**Hermes Agent** - A self-improving AI agent built by [Nous Research](https://nousresearch.com) with 40+ tools and multi-platform messaging.

| Template | Description |
|----------|-------------|
| `hermes-agent.xml` | Main container with messaging gateway, web dashboard, and all platform integrations |

#### Supported Platforms

Matrix (E2EE), Telegram, Discord, Slack, WhatsApp, Email (IMAP/SMTP), Signal, SMS (Twilio), Home Assistant, Mattermost, and more.

#### Documentation

- [Official Docs](https://hermes-agent.nousresearch.com/docs/)
- [GitHub Repository](https://github.com/NousResearch/hermes-agent)

---

### PhotoMigrator

[![License: GPL-3.0](https://img.shields.io/badge/License-GPL--3.0-blue.svg)](https://www.gnu.org/licenses/gpl-3.0)
[![GitHub stars](https://img.shields.io/github/stars/jaimetur/PhotoMigrator?style=flat)](https://github.com/jaimetur/PhotoMigrator/stargazers)
[![Docker Pulls](https://img.shields.io/docker/pulls/jaimetur/photomigrator)](https://hub.docker.com/r/jaimetur/photomigrator)

**PhotoMigrator** - Migrate between photo services (Google Photos, Synology, Immich, NextCloud, Google Takeout) by [Jaime Tur](https://github.com/jaimetur).

| Template | Description |
|----------|-------------|
| `photomigrator.xml` | Main container with web UI for photo service migration |

#### Documentation

- [GitHub Repository](https://github.com/jaimetur/PhotoMigrator)

---

### FakeArr

[![License: CC BY-NC 4.0](https://img.shields.io/badge/License-CC%20BY--NC%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc/4.0/)
[![GitHub stars](https://img.shields.io/github/stars/elfhosted/fakearr?style=flat)](https://github.com/elfhosted/fakearr/stargazers)

**FakeArr** - Newznab indexer API that returns "fake" NZBs resolved through an EasyNews Stremio addon (EasyNews+ or EasyNews++), designed for Debridav, Radarr, Sonarr, and Prowlarr by [ElfHosted](https://elfhosted.com).

| Template | Description |
|----------|-------------|
| `fakearr.xml` | Newznab indexer API for EasyNews+ (Sleeyax) and EasyNews++ (panteLx) |

#### Setup Notes

1. FakeArr has no web UI; add `http://<unraid-ip>:5001/api` in Prowlarr as a Newznab indexer (the API key can be any value, e.g. `fakearr`)
2. Choose `EASYNEWS_VERSION` (`plus` or `plusplus`), set `EASYNEWS_ADDON_URL` (for EasyNews++ use `https://en.pantelx.com` without a trailing slash), and enter your EasyNews credentials
3. `FAKEARR_BASE_URL` must be reachable from your *arr containers (for generated NZB downloads): use `http://fakearr:5001` on a shared custom Docker network, or `http://<unraid-ip>:5001` otherwise

#### Documentation

- [GitHub Repository](https://github.com/elfhosted/fakearr)
- [Container Image](https://github.com/rorar/fakearr-docker) (unofficial, daily builds with current security patches)

---

### Easynews Indexer

[![GitHub stars](https://img.shields.io/github/stars/Lystad93/Easynews_as_indexer_x?style=flat)](https://github.com/Lystad93/Easynews_as_indexer_x/stargazers)

**Easynews Indexer** - Turns the Easynews web search into a Newznab indexer with real NZB files, for Prowlarr, Sonarr and Radarr with SABnzbd or NZBGet. By [Lystad93](https://github.com/Lystad93/Easynews_as_indexer_x), a fork of [Sanket9225/Easynews_as_indexer](https://github.com/Sanket9225/Easynews_as_indexer).

| Template | Description |
|----------|-------------|
| `easynews-indexer.xml` | Newznab indexer for an Easynews account (video only) |

> Do you use SABnzbd or NZBGet? Take this template. [FakeArr](#fakearr) returns placeholder NZB files that only DebriDav can use.

#### Setup Notes

1. Enter your Easynews login and choose your own `NEWZNAB_APIKEY` (letters and digits only). There is no web UI.
2. In Prowlarr, add the indexer **Generic Newznab** with the URL `http://<unraid-ip>:8081` and your key. Show the advanced settings and enter `&strict=0` in **Additional Parameters**. Without it, episode and season searches in Sonarr miss many releases and sometimes find nothing.
3. The test button in Prowlarr is green even with a wrong Easynews login. Search for a title to check the login, or look for `Startup login succeeded` in the container log.
4. If Prowlarr runs inside the network of a VPN container, set **Network Type** to **Container** here too, select the same VPN container, and use `http://localhost:8081`.
5. Do you use [UmlautAdaptarr](https://github.com/PCJones/UmlautAdaptarr) as an indexer proxy in Prowlarr? Do not give this indexer its tag. UmlautAdaptarr drops the port and always uses HTTPS, so it cannot reach a local indexer.

#### Limits

- There is no RSS feed. Sonarr and Radarr find a release when you add a title or start a search, but they do not pick up new episodes on their own. Use a regular Usenet indexer for that, and this one as an addition.
- NZB files from Easynews usually contain no PAR2 repair data. If a file comes from a larger archive, the first RAR part can be missing. Such a download fails, and Sonarr or Radarr tries the next release.

#### Documentation

- [GitHub Repository](https://github.com/Lystad93/Easynews_as_indexer_x) (the fork that this template uses)
- [Original project](https://github.com/Sanket9225/Easynews_as_indexer) by Sanket9225
- [All settings](https://github.com/Lystad93/Easynews_as_indexer_x/blob/main/.env.example)

---

### WGER (Fitness Tracker)

[![License: AGPL-3.0](https://img.shields.io/badge/License-AGPL--3.0-green.svg)](https://www.gnu.org/licenses/agpl-3.0)
[![GitHub stars](https://img.shields.io/github/stars/wger-project/wger?style=flat)](https://github.com/wger-project/wger/stargazers)

**WGER** - Self-hosted fitness tracker, workout logger and nutrition calculator.

| Template | Description |
|----------|-------------|
| `wger-server.xml` | Main WGER application server |
| `wger-db.xml` | PostgreSQL database |
| `wger-redis.xml` | Redis cache and Celery broker |
| `wger-nginx.xml` | Nginx reverse proxy |
| `wger-celery-worker.xml` | Celery background worker |
| `wger-celery-beat.xml` | Celery beat scheduler |
| `wger-celery-flower.xml` | Celery monitoring UI |

#### Setup Notes

1. All containers must be on the same Docker network (`wger_network`)
2. Change the dummy `SECRET_KEY` and `SIGNING_KEY` in all containers before use

#### Documentation

- [Official Website](https://wger.de)
- [GitHub Repository](https://github.com/wger-project/wger)

---

## Installation

### Via Community Applications

1. Go to **Apps** in your Unraid WebUI
2. Search for the app name
3. Click **Install**

### Manual Repository

Add this repository manually:
- **Settings -> Docker -> Template Repositories**
- Add: `https://raw.githubusercontent.com/rorar/unraid-templates/main/templates`

---

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security problems privately, as described in [SECURITY.md](SECURITY.md).

---

## License

MIT License -- See individual container images for their respective licenses.
