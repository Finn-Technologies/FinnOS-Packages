#!/usr/bin/env python3
"""Print a candidate FinnOS pacman configuration without writing system files."""

import argparse
from pathlib import Path
import re
import sys


SERVER = "https://raw.githubusercontent.com/Finn-Technologies/FinnOS-Packages/main/$repo/os/$arch"
PLACEHOLDER = "https://repo.finnos.org/$repo/os/$arch"
CHANNEL = f"[finnos]\nSigLevel = Required TrustedOnly\nServer = {SERVER}\n"
GUIDES = ("NoExtract = !usr/share/doc/finnos-editorial/USAGE.md "
          "!usr/share/doc/finnos-accessibility/USAGE.md")


def configure(text):
    lines = text.splitlines()
    headers = []
    for index, line in enumerate(lines):
        value = line.partition("#")[0].strip()
        if value.startswith("["):
            if not re.fullmatch(r"\[[^]\s]+\]", value):
                raise ValueError("check section headers manually")
            headers.append((value[1:-1], index))
    names = [name for name, _ in headers]
    if not names or names[0] != "options" or not {"core", "extra"} <= set(names):
        raise ValueError("expected [options], [core] and [extra] in the FinnOS configuration")
    if len(names) != len(set(names)):
        raise ValueError("duplicate repository or options section")
    sections = dict(headers)
    if "finnos" in sections:
        start = sections["finnos"]
        end = next((i for _, i in headers if i > start), len(lines))
        fields = {}
        for i in range(start + 1, end):
            setting = lines[i].partition("#")[0].strip()
            if not setting:
                continue
            key, _, value = setting.partition("=")
            name = key.strip()
            if name in fields or name not in ("SigLevel", "Server"):
                raise ValueError("preserve the custom [finnos] configuration and review it manually")
            fields[name] = (i, value.strip())
        if (set(fields) != {"SigLevel", "Server"} or
                fields["Server"][1] not in (SERVER, PLACEHOLDER) or
                fields["SigLevel"][1] not in ("Required", "Required TrustedOnly")):
            raise ValueError("review the existing [finnos] server and signature policy manually")
        lines[fields["Server"][0]] = "Server = " + SERVER
        lines[fields["SigLevel"][0]] = "SigLevel = Required TrustedOnly"
    else:
        lines.insert(sections["core"], CHANNEL)

    # The stock ISO excludes GTK 4, which Pika Backup needs. Leave the
    # exclusions for desktop environments and unrelated packages intact.
    first_repo = headers[1][1]
    for i in range(sections["options"] + 1, first_repo):
        option, sep, comment = lines[i].partition("#")
        key, _, value = option.partition("=")
        if key.strip() != "IgnorePkg" or "gtk4" not in value.split():
            continue
        kept = [word for word in value.split() if word != "gtk4"]
        line = key + "= " + " ".join(kept) if kept else ""
        lines[i] = (line + " " + sep + comment).strip()
    if GUIDES not in lines[:first_repo]:
        last = max((i for i in range(first_repo)
                    if re.match(r"\s*NoExtract\s*=", lines[i])), default=sections["options"])
        lines.insert(last + 1, GUIDES)
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("config", nargs="?", type=Path, default=Path("/etc/pacman.conf"))
    args = parser.parse_args()
    try:
        sys.stdout.write(configure(args.config.read_text(encoding="utf-8")))
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
