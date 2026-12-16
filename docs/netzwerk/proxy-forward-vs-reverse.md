---
tags:
  - ap1
  - netzwerk
  - proxy
  - it-sicherheit
---

## Was ist ein Proxy-Server? Unterscheiden Sie Forward-Proxy und Reverse-Proxy anhand ihrer Funktion und Einsatzzwecke.

=== "Deutsch"
    - **Proxy-Server:** vermittelnder Server (*Stellvertreter*), der Anfragen zwischen Client und Zielserver entgegennimmt, prüft, ggf. zwischenspeichert (**Caching**) und stellvertretend weiterleitet.
    - **Forward-Proxy:** steht **vor den Clients** und vertritt diese nach außen (verbirgt Client-IPs). **Zwecke:** Anonymität, **Zugriffskontrolle/Content-Filterung**, Caching, Protokollierung.
    - **Reverse-Proxy:** steht **vor den Backend-Servern** und vertritt diese nach außen (verbirgt interne Serverstruktur). **Zwecke:** **Load Balancing** (Lastverteilung), **DDoS-/WAF-Schutz**, **TLS-/SSL-Terminierung**, Caching.

=== "Русский"
    - **Прокси-сервер (Proxy-Server):** сервер-посредник (*Stellvertreter*), который принимает запросы между клиентом и целевым сервером, проверяет их, при необходимости кэширует (**Caching**) и пересылает от своего имени.
    - **Forward-Proxy:** стоит **перед клиентами** и представляет их вовне (скрывает IP клиентов). **Цели:** анонимность, **контроль доступа / фильтрация контента**, кэширование, логирование.
    - **Reverse-Proxy:** стоит **перед backend-серверами** и представляет их вовне (скрывает внутреннюю структуру серверов). **Цели:** **Load Balancing** (балансировка нагрузки), **защита от DDoS / WAF**, **TLS-/SSL-терминация**, кэширование.
