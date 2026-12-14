---
tags:
  - ap1
  - netzwerk
  - it-sicherheit
  - authentifizierung
  - mfa
---

## Was bedeutet Multi-Faktor-Authentifizierung (MFA)? Nennen Sie die drei Faktorkategorien und erklären Sie, warum ein Passwort allein nicht ausreicht.

=== "Deutsch"
    **MFA** kombiniert mindestens zwei Authentifizierungsfaktoren aus **unterschiedlichen Kategorien**:
    1. **Wissen** (etwas, das man weiß): Passwort, PIN.
    2. **Besitz** (etwas, das man hat): Smartphone-App (TOTP/Push), Hardware-Token, Smartcard.
    3. **Inhärenz / Biometrie** (etwas, das man ist): Fingerabdruck, Gesichts- oder Iris-Scan.

    Ein Passwort allein deckt nur **Wissen** ab und kann durch Phishing, Brute-Force oder Datenlecks (Credential Stuffing) kompromittiert werden; ein zweiter Faktor verhindert den Zugriff trotz bekanntem Passwort.

=== "Русский"
    **MFA** объединяет минимум два фактора аутентификации из **разных категорий**:
    1. **Знание** (*Wissen* — то, что известно): пароль, PIN.
    2. **Владение** (*Besitz* — то, чем владеют): приложение на смартфоне (TOTP/Push), аппаратный токен, смарт-карта.
    3. **Неотъемлемый признак / биометрия** (*Inhärenz* — то, чем являются): отпечаток пальца, скан лица или радужки.

    Один пароль покрывает только категорию **знания** и может быть скомпрометирован через фишинг, перебор или утечки (Credential Stuffing); второй фактор блокирует вход даже при раскрытом пароле.
