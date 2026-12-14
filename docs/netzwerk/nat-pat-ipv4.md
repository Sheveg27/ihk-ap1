---
tags:
  - ap1
  - netzwerk
  - ipv4
  - nat
  - pat
---

## Erklären Sie NAT und PAT. Warum ist NAT im IPv4-Internet unverzichtbar geworden?

=== "Deutsch"
    - **NAT (Network Address Translation):** Ein Router übersetzt IP-Adressen im Paketheader (meist private Adressen nach RFC 1918 in öffentliche IP-Adressen und umgekehrt) anhand einer Übersetzungstabelle.
    - **PAT (Port Address Translation / NAPT):** Erweiterung von NAT (m:1), die zusätzlich **TCP-/UDP-Portnummern** umschreibt, sodass viele interne Hosts gleichzeitig eine einzige öffentliche IPv4-Adresse teilen.
    - **Unverzichtbarkeit:** Der 32-Bit-IPv4-Adressraum ($2^{32} \approx 4{,}3\text{ Mrd.}$ Adressen) ist erschöpft; NAT/PAT spart öffentliche IPv4-Adressen und verbirgt die interne Netzstruktur nach außen (kein Ersatz für eine Firewall).

=== "Русский"
    - **NAT (Network Address Translation):** маршрутизатор подменяет IP-адреса в заголовке пакета (обычно частные адреса RFC 1918 на публичные и обратно) по таблице трансляции.
    - **PAT (Port Address Translation / NAPT):** расширение NAT (m:1), дополнительно подменяющее **порты TCP/UDP**, благодаря чему множество внутренних хостов одновременно используют один публичный IPv4-адрес.
    - **Незаменимость:** 32-битное пространство IPv4 ($2^{32} \approx 4{,}3\text{ млрд}$ адресов) исчерпано; NAT/PAT экономит публичные адреса и скрывает внутреннюю структуру сети (не заменяя межсетевой экран).
