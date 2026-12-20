# Verify a FinnOS preview installer

Use a spare machine or a virtual disk. Read the release notes for tested configurations and limitations. Back up your files before installing.

1. Download the ISO for your computer, `SHA256SUMS` and `SHA256SUMS.asc` from the **same release**. Keep all three together.
2. Obtain `verify.sh` and `preview-media.asc` from this directory in a trusted checkout. Confirm the preview certificate fingerprint with the project administrator over a separate channel. It must be `24622D640FD89F29C52468067CC7992FF6F7CCE9`. Inspect the script before running it.
3. From the download directory, use Bash and GnuPG with `gpgv`. Run one matching command below. Continue only if the script exits successfully and prints the selected image name with `OK`. A missing file, a different key, an invalid signature or a checksum mismatch means you should stop.

| Computer | Command |
| --- | --- |
| Intel or AMD 64-bit PC | `bash /path/to/FinnOS-Packages/media/verify.sh finnos.iso` |
| ARM64 virtual machine | `bash /path/to/FinnOS-Packages/media/verify.sh finnos-aarch64.iso` |

The script uses a temporary keyring. The preview key signs the checksum list only. It grants no package, automatic update or Secure Boot trust. Successful verification confirms the downloaded bytes match the signed manifest. Check the release date and build revision separately.

## Installationsmedium prüfen

Verwende für den Test einen Ersatzrechner oder eine virtuelle Festplatte. Lies zuerst die Hinweise zur jeweiligen Version. Sichere deine Daten vor der Installation.

1. Lade das passende ISO-Abbild, `SHA256SUMS` und `SHA256SUMS.asc` aus **derselben Version** in ein gemeinsames Verzeichnis.
2. Verwende `verify.sh` und `preview-media.asc` aus einer vertrauenswürdigen Kopie dieses Verzeichnisses. Gleiche den Fingerabdruck über einen zweiten Kanal mit der Projektleitung ab. Er muss `24622D640FD89F29C52468067CC7992FF6F7CCE9` lauten. Prüfe das Skript vor dem Start.
3. Führe im Downloadverzeichnis den passenden Befehl aus der Tabelle aus. Du brauchst Bash und GnuPG mit `gpgv`. Fahre nur fort, wenn das Skript erfolgreich endet und neben dem Dateinamen `OK` steht. Brich bei einem Fehler ab.

Das Skript nutzt einen temporären Schlüsselbund. Der Schlüssel dient nur zur Prüfung der Prüfsummenliste. Überprüfe das Datum und den Quellstand der Version zusätzlich.
