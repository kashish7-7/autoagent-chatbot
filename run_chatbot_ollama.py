#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
AutoAgents Chatbot with Ollama support
Uses a simpler approach without complex Role parsing
"""
import os
import sys
import json
import httpx

# Set Ollama configuration
os.environ["OPENAI_API_BASE"] = "http://localhost:11434"
os.environ["OPENAI_API_KEY"] = "ollama"

import asyncio
from dotenv import load_dotenv

load_dotenv()

class OllamaChat:
    """Simple Ollama chat without AutoAgents complexity"""
    
    def __init__(self, model: str = "mistral", base_url: str = "http://localhost:11434"):
        self.model = model
        self.base_url = base_url
        self.conversation_history = []
    
    async def chat(self, user_message: str) -> str:
        """Send message to Ollama and get response"""
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })
        
        try:
            async with httpx.AsyncClient(timeout=120) as client:
                response = await client.post(
                    f"{self.base_url}/api/chat",
                    json={
                        "model": self.model,
                        "messages": self.conversation_history,
                        "stream": False
                    }
                )
                
            if response.status_code != 200:
                return f"Error: {response.status_code} - {response.text}"
            
            result = response.json()
            assistant_message = result.get("message", {}).get("content", "")
            
            # Add to history
            self.conversation_history.append({
                "role": "assistant",
                "content": assistant_message
            })
            
            return assistant_message
            
        except Exception as e:
            return f"Error: {str(e)}"

async def main():
    print("🤖 AutoAgents Chatbot with Ollama")
    print("=" * 50)
    print("Model: mistral")
    print("Base URL: http://localhost:11434")
    print("=" * 50)
    print("Type 'quit' to exit\n")
    
    # Test connection
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            response = await client.get("http://localhost:11434/api/tags")
        if response.status_code != 200:
            print("❌ Cannot connect to Ollama")
            print("Run: ollama serve")
            sys.exit(1)
        print("✓ Connected to Ollama\n")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Make sure Ollama is running: ollama serve")
        sys.exit(1)
    
    chat = OllamaChat()
    
    try:
        while True:
            user_input = input("You: ").strip()
            if not user_input:
                continue
                
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("Bot: Goodbye!")
                break
            
            print("Bot: ", end="", flush=True)
            response = await chat.chat(user_input)
            print(f"{response}\n")
            
    except KeyboardInterrupt:
        print("\n\nBot: Goodbye!")
    except Exception as e:
        print(f"\n\nError: {str(e)}\n")

if __name__ == "__main__":
    asyncio.run(main())