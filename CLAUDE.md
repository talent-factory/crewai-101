# CrewAI Project - Entwickler-Kontext

Diese Datei enthält wichtigen Kontext für Claude Code, um effektiv mit diesem Projekt arbeiten zu können.

## Projektübersicht

Dieses Projekt ist ein Multi-Agenten-KI-System basierend auf crewAI, das Anthropic Claude als Language Model verwendet. Das System führt automatisierte Recherchen durch und erstellt detaillierte Berichte.

## Architektur

### Hauptkomponenten

1. **LLM-Konfiguration** (`src/latest_ai_developmnet/llm_config.py`)
   - Benutzerdefinierte Implementierung von `BaseLLM` für Anthropic Claude
   - Unterstützt sowohl einfache Prompts (`call`) als auch Chat-basierte Interaktionen (`chat`)
   - Konfiguriert via Umgebungsvariablen (`MODEL`, `ANTHROPIC_API_KEY`)

2. **Crew-Definition** (`src/latest_ai_developmnet/crew.py`)
   - Definiert die Multi-Agenten-Struktur mit Decorators (`@agent`, `@task`, `@crew`)
   - Zwei Hauptagenten: `researcher` und `reporting_analyst`
   - Sequentieller Prozess mit Output-Dateien (`report.md`, `final-result.md`)

3. **Konfiguration** (`src/latest_ai_developmnet/config/`)
   - `agents.yaml`: Definiert Rollen, Goals und Backstories der Agenten
   - `tasks.yaml`: Definiert Aufgaben und erwartete Outputs

4. **Main Entry Point** (`src/latest_ai_developmnet/main.py`)
   - Orchestriert die Ausführung der Crew
   - Lädt Umgebungsvariablen mit `python-dotenv`
   - Bietet zusätzliche Funktionen: `train()`, `replay()`, `test()`

### Datenfluss

```text
main.py
  ├─> CustomAnthropicLLM (initialisiert)
  └─> LatestAiDevelopmnet.crew(llm=llm)
        ├─> researcher (mit MyCustomTool)
        │     └─> research_task
        └─> reporting_analyst
              └─> reporting_task → report.md
```

## Wichtige Design-Entscheidungen

### 1. Custom LLM statt Standard-Integration

Das Projekt verwendet eine benutzerdefinierte LLM-Implementierung (`CustomAnthropicLLM`), um die Anthropic API direkt anzusprechen. Dies bietet mehr Kontrolle über:

- Request-Handling
- Fehlerbehandlung
- Message-Formatierung

### 2. YAML-basierte Konfiguration

Agenten und Tasks werden in YAML-Dateien definiert, was folgende Vorteile bietet:

- Einfache Anpassung ohne Code-Änderungen
- Klare Trennung von Konfiguration und Logik
- Unterstützung von Platzhaltern (`{topic}`, `{current_year}`)

### 3. Decorator-Pattern

Das Projekt nutzt crewAI's Decorator-Pattern (`@agent`, `@task`, `@crew`), was ermöglicht:

- Automatische Registrierung von Agenten und Tasks
- Typsichere Konfiguration
- Klare Struktur

## Entwicklungsrichtlinien

### Code-Änderungen

**Bei Änderungen an Agenten:**

- YAML-Datei in `config/agents.yaml` anpassen
- Entsprechende `@agent`-Methode in `crew.py` aktualisieren
- Tools bei Bedarf in der Agent-Initialisierung hinzufügen

**Bei Änderungen an Tasks:**

- YAML-Datei in `config/tasks.yaml` anpassen
- Entsprechende `@task`-Methode in `crew.py` aktualisieren
- Output-Dateien bei Bedarf konfigurieren

**Bei LLM-Änderungen:**

- `llm_config.py` modifizieren
- Umgebungsvariablen in `.env` anpassen
- Modell-Parameter (max_tokens, etc.) nach Bedarf ändern

### Umgebungsvariablen

Die `.env` Datei sollte folgende Variablen enthalten:

```bash
MODEL=claude-3-5-sonnet-20240620
ANTHROPIC_API_KEY=sk-...
SERPAPI_API_KEY=...  # Optional, für Web-Recherchen
```

**Wichtig:** `.env` ist in `.gitignore` und darf nicht committed werden!

### Testing

Verfügbare Test-Befehle:

```bash
# Standard-Ausführung
crewai run

# Training mit Iterationen
uv run train <iterations> <filename>

# Replay einer Task
uv run replay <task_id>

# Testing
uv run test <iterations> <eval_llm>
```

## Dateistruktur-Konventionen

- **Python-Code**: `src/latest_ai_developmnet/`
- **Konfiguration**: `src/latest_ai_developmnet/config/`
- **Custom Tools**: `src/latest_ai_developmnet/tools/`
- **Dokumentation**: `docs/` (AsciiDoc für technische Details)
- **Knowledge Base**: `knowledge/` (Für Agent-Kontext)
- **Output**: Root-Verzeichnis (`report.md`, `final-result.md`)

## Bekannte Besonderheiten

1. **Doppelte Output-Dateien:**
   - `report.md` wird von `reporting_task` erstellt
   - `final-result.md` wird von der Crew-Konfiguration erstellt
   - Beide enthalten ähnliche Inhalte

2. **LLM-Übergabe:**
   - Das LLM muss explizit an `crew()` übergeben werden: `LatestAiDevelopmnet().crew(llm=llm)`
   - Dies ermöglicht Flexibilität bei der LLM-Auswahl

3. **Warnings:**
   - `SyntaxWarning` von `pysbd` wird in `main.py` unterdrückt
   - Dies ist eine bekannte Inkompatibilität und kann ignoriert werden

## Debugging

### Häufige Probleme

**"Anthropic API Key not found":**

- `.env` Datei im Root-Verzeichnis überprüfen
- `ANTHROPIC_API_KEY` korrekt gesetzt?

**"No module named 'latest_ai_developmnet'":**

- Dependencies installieren: `crewai install`
- Virtual Environment aktivieren

**Agent-Output ist leer:**

- Verbose-Flag in `crew.py` auf `True` setzen
- Log-Ausgaben überprüfen
- API-Limits überprüfen

## Weiterführende Dokumentation

- `README.md`: Schnellstart und Übersicht
- `docs/crew_konfiguration.adoc`: Detaillierte technische Referenz
- [crewAI Docs](https://docs.crewai.com): Offizielle Framework-Dokumentation
