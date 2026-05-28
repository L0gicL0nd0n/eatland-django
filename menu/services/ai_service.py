from .local_ai import LocalAI


class AIService:
    def __init__(self):
        self.ai = LocalAI()
    
    def ask(self, user_message, max_tokens=None, temperature=None):
        return self.ai.ask(user_message)