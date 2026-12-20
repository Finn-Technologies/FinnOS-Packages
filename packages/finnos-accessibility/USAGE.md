# Bildschirmleser

Öffne **Bildschirmleser** im Anwendungsmenü oder gib im Terminal `orca` ein. Die Sprachausgabe läuft über Speech Dispatcher und eSpeak NG. Mit `orca --setup` öffnest du die Einstellungen. Melde dich ab, wenn du die Sitzung beendest.

Falls du nichts hörst, prüfe das gewählte Ausgabegerät und die Lautstärke. Teste die Sprachausgabe mit `spd-say -l de "Test der Sprachausgabe"`. Bei einer leeren Modulliste in `spd-say -O` prüfe die Installation von Speech Dispatcher und eSpeak NG.

Welche Elemente angesagt werden, hängt von der Anwendung ab. Einzelne Bedienelemente in den Einstellungen werden beim Wechsel mit der Tabulatortaste noch nicht angesagt. Dieses Paket richtet keine Tastaturfilter und keine Einrastfunktion ein.
