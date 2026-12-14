---
tags:
  - ap1
  - netzwerk
  - troubleshooting
  - cli
  - dns
---

## Ein Mitarbeiter klagt über langsames Internet. Beschreiben Sie systematisch, wie Sie das Netzwerkproblem mit Kommandozeilen-Tools diagnostizieren würden.

=== "Deutsch"
    Systematische Prüfung (von lokal nach extern):
    1. `ipconfig /all`: IP-Adresse, Subnetzmaske, Standardgateway und DNS-Server prüfen.
    2. `ping 127.0.0.1`: lokalen TCP/IP-Stack testen.
    3. `ping <Standardgateway>`: LAN-/WLAN-Strecke bis zum Router auf Latenz und Paketverlust prüfen.
    4. `ping 8.8.8.8`: externe IP-Erreichbarkeit, Latenz und Paketverlust ohne DNS testen.
    5. `nslookup google.com`: DNS-Namensauflösung getrennt prüfen.
    6. `tracert 8.8.8.8` (bzw. `pathping 8.8.8.8`): Hop bestimmen, ab dem hohe Latenzen oder Paketverluste auftreten.

=== "Русский"
    Систематическая проверка (от локального к внешнему):
    1. `ipconfig /all`: проверить IP-адрес, маску подсети, основной шлюз и DNS-серверы.
    2. `ping 127.0.0.1`: проверить локальный стек TCP/IP.
    3. `ping <Standardgateway>`: проверить участок LAN/WLAN до маршрутизатора на задержку и потерю пакетов.
    4. `ping 8.8.8.8`: проверить внешнюю IP-доступность, задержку и потерю пакетов без DNS.
    5. `nslookup google.com`: отдельно проверить разрешение DNS-имён.
    6. `tracert 8.8.8.8` (или `pathping 8.8.8.8`): определить узел маршрута (*Hop*), начиная с которого растут задержка или потери пакетов.
