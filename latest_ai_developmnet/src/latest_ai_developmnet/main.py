#!/usr/bin/env python
import sys
import warnings
import os
from dotenv import load_dotenv
from datetime import datetime
from crewai import Agent, Crew, Process, Task
from latest_ai_developmnet.llm_config import CustomAnthropicLLM
from latest_ai_developmnet.crew import LatestAiDevelopmnet

# Load environment variables from .env file
load_dotenv()

# API-Schlüssel aus der .env-Datei laden
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
SERPAPI_API_KEY = os.getenv("SERPAPI_API_KEY")
MODEL = os.getenv("MODEL", "claude-3-5-sonnet-20240620")

# Umgebungsvariablen setzen
os.environ["ANTHROPIC_API_KEY"] = ANTHROPIC_API_KEY
os.environ["SERPAPI_API_KEY"] = SERPAPI_API_KEY

# Konfiguriere das benutzerdefinierte LLM mit Anthropic
llm = CustomAnthropicLLM(
    model=MODEL,
    api_key=ANTHROPIC_API_KEY
)

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': 'OpenSource AI Agent Frameworks',
        'current_year': str(datetime.now().year)
    }
    
    try:
        # Übergebe das LLM direkt bei der Erstellung der Crew
        crew_instance = LatestAiDevelopmnet().crew(llm=llm)
        crew_instance.kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        LatestAiDevelopmnet().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        LatestAiDevelopmnet().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }
    
    try:
        LatestAiDevelopmnet().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")
