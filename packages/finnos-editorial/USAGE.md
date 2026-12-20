# Sicherungen und Passwörter

## Eine Sicherung anlegen

1. Melde dich mit deinem persönlichen Konto an und verbinde ein eigenes Sicherungslaufwerk. Ein anderer Ordner auf derselben Festplatte schützt bei einem Defekt dieser Festplatte nicht.
2. Öffne **Pika Datensicherung** und wähle **Sicherung einrichten → Ein neues Sicherungsdepot anlegen → Ort auf der Festplatte**.
3. Wähle einen Ordner auf dem Sicherungslaufwerk. Verwende für jedes Konto ein eigenes Depot.
4. Aktiviere **Verschlüsselung verwenden**. Bewahre das Depotpasswort an einem sicheren, vom Rechner getrennten Ort auf. Entsperre bei Bedarf den persönlichen Schlüsselbund.
5. Prüfe die Auswahl unter **Zu sichernde Dateien** und klicke auf **Jetzt sichern**. Warte auf die Erfolgsmeldung.
6. Öffne **Archive**, wähle die Sicherung und prüfe eine Kopie der Datei in einem anderen Ordner. Unter **Jetzt überprüfen** kannst du die Daten zusätzlich überprüfen. Wirf das Laufwerk vor dem Abziehen aus.

Wer nach einer neuen Anmeldung den Schlüsselbund noch nicht entsperrt hat, kann das Depotpasswort bei der Abfrage in Pika erneut eingeben. Die Passwörter für den Schlüsselbund und das Sicherungsdepot können verschieden sein.

## Zugangsdaten aufbewahren

Öffne **KeePassXC** und erstelle eine persönliche Datenbank. Verwende ein eigenes langes Passwort und bewahre es getrennt auf. Sichere die KDBX-Datei regelmäßig. Sperre die Datenbank und melde dich vom Rechner ab, bevor jemand anderes ihn benutzt. Speichere das einzige Exemplar des Depotpassworts niemals in einer Datenbank, die nur im gesicherten Depot liegt.

## Gemeinsame Ordner

Die installierten Werkzeuge unterstützen SMB und NFS. Die Administration richtet die Freigaben und Zugriffsrechte ein. In Dateien kannst du bereits verbundene Ordner unter `/mnt` öffnen.
