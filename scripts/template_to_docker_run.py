#!/usr/bin/env python3
"""Convert an Unraid template into a "docker run" command, to test it without Unraid.

Usage:
    scripts/template_to_docker_run.py templates/immich-valkey.xml --root /tmp/test --network test

Every host path is placed below --root, so a test never touches real data.
Ports are only published if you name them with --port.
The command is printed, not executed. Pipe it to "bash" to start the container.
"""

import argparse
import shlex
import sys
import xml.etree.ElementTree as ET


def pairs(values: list[str]) -> dict[str, str]:
    return dict(value.split("=", 1) for value in values)


def convert(args: argparse.Namespace) -> list[str]:
    template = ET.parse(args.template).getroot()
    name = args.name or template.findtext("Name")
    variables, ports = pairs(args.env), pairs(args.port)
    command = ["docker", "run", "-d", "--name", args.prefix + name]
    if args.network:
        command += ["--network", args.network, "--network-alias", name]
    command += shlex.split(template.findtext("ExtraParams") or "")
    for config in template.findall("Config"):
        kind, target = config.get("Type"), config.get("Target")
        if not target:  # separator lines in the form
            continue
        # A default such as "SSD|HDD" is a dropdown, and the first entry is selected
        value = config.text or (config.get("Default") or "").split("|")[0]
        if kind == "Variable":
            command += ["-e", f"{target}={variables.pop(target, value)}"]
        elif kind == "Path":
            source = value if value.startswith("/etc/") else args.root.rstrip("/") + value
            command += ["-v", f"{source}:{target}:{config.get('Mode') or 'rw'}"]
        elif kind == "Port" and target in ports:
            command += ["-p", f"127.0.0.1:{ports.pop(target)}:{target}/{config.get('Mode') or 'tcp'}"]
        elif kind == "Device":
            command += ["--device", value]
    unknown = [*variables, *ports]
    if unknown:
        sys.exit(f"Not in {args.template}: {', '.join(unknown)}")
    return command + [template.findtext("Repository"), *shlex.split(template.findtext("PostArgs") or "")]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("template")
    parser.add_argument("--root", required=True, help="folder that replaces / for all host paths")
    parser.add_argument("--network", help="Docker network, the container name becomes an alias in it")
    parser.add_argument("--name", help="container name, if the reader has to change it")
    parser.add_argument("--prefix", default="test-", help="prefix that keeps the container apart (default: test-)")
    parser.add_argument("--env", action="append", default=[], metavar="NAME=VALUE", help="set a variable of the template")
    parser.add_argument("--port", action="append", default=[], metavar="CONTAINER=HOST", help="publish a port on 127.0.0.1")
    args = parser.parse_args()
    if args.root in ("", "/"):
        parser.error("--root must be a test folder, not /")
    print(shlex.join(convert(args)))


if __name__ == "__main__":
    main()
