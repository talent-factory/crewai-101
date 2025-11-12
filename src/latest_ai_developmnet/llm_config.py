"""
LLM-Konfiguration für die Verwendung mit crewAI.
"""
import os
from typing import Any, Dict, List, Optional
from crewai.llm import BaseLLM
import anthropic

class CustomAnthropicLLM(BaseLLM):
    """
    Benutzerdefinierte Implementierung für Anthropic Claude LLM.
    """
    def __init__(self, model: Optional[str] = None, api_key: Optional[str] = None):
        """
        Initialisiert das Anthropic Claude LLM.
        
        Args:
            model: Das zu verwendende Modell (z.B. "claude-3-5-sonnet-20240620")
            api_key: Der API-Schlüssel für Anthropic (optional, wird aus der Umgebung geladen, wenn nicht angegeben)
        """
        self.model = model or os.getenv("MODEL", "claude-3-5-sonnet-20240620")
        self.api_key = api_key or os.getenv("ANTHROPIC_API_KEY")
        self.client = anthropic.Anthropic(api_key=self.api_key)
    
    def call(self, prompt: str, **kwargs: Any) -> str:
        """
        Führt einen einfachen Prompt-Aufruf mit dem Anthropic Claude LLM durch.
        Diese Methode ist erforderlich, da sie in BaseLLM abstrakt ist.
        
        Args:
            prompt: Der Prompt-Text für das LLM
            **kwargs: Zusätzliche Parameter für die Anfrage
            
        Returns:
            Die Antwort des LLM als String
        """
        try:
            # Führe die Anfrage an die Anthropic API durch
            response = self.client.messages.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=4000
            )
            
            # Extrahiere die Antwort
            return response.content[0].text
        except Exception as e:
            print(f"Fehler bei der Anfrage an Anthropic API: {e}")
            raise e
        
    def chat(self, messages: List[Dict[str, str]], **kwargs: Any) -> str:
        """
        Führt einen Chat mit dem Anthropic Claude LLM durch.
        
        Args:
            messages: Liste von Nachrichten im Format [{"role": "user", "content": "..."}]
            **kwargs: Zusätzliche Parameter für die Anfrage
            
        Returns:
            Die Antwort des LLM als String
        """
        try:
            # Konvertiere die Nachrichten in das Anthropic-Format
            anthropic_messages = []
            for message in messages:
                role = "user" if message["role"] == "user" else "assistant"
                anthropic_messages.append({
                    "role": role,
                    "content": message["content"]
                })
            
            # Führe die Anfrage an die Anthropic API durch
            response = self.client.messages.create(
                model=self.model,
                messages=anthropic_messages,
                max_tokens=4000
            )
            
            # Extrahiere die Antwort
            return response.content[0].text
        except Exception as e:
            print(f"Fehler bei der Anfrage an Anthropic API: {e}")
            raise e
