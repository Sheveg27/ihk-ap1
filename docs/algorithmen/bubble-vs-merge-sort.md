---
tags:
  - ap1
  - algorithmen
  - sortierung
  - zeitkomplexitaet
---

## Erklären Sie Prinzip und Zeitkomplexität von Bubble Sort und Merge Sort.

=== "Deutsch"
    **Bubble Sort** vergleicht wiederholt benachbarte Elemente und tauscht sie bei
    falscher Reihenfolge, bis ein Durchlauf ohne Tausch bleibt. Die Zeitkomplexität
    liegt im Average und Worst Case bei $O(n^2)$ (Best Case mit Abbruchbedingung:
    $O(n)$); zusätzlicher Speicherbedarf: $O(1)$ (*in-place*).

    **Merge Sort** teilt die Liste rekursiv in zwei Hälften bis zur Länge 1 und
    führt die sortierten Teillisten anschließend geordnet zusammen (*Divide and
    Conquer*). Die Zeitkomplexität beträgt im Best, Average und Worst Case
    $O(n \log n)$; klassische Array-Implementierungen benötigen $O(n)$ zusätzlichen
    Speicher.

=== "Русский"
    **Bubble Sort** многократно сравнивает соседние элементы и меняет их местами
    при неверном порядке, пока проход не завершится без перестановок. Сложность в
    среднем и худшем случае — $O(n^2)$ (в лучшем с флагом раннего выхода —
    $O(n)$), дополнительная память — $O(1)$ (*in-place*).

    **Merge Sort** рекурсивно делит список на две половины до подсписков длиной 1 и
    сливает отсортированные части (*Divide and Conquer*). Сложность во всех случаях
    (лучшем, среднем и худшем) — $O(n \log n)$; классической реализации на массивах
    требуется $O(n)$ дополнительной памяти.
