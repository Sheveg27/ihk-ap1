---
tags:
  - ap1
  - algorithmen
  - suche
  - zeitkomplexitaet
---

## Was ist der Unterschied zwischen einer binären Suche und einer linearen Suche? Berechnen Sie die maximale Anzahl Vergleiche bei 1024 Elementen.

=== "Deutsch"
    - **Lineare Suche:** prüft Elemente nacheinander (auch für unsortierte Daten geeignet); Worst Case $O(n)$.
    - **Binäre Suche:** setzt sortierte Daten voraus, vergleicht mit dem mittleren Element und halbiert den Suchbereich je Schritt (*Divide and Conquer*); Worst Case $O(\log n)$.
    - **Max. Vergleiche bei $n = 1024$:**
      - Linear: $1024$ Vergleiche.
      - Binär: $\lfloor \log_2(1024) \rfloor + 1 = 10 + 1 = 11$ Vergleiche (bei $10$ Halbierungsschritten; $2^{10} = 1024$).

=== "Русский"
    - **Линейный поиск (Lineare Suche):** проверяет элементы последовательно (подходит и для неотсортированных данных); Worst Case $O(n)$.
    - **Бинарный поиск (Binäre Suche):** требует отсортированных данных, сравнивает со средним элементом и вдвое сокращает область поиска на каждом шаге (*Divide and Conquer*); Worst Case $O(\log n)$.
    - **Макс. число сравнений при $n = 1024$:**
      - Линейный: $1024$ сравнения.
      - Бинарный: $\lfloor \log_2(1024) \rfloor + 1 = 10 + 1 = 11$ сравнений (при $10$ делениях пополам; $2^{10} = 1024$).
