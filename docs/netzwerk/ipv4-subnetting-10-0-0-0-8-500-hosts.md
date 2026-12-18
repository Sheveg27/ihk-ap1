---
tags:
  - ap1
  - netzwerk
  - subnetting
  - ipv4
  - cidr
---

## Berechnen Sie: Ein Netzwerk 10.0.0.0/8 soll in Subnetze mit jeweils maximal 500 Hosts unterteilt werden. Welche Subnetzmaske benötigen Sie und wie viele Subnetze entstehen?

=== "Deutsch"
    1. **Host-Bits bestimmen:** $2^h - 2 \ge 500$
       - $h = 8$: $2^8 - 2 = 254$ (zu klein)
       - $h = 9$: $2^9 - 2 = 510 \ge 500$ → **$9$ Host-Bits**
    2. **Subnetzmaske / CIDR:**
       - Netz-Bits: $32 - 9 = 23$ → **`/23`**
       - Dezimal: **`255.255.254.0`** ($11111111.11111111.11111110.00000000$)
    3. **Anzahl Subnetze:**
       - Zusätzliche Subnetz-Bits: $23 - 8 = 15$
       - Anzahl: $2^{15} = \mathbf{32.768}$ **Subnetze** *(je 512 Adressen / 510 nutzbare Hosts, Schrittweite 2 im 3. Oktett, z. B. `10.0.0.0/23`, `10.0.2.0/23`)*

=== "Русский"
    1. **Определение host-битов:** $2^h - 2 \ge 500$
       - $h = 8$: $2^8 - 2 = 254$ (мало)
       - $h = 9$: $2^9 - 2 = 510 \ge 500$ → **$9$ host-битов**
    2. **Маска подсети / CIDR:**
       - Биты сети: $32 - 9 = 23$ → **`/23`**
       - Десятичная: **`255.255.254.0`** ($11111111.11111111.11111110.00000000$)
    3. **Количество подсетей:**
       - Заимствованные биты подсети: $23 - 8 = 15$
       - Количество: $2^{15} = \mathbf{32.768}$ **подсетей** *(по 512 адресов / 510 хостов, шаг 2 в 3-м октете, напр. `10.0.0.0/23`, `10.0.2.0/23`)*
