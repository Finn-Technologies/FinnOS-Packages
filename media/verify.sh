#!/bin/bash
# Run from a download directory with the selected ISO and both manifest files.
set -euo pipefail
export LC_ALL=C
if [[ $# != 1 || ( "$1" != finnos.iso && "$1" != finnos-aarch64.iso ) ]]; then
    echo "Usage: $0 {finnos.iso|finnos-aarch64.iso}" >&2
    exit 2
fi
image=$1
for file in "$image" SHA256SUMS SHA256SUMS.asc; do
    [[ -f $file ]] || { echo "Missing $file" >&2; exit 1; }
done
expected=24622D640FD89F29C52468067CC7992FF6F7CCE9
key=$(cd "$(dirname "$0")" && pwd)/preview-media.asc
umask 077
temp=$(mktemp -d)
export GNUPGHOME=$temp
trap 'gpgconf --kill all 2>/dev/null || :; rm -rf -- "$temp"' EXIT
gpg --batch --import "$key"
gpg --batch --export "$expected" >"$temp/preview.gpg"
[[ -s "$temp/preview.gpg" ]] || { echo "Wrong media certificate" >&2; exit 1; }
# Parse exactly the same bytes gpgv authenticated.
cp SHA256SUMS "$temp/manifest"
gpgv --keyring "$temp/preview.gpg" SHA256SUMS.asc "$temp/manifest"
digest=$(awk -v name="$image" '$2 == name && NF == 2 {print $1; count++}
    END {if (count != 1) exit 1}' "$temp/manifest") ||
    { echo "Missing or ambiguous entry for $image" >&2; exit 1; }
[[ $digest =~ ^[0-9a-f]{64}$ ]] || { echo "Invalid digest" >&2; exit 1; }
if command -v sha256sum >/dev/null; then
    printf '%s  %s\n' "$digest" "$image" | sha256sum -c -
else
    printf '%s  %s\n' "$digest" "$image" | shasum -a 256 -c -
fi
