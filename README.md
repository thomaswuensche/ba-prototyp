# Bachelorarbeit

Autor: Thomas Wünsche
Thema: Entwicklung von Backend-Funktionalität auf Grundlage von SurrealDB am Beispiel einer Projektmanagement-Anwendung

HTW Berlin

Erstbetreuer: Prof. Dr-Ing. Ingo Claßen
Zweitbetreuer: Prof. Dr. Martin Kempa

## Setup
url, ns, db_name, username, password
in credentials.py definieren

## Run
1-Starten der Datenbank:
surreal start rocksdb:mydatabase.db -b {url}

2-Starten der FastAPI Anwendung:
fastapi dev / fastapi run
