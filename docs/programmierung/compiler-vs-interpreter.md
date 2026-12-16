---
tags:
  - ap1
  - programmierung
  - compiler
  - interpreter
---

## Erläutern Sie den Unterschied zwischen einem Compiler und einem Interpreter. Nennen Sie jeweils zwei Programmiersprachen als Beispiel.

=== "Deutsch"
    - **Compiler:** übersetzt den gesamten Quellcode **vor der Ausführung** in eine ausführbare Maschinencode-Datei. Fehler fallen vor dem Start auf; höhere Laufzeitgeschwindigkeit, aber plattformabhängiges Ergebnis. *Beispiele:* **C**, **C++** *(auch Rust, Go)*.
    - **Interpreter:** liest, übersetzt und führt den Quellcode **zur Laufzeit** schrittweise (Zeile für Zeile bzw. Anweisung für Anweisung) aus. Fehler treten erst bei Erreichen der Zeile auf; langsamer, aber plattformunabhängig (sofern Interpreter vorhanden). *Beispiele:* **Python**, **JavaScript** *(auch PHP, Ruby)*.

=== "Русский"
    - **Compiler (компилятор):** переводит весь исходный код **до запуска** в исполняемый файл с машинным кодом. Ошибки выявляются до старта; выше скорость работы, но результат зависит от платформы. *Примеры:* **C**, **C++** *(также Rust, Go)*.
    - **Interpreter (интерпретатор):** читает, переводит и выполняет код **во время работы (zur Laufzeit)** пошагово (строка за строкой / инструкция за инструкцией). Ошибки проявляются при достижении строки; медленнее, но не зависит от платформы (при наличии интерпретатора). *Примеры:* **Python**, **JavaScript** *(также PHP, Ruby)*.
