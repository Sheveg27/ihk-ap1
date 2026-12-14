---
tags:
  - ap1
  - netzwerk
  - tcp
  - udp
  - ports
---

## Nennen Sie fünf wichtige TCP- und UDP-Portnummern mit dem zugehörigen Dienst. Wann wird UDP statt TCP bevorzugt?

=== "Deutsch"
    - **22 / TCP:** SSH (verschlüsselter Fernzugriff)
    - **53 / UDP (und TCP):** DNS (Namensauflösung; TCP u. a. bei Zonentransfer und großen Antworten)
    - **67, 68 / UDP:** DHCP (automatische IP-Konfiguration: Server `67`, Client `68`)
    - **80 / TCP:** HTTP (unverschlüsselte Webübertragung)
    - **443 / TCP (und UDP):** HTTPS (TLS-verschlüsselte Webübertragung; UDP bei HTTP/3 bzw. QUIC)

    **UDP statt TCP:** UDP arbeitet **verbindungslos** ohne 3-Way-Handshake, Empfangsbestätigung und Retransmission. Es wird bevorzugt, wenn **geringe Latenz** und geringer Overhead wichtiger sind als einzelne Paketverluste (z. B. VoIP, Live-Streaming, Online-Spiele, DNS).

=== "Русский"
    - **22 / TCP:** SSH (шифрованный удалённый доступ)
    - **53 / UDP (и TCP):** DNS (разрешение имён; TCP в т. ч. при передаче зон и крупных ответах)
    - **67, 68 / UDP:** DHCP (автоматическая выдача IP-конфигурации: сервер `67`, клиент `68`)
    - **80 / TCP:** HTTP (нешифрованная передача веб-данных)
    - **443 / TCP (и UDP):** HTTPS (передача веб-данных с TLS; UDP для HTTP/3 / QUIC)

    **UDP вместо TCP:** UDP работает **без установления соединения**, без 3-Way-Handshake, подтверждений доставки и повторной отправки. Его выбирают, когда **низкая задержка** и малые накладные расходы важнее потери отдельных пакетов (например, VoIP, стриминг, онлайн-игры, DNS).
