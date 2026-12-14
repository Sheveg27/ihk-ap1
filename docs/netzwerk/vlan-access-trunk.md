---
tags:
  - ap1
  - netzwerk
  - vlan
  - 802-1q
---

## Erklären Sie das VLAN-Konzept. Was ist der Unterschied zwischen einem Access-Port und einem Trunk-Port? Welches Protokoll wird für VLAN-Tagging verwendet?

=== "Deutsch"
    Ein **VLAN** (Virtual Local Area Network) teilt ein physisches Layer-2-Netzwerk
    logisch in mehrere getrennte Broadcast-Domänen auf. Broadcasts verlassen ihr
    eigenes VLAN nicht; Kommunikation zwischen VLANs (z. B. `VLAN 10` und `VLAN 20`)
    erfolgt über eine Layer-3-Instanz wie einen Router mit Sub-Interfaces
    (`G0/0.10`, `G0/0.20`) oder einen Layer-3-Switch.

    - **Access-Port:** genau ein Daten-VLAN (optional zusätzlich ein Voice-VLAN),
      Endgeräte als Gegenstelle, Frames auf der Leitung immer **untagged**. Eingehende
      Frames werden dem Access-VLAN zugeordnet; ausgehend wird ein internes Tag
      entfernt.
    - **Trunk-Port:** mehrere VLANs über eine physische Leitung (Switch, Router,
      Firewall, Hypervisor). Frames werden mit 802.1Q **tagged** übertragen; Ausnahme
      ist das konfigurierte **Native VLAN** (Standard: VLAN 1), das untagged läuft.

    Standardprotokoll für VLAN-Tagging ist **IEEE 802.1Q**. Es fügt einen
    **4 Byte (32 Bit)** langen Header zwischen *Source MAC Address* und
    *EtherType/Length* ein (maximale Standard-Frame-Größe steigt von 1518 auf
    **1522 Byte**): TPID (16 Bit, `0x8100`), PCP (3 Bit, Priorisierung nach 802.1p),
    DEI (1 Bit, Drop Eligible Indicator) und VID (12 Bit, nutzbar `1` bis `4094`;
    `0` und `4095` sind reserviert).

=== "Русский"
    **VLAN** (Virtual Local Area Network) логически делит физическую сеть Layer 2
    на отдельные широковещательные домены. Broadcast-трафик не покидает своё VLAN;
    маршрутизация между VLAN (например, `VLAN 10` и `VLAN 20`) выполняется на уровне
    Layer 3 через маршрутизатор с подинтерфейсами (`G0/0.10`, `G0/0.20`) или
    Layer-3-коммутатор.

    - **Access-Port:** одно VLAN данных (опционально плюс Voice-VLAN), подключение
      конечных устройств, кадры на линии всегда **untagged**. Входящий кадр получает
      VLAN порта; перед отправкой наружу внутренний тег снимается.
    - **Trunk-Port:** несколько VLAN по одному физическому каналу (коммутаторы,
      маршрутизаторы, межсетевые экраны, гипервизоры). Кадры передаются **tagged**
      по 802.1Q, кроме настроенного **Native VLAN** (по умолчанию VLAN 1), которое
      идёт без тега.

    Стандарт тегирования — **IEEE 802.1Q**. Заголовок длиной **4 байта (32 бита)**
    вставляется между *Source MAC Address* и *EtherType/Length* (максимальный размер
    стандартного кадра растёт с 1518 до **1522 байт**): TPID (16 бит, `0x8100`), PCP
    (3 бита, приоритеты 802.1p), DEI (1 бит, пометка на сброс при перегрузке) и VID
    (12 бит, рабочие значения `1–4094`; `0` и `4095` зарезервированы).
