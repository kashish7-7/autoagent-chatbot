import asyncio
from autoagents.environment import Environment
from autoagents.roles import Role
from chatbot import ChatBot

async def main():
    env = Environment()
    chatbot = ChatBot()
    from dotenv import load_dotenv
    load_dotenv()
    # Create Role without parameters
    agent = Role()
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['quit', 'exit', 'bye']:
            print("Bot: Goodbye!")
            break
        
        try:
            response = await agent.run(user_input)
            print(f"Bot: {response}")
        except Exception as e:
            print(f"Bot: Error - {e}")

if __name__ == "__main__":
    asyncio.run(main())