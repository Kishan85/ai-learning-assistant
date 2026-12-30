import asyncio


class AIService:

    async def generate_response(self, message: str) -> str:
        print("AI is thinking...")

        # Simulate AI processing
        await asyncio.sleep(2)

        return f"AI response : You asked {message}"
