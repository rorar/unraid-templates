# Security

## Report a security problem

Please do not open a public issue. [Report it privately](https://github.com/rorar/unraid-templates/security/advisories/new) on GitHub. Only the maintainer and you can see the report.

Please include:

- the file or page, and what is wrong with it
- what an attacker can do with it, and what they need for that
- the steps to reproduce it, if you have them

One person maintains this project, so there is no guaranteed response time.

## What belongs here

- **Templates:** Unraid runs the containers with the settings in `templates/`, for example images, paths, privileges and extra parameters
- **Scripts:** the container of `immich-machine-learning-rocm` downloads `scripts/start-rocm-older-amd.sh` and runs it
- **GitHub Actions** in `.github/workflows/`

For problems in the applications themselves, contact their projects, for example [Immich](https://github.com/immich-app/immich/security) or [Unraid](https://unraid.net/security). The Immich guide has [its own page](https://github.com/rorar/immich-unraid-manual/security).

## Supported version

Only the current version on `main` gets fixes.

## If you published a password by accident

Did you post a password or an API key in an issue? Change it at once. Deleting the text is not enough, because others can have a copy.
