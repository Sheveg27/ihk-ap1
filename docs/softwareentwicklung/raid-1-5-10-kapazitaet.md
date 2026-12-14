---
tags:
  - ap1
  - softwareentwicklung
  - raid
  - speicher
---

## Was versteht man unter RAID 1, RAID 5 und RAID 10? Berechnen Sie die nutzbare Kapazität bei 4 Festplatten à 2 TB für jedes RAID-Level.

=== "Deutsch"
    RAID erhöht die **Ausfallsicherheit** (kein Backup). Bei $n = 4$ Festplatten à $C = 2\text{ TB}$:
    - **RAID 1 (Mirroring):** identische Spiegelung der Daten; nutzbar $\frac{n}{2} \cdot C = \frac{4}{2} \cdot 2\text{ TB} = 4\text{ TB}$ (Ausfallschutz: 1 Platte pro Spiegelpaar).
    - **RAID 5 (Striping mit verteilter Parität):** Datenblöcke und Paritätsinformationen über alle Laufwerke verteilt (ab 3 Platten); nutzbar $(n - 1) \cdot C = 3 \cdot 2\text{ TB} = 6\text{ TB}$ (Ausfallschutz: 1 Platte).
    - **RAID 10 (RAID 1 + 0):** Striping über gespiegelte Paare (ab 4 Platten); nutzbar $\frac{n}{2} \cdot C = \frac{4}{2} \cdot 2\text{ TB} = 4\text{ TB}$ (Ausfallschutz: 1 Platte pro Spiegelpaar).

=== "Русский"
    RAID повышает **отказоустойчивость** (не заменяет бэкап). При $n = 4$ дисках по $C = 2\text{ TB}$:
    - **RAID 1 (зеркалирование):** идентичная копия данных; полезно $\frac{n}{2} \cdot C = \frac{4}{2} \cdot 2\text{ TB} = 4\text{ TB}$ (отказ 1 диска в зеркальной паре).
    - **RAID 5 (чередование с распределённой чётностью):** блоки данных и чётность распределены по всем дискам (от 3 дисков); полезно $(n - 1) \cdot C = 3 \cdot 2\text{ TB} = 6\text{ TB}$ (отказ 1 диска).
    - **RAID 10 (RAID 1 + 0):** чередование поверх зеркальных пар (от 4 дисков); полезно $\frac{n}{2} \cdot C = \frac{4}{2} \cdot 2\text{ TB} = 4\text{ TB}$ (отказ 1 диска в каждой зеркальной паре).
