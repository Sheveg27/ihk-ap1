---
tags:
  - ap1
  - netzwerk
  - it-sicherheit
  - firewall
---

## Erklären Sie den Unterschied zwischen einer Paketfilter-Firewall, einer Stateful-Inspection-Firewall und einer Application-Layer-Firewall.

=== "Deutsch"
    - **Paketfilter-Firewall (stateless, OSI-Schicht 3/4):** prüft jedes Paket isoliert anhand von Header-Daten (Quell-/Ziel-IP, Protokoll, TCP-/UDP-Port) gegen statische Regeln, ohne Verbindungszustand zu kennen.
    - **Stateful-Inspection-Firewall (OSI-Schicht 3/4):** führt zusätzlich eine Zustandstabelle (*State Table*) aktiver Verbindungen (z. B. TCP-Handshake) und lässt Antwortpakete nur für gültige bestehende Sitzungen passieren.
    - **Application-Layer-Firewall (Proxy / ALG, OSI-Schicht 7):** terminiert die Verbindung als Stellvertreter und prüft neben Header und Zustand auch die Nutzdaten (*Payload*) konkreter Anwendungsprotokolle (z. B. HTTP, DNS, SMTP).

=== "Русский"
    - **Paketfilter-Firewall (stateless, уровни OSI 3/4):** проверяет каждый пакет изолированно по заголовку (IP источника/назначения, протокол, порт TCP/UDP) и статическим правилам без учёта состояния соединения.
    - **Stateful-Inspection-Firewall (уровни OSI 3/4):** дополнительно ведёт таблицу состояний (*State Table*) активных соединений (например, TCP-Handshake) и пропускает ответные пакеты только для действующих сессий.
    - **Application-Layer-Firewall (Proxy / ALG, уровень OSI 7):** терминирует соединение как посредник и проверяет помимо заголовков и состояния полезную нагрузку (*Payload*) прикладных протоколов (например, HTTP, DNS, SMTP).
