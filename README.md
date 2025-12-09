# Log Analyzer CLI

Un tool de linie de comandă pentru analiza fișierelor de log din Linux.  
Proiectul este scris în Python folosind doar biblioteci standard, fiind util pentru monitorizare, debugging și activități de sysadmin sau DevOps.

## 🔥 Funcționalități

- Citește un fișier de log și afișează numărul total de linii
- Numără câte mesaje sunt de tip:
  - `ERROR`
  - `WARNING`
  - `INFO`
- Filtrează logurile pe baza nivelului
- Caută linii care conțin un anumit cuvânt cheie
- Afișează ultimele N linii (funcție tip *tail*)
- Meniu CLI interactiv

## 🧠 Tehnologii folosite

- Python 3 (standard library)
- Linux log files (`/var/log/...`)

## ▶ Cum se folosește

1. Rulează scriptul:
```bash
python3 log_analyzer.py
