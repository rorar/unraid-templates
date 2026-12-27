# Contributing

Thank you for helping to improve these templates.

## Report a problem

[Open an issue](https://github.com/rorar/unraid-templates/issues) and include:

- the name of the template
- what you expected, and what happened
- your version of Unraid
- the last lines of the log, for example `docker logs --tail 30 <container-name>`

**Remove passwords, API keys and public addresses before you post a log, a template or a screenshot.**

Did you find a security problem? Please follow [SECURITY.md](SECURITY.md) and do not open an issue.

Questions about the installation of Immich belong in the [Immich guide](https://github.com/rorar/immich-unraid-manual/issues).

## Send a change

Everything reaches `main` through a pull request, including the changes of the maintainer.

1. Fork the repository and create a branch
2. Keep the change small. One topic per pull request is easier to review.
3. Run the checks below
4. Open the pull request. Say what you changed, how you tested it, and what you did not test.

For your first pull request, the automatic checks start after the maintainer allows them.

## Rules

- Follow the template rules in [AGENTS.md](AGENTS.md). They apply to people too.
- Give a reason for `Privileged`, for access to the Docker socket, and for a different image or registry.
- Put icons into `templates/docker_icons/`. Files in other projects can move or change.
- Do not add passwords, API keys, private addresses or names of your own server.

## Check your change

```bash
xmllint --noout templates/*.xml
shellcheck scripts/*.sh   # only if you changed a script
```

`scripts/template_to_docker_run.py` tests a template without Unraid. See [AGENTS.md](AGENTS.md#testing-without-unraid).

## License

Your contribution is published under the license of this repository, [MIT](LICENSE).
