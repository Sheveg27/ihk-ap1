---
tags:
  - ap1
  - netzwerk
  - dns
  - protokolle
---

## Beschreiben Sie den DNS-Auflösungsprozess, wenn ein Benutzer www.beispiel.de im Browser eingibt. Welche DNS-Server sind beteiligt?

=== "Deutsch"
    1. **Lokaler Check:** Browser prüft **Browser-Cache**, **OS-Cache** und `hosts`-Datei. Bei Fehlschlag sendet er eine **rekursive Anfrage** an den konfigurierten DNS-Resolver.
    2. **Rekursiver Resolver (*ISP-/DNS-Server*):** prüft seinen eigenen Cache; bei Fehlschlag führt er **iterative Abfragen** durch:
       - **Root-Nameserver (`.`):** kennt nicht die IP, verweist aber auf den zuständigen **TLD-Nameserver** für `.de`.
       - **TLD-Nameserver (`.de`, z. B. DENIC):** verweist auf den **autoritativen Nameserver** für `beispiel.de`.
       - **Autoritativer Nameserver (`beispiel.de`):** liefert die zugehörige **IP-Adresse** (*A-Record* für IPv4 / *AAAA-Record* für IPv6) samt **TTL** zurück.
    3. **Antwort & Caching:** Der Resolver speichert den Eintrag für die Dauer der **TTL** im Cache und gibt die IP an den Client zurück; der Browser baut die Verbindung zum Webserver auf.

    **Beteiligte DNS-Server:** Rekursiver Resolver, Root-Nameserver, TLD-Nameserver, Autoritativer Nameserver.

=== "Русский"
    1. **Локальная проверка:** браузер проверяет **кэш браузера**, **кэш ОС** и файл `hosts`. При отсутствии записи он отправляет **рекурсивный запрос** настроенному DNS-резолверу.
    2. **Рекурсивный резолвер (*DNS-сервер провайдера / сети*):** проверяет свой кэш; при отсутствии записи выполняет **итеративные запросы**:
       - **Корневой сервер (*Root-Nameserver*, `.`):** не знает IP, но указывает на нужный **TLD-Nameserver** для зоны `.de`.
       - **TLD-Nameserver (`.de`, напр. DENIC):** указывает на **авторитетный сервер имён** домена `beispiel.de`.
       - **Авторитетный сервер (*Autoritativer Nameserver*, `beispiel.de`):** возвращает **IP-адрес** (*A-Record* для IPv4 / *AAAA-Record* для IPv6) вместе с **TTL**.
    3. **Ответ и кэширование:** резолвер кэширует запись на время **TTL** и передаёт IP клиенту; браузер устанавливает соединение с веб-сервером.

    **Участвующие DNS-серверы:** рекурсивный резолвер, Root-Nameserver, TLD-Nameserver, авторитетный Nameserver.
