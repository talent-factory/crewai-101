# CrewAI Research & Reporting System

Ein Multi-Agenten-KI-System basierend auf [crewAI](https://crewai.com), das Anthropic Claude als LLM verwendet, um automatisierte Recherchen durchzuführen und detaillierte Berichte zu erstellen.

## Features

- **Multi-Agenten-System**: Spezialisierte Agenten für Recherche und Berichterstattung
- **Anthropic Claude Integration**: Benutzerdefinierte LLM-Implementierung für Claude
- **YAML-Konfiguration**: Einfache Konfiguration von Agenten und Tasks
- **Automatische Berichtserstellung**: Generiert Markdown-Berichte basierend auf Recherchen

## Schnellstart

### Voraussetzungen

- Python >=3.10 <3.14
- [UV](https://docs.astral.sh/uv/) für Dependency Management

### Installation

1. UV installieren (falls noch nicht vorhanden):

    ```bash
    pip install uv
    ```

2. Dependencies installieren:

    ```bash
    crewai install
    ```

3. Umgebungsvariablen konfigurieren:

    Erstelle eine `.env` Datei im Projektverzeichnis:

    ```bash
    MODEL=claude-3-5-sonnet-20240620
    ANTHROPIC_API_KEY=<dein-api-key>
    SERPAPI_API_KEY=<dein-api-key>
    ```

### Ausführung

```bash
crewai run
```

Das System generiert einen Bericht über "OpenSource AI Agent Frameworks" und speichert ihn als `report.md`.

## Projektstruktur

```text
.
├── src/latest_ai_developmnet/
│   ├── config/
│   │   ├── agents.yaml          # Agent-Definitionen
│   │   └── tasks.yaml           # Task-Definitionen
│   ├── tools/
│   │   └── custom_tool.py       # Benutzerdefinierte Tools
│   ├── crew.py                  # Crew-Konfiguration
│   ├── llm_config.py            # Anthropic Claude Integration
│   └── main.py                  # Einstiegspunkt
├── docs/
│   └── crew_konfiguration.adoc  # Detaillierte Dokumentation
├── knowledge/                   # Knowledge Base
└── tests/                       # Tests
```

## Agenten

### Researcher

Führt Recherchen zu einem gegebenen Thema durch und sammelt relevante Informationen.

### Reporting Analyst

Erstellt detaillierte Berichte basierend auf den Rechercheergebnissen.

## Konfiguration

Details zur Anpassung von Agenten, Tasks und LLM-Konfiguration findest du in:

- `docs/crew_konfiguration.adoc` - Vollständige technische Dokumentation
- `CLAUDE.md` - Entwickler-Kontext für Claude Code

## Ressourcen

- [crewAI Dokumentation](https://docs.crewai.com)
- [Anthropic Claude](https://www.anthropic.com)
- [crewAI GitHub](https://github.com/joaomdmoura/crewai)
