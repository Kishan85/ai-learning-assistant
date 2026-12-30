from storage import add_conversation, load_conversations


class ConversationManager:

    def send_message(self, message: str):
        if not message.strip():
            raise ValueError("Message cannot be empty")

        add_conversation("user", message)

    def save_response(self, response: str):
        add_conversation("assistant", response)

    def get_history(self):
        return load_conversations()
