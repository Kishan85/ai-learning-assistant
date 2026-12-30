import asyncio

from conversation import ConversationManager
from services.ai_service import AIService
from logger import logger

async def main():

    manager = ConversationManager()
    ai_service = AIService()

    print("Welcome to Ai Learning Assistant!")

    while True:
        user_message = input("\nYou: ")

        if user_message.lower() in ["exit","quit","bye"]:
            print("Goodbye! Thank you for using Ai Learning Assistant.")
            break

        try:
            manager.send_message(user_message)

            logger.info("User message received: %s", user_message)

            response = await ai_service.generate_response(user_message)

            manager.save_response(response)

            logger.info("AI response generated: %s", response)

            print("\nAssistant: ", response)

        except ValueError as error:
            logger.warning(str(error))
            print("\nError: ", str(error))

        except Exception:
            logger.exception("Unexpected error occurred")
            print("\nAn unexpected error occurred. Please try again.")

if __name__ == "__main__":
    asyncio.run(main())
