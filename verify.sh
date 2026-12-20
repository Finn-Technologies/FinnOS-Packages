#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export LC_ALL=C
fingerprint=BEFD1EFBB48A1952F20992477B27BB360BD76CA3
keydir=$(mktemp -d)
export GNUPGHOME=$keydir
trap 'gpgconf --kill all 2>/dev/null || :; rm -rf -- "$keydir"' EXIT
gpg --batch --import finnos.asc
gpg --batch --export "$fingerprint" >"$keydir/channel.gpg"
test -s "$keydir/channel.gpg"
cmp "$keydir/channel.gpg" packages/finnos-packages-keyring/finnos-packages.gpg
for architecture in x86_64 aarch64; do
    dir=finnos/os/$architecture
    for kind in db files; do
        cmp "$dir/finnos.$kind" "$dir/finnos.$kind.tar.zst"
        cmp "$dir/finnos.$kind.sig" "$dir/finnos.$kind.tar.zst.sig"
    done
    for file in "$dir"/finnos.db "$dir"/finnos.files "$dir"/*.pkg.tar.zst; do
        gpgv --keyring "$keydir/channel.gpg" "$file.sig" "$file"
    done
    for package in finnos-editorial finnos-accessibility finnos-packages-keyring; do
        desc="$(bsdtar -xOf "$dir/finnos.db" "$package-[0-9]*/desc")"
        filename="$(awk '/^%FILENAME%$/ {getline; print}' <<<"$desc")"
        checksum="$(awk '/^%SHA256SUM%$/ {getline; print}' <<<"$desc")"
        [[ "$filename" == "$package-"*"-any.pkg.tar.zst" && "$filename" != */* ]]
        [[ "$checksum" =~ ^[[:xdigit:]]{64}$ ]]
        printf '%s  %s\n' "$checksum" "$dir/$filename" | sha256sum -c -
    done
done
