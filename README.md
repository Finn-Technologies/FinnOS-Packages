# FinnOS Packages

An opt-in pacman repository for FinnOS on x86_64 and aarch64. The signed packages select software from the configured distribution repositories, provide setup notes and install a screen reader launcher. They leave the OS release channel unchanged.

| Package | Installed software |
| --- | --- |
| [finnos-editorial](packages/finnos-editorial/USAGE.md) | Pika Backup, KeePassXC, GNOME Keyring, Xwayland, SMB and NFS clients |
| [finnos-accessibility](packages/finnos-accessibility/USAGE.md) | Orca, Speech Dispatcher, eSpeak NG and the Screen Reader launcher |
| [finnos-packages-keyring](packages/finnos-packages-keyring/PKGBUILD) | Public certificate, trust record and mirror list for this channel |

## Verify the signing key

The primary fingerprint is `BEFD1EFBB48A1952F20992477B27BB360BD76CA3`. Confirm this value independently with the administrator before adding trust. A trusted pacman key can sign any package on the machine. Stop if the fingerprint differs.

Run the following commands in Bash on an up-to-date FinnOS system. They download the public certificate to a temporary directory, select the specified fingerprint and add only that certificate to pacman's keyring.

```bash
(
  set -euo pipefail
  expected=BEFD1EFBB48A1952F20992477B27BB360BD76CA3
  temp=$(mktemp -d)
  trap 'rm -rf -- "$temp"' EXIT
  curl --fail --location --proto '=https' --proto-redir '=https' \
    https://raw.githubusercontent.com/Finn-Technologies/FinnOS-Packages/main/finnos.asc \
    -o "$temp/key.asc"
  gpg --homedir "$temp" --batch --import "$temp/key.asc"
  gpg --homedir "$temp" --batch --export "$expected" >"$temp/channel.gpg"
  test -s "$temp/channel.gpg"
  gpg --homedir "$temp" --show-keys --fingerprint "$temp/channel.gpg"
  sudo pacman-key --add "$temp/channel.gpg"
  sudo pacman-key --lsign-key "$expected"
)
```

## Configure pacman

Keep a backup of `/etc/pacman.conf`. The standard FinnOS installer excludes GTK 4 and installed documentation. Pika Backup needs GTK 4. In the `[options]` section, remove just `gtk4` from `IgnorePkg`. Keep all other package exclusions. To install both German guides, put this line after the last `NoExtract` setting in the same section.

```ini
NoExtract = !usr/share/doc/finnos-editorial/USAGE.md !usr/share/doc/finnos-accessibility/USAGE.md
```

Use one active `[finnos]` section. Replace the disabled placeholder or its server line if present. Leave the base package repositories enabled.

```ini
[finnos]
SigLevel = Required TrustedOnly
Server = https://raw.githubusercontent.com/Finn-Technologies/FinnOS-Packages/main/$repo/os/$arch
```

To preview the edits on a stock system, run the following from a reviewed checkout of this repository as an ordinary user. [configure.py](configure.py) prints a candidate file. It leaves the installed file and signing trust untouched and stops for custom mirrors and signature policies. If you use included configuration files or manage exclusions centrally, review those separately.

```sh
candidate=$(mktemp)
python3 -I configure.py /etc/pacman.conf > "$candidate" &&
    pacman-conf --config "$candidate" --repo finnos &&
    diff -u /etc/pacman.conf "$candidate"
```

A diff exit status of 1 means the files differ. Check that the server, signature policy, GTK 4 and the two guides are the only intended changes. Apply the reviewed edits with `sudoedit /etc/pacman.conf` and remove the temporary file. Inspect the proposed transaction before accepting. Include the package names needed on this workstation.

```sh
sudo pacman -Syu --needed finnos-editorial finnos-accessibility
```

Launch **Pika Backup** and select the backup destination. Keep the archive password separate from the PC and unlock the desktop keyring when prompted. Open **KeePassXC** and create a personal vault. Network shares still need a server, credentials and mount configuration. The X11 server needs a session with Xwayland activation.

Launch **Screen Reader** or run `orca` from a terminal. Use `orca --setup` for preferences. Speech coverage depends on the accessibility information exposed by each application. Some Settings controls currently stay silent on keyboard focus.

If a signature fails, stop the update. Check the clock, signing fingerprint and the repository again after the mirror cache refreshes. Keep signature verification enabled. To stop using this channel, disable its section in `/etc/pacman.conf` and review installed packages and signing trust with the machine administrator.

## Audit a checkout

Run `python3 -B test_configure.py` for the configuration checks. Run `./verify.sh` on FinnOS to verify both indexes, the package signatures and their SHA-256 values against the signed database. Package recipes and the German workstation guides are in [packages](packages). All packages are architecture independent. Each architecture has its own signed package and file databases.
