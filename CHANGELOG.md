# Changelog

- 2026-12-03 — Tobias Erlacher: `sanitize()` entfernt den `<div>`-Wrapper von `Cleaner.clean_html()` auch mit neuerem libxml2 (lxml 6), das Text nicht mehr in `<p>` packt; vorher erschien `<div>…</div>` in HTML-Feldern (z. B. sysmon „Bemerkung“) und Text vor dem ersten Tag ging verloren. Ausgabe mit altem lxml unverändert
- 2026-12-03 — Tobias Erlacher: `Argon2Field` hasht standardmäßig mit festen Parametern (argon2-cffi-Defaults vor 21.2: t=2, m=102400, p=8, 16-Byte-Hash/Salt, 77 Zeichen); mit argon2-cffi ≥ 21.2 schlug sonst jeder Login fehl (Rehash zu lang für die Spalte)
- 2026-11-24 — Tobias Erlacher: `Argon2Field` merkt sich die Spaltengröße pro Model und Feld (`get_column_size()`), statt sie bei jedem geladenen Datensatz aus `information_schema` abzufragen; his `/service/account`: 1,05 s → 0,05 s. Nach Änderung der Spaltenbreite müssen Dienste neu geladen werden
- 2026-11-24 — Tobias Erlacher: `to_json()` ermittelt Feldfilter und Konverter nur noch einmal pro Model und Filter (`get_serializers()`) statt pro Datensatz; Ausgabe unverändert, sysmon `/checks`: 1,1 s → 0,45 s
- 2026-11-23 — Tobias Erlacher: `MySQLDatabase.execute_sql` nutzt offene Verbindungen weiter; neuer Helfer `connected(*databases)` hält eine Verbindung pro Block/Request offen (immobit-Liste: 2411 → 1 Verbindung zu openimmodb)
- 2026-07-29 — Tobias Erlacher: CHANGELOG eingeführt (Claude-Onboarding)
