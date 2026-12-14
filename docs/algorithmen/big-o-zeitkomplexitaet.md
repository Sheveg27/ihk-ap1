---
tags:
  - ap1
  - algorithmen
  - big-o
  - zeitkomplexitaet
---

## Erklären Sie die O-Notation (Big-O) für die Zeitkomplexität. Ordnen Sie die Komplexitäten O(1), O(log n), O(n), O(n log n), O(n²) nach Effizienz.

=== "Deutsch"
    Die **O-Notation (Big-O)** beschreibt die asymptotische obere Schranke für das
    Wachstum der Laufzeit eines Algorithmus (meist im *Worst Case*) in Abhängigkeit
    von der Eingabegröße $n$ für $n \to \infty$. Konstante Faktoren und Terme
    niedrigerer Ordnung entfallen (z. B. wird $3n^2 + 5n + 10$ zu $O(n^2)$).

    Reihenfolge von effizient (langsames Wachstum) bis ineffizient (schnelles
    Wachstum):

    1. $O(1)$ — konstanter Zugriff (z. B. Array-Index)
    2. $O(\log n)$ — logarithmisch (z. B. binäre Suche)
    3. $O(n)$ — linear (z. B. Maximumsuche im Array)
    4. $O(n \log n)$ — linearithmisch (z. B. Merge Sort, Timsort)
    5. $O(n^2)$ — quadratisch (z. B. Bubble Sort im Average/Worst Case)

=== "Русский"
    **O-нотация (Big-O)** задаёт асимптотическую верхнюю границу роста времени
    выполнения алгоритма (обычно в худшем случае — *Worst Case*) в зависимости от
    размера входа $n$ при $n \to \infty$. Константные множители и младшие слагаемые
    отбрасываются (например, $3n^2 + 5n + 10$ записывается как $O(n^2)$).

    Порядок от наиболее эффективной к наименее эффективной:

    1. $O(1)$ — константное время (доступ по индексу массива)
    2. $O(\log n)$ — логарифмическое (бинарный поиск)
    3. $O(n)$ — линейное (поиск максимума за один проход)
    4. $O(n \log n)$ — линейно-логарифмическое (Merge Sort, Timsort)
    5. $O(n^2)$ — квадратичное (Bubble Sort в среднем и худшем случае)
