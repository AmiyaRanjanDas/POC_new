from utils.llm_client import get_llm

class IntentRouter:
    def __init__(self):
        self.llm = get_llm()

    def detect_intent(self, message: str):
        prompt = f"""
        You are an intent classifier for a procurement chatbot.
        Categorize this message into one of these intents:
        - procurement
        - compliance
        - vendor
        - general

        Respond with only one word.
        Message: {message}
        """
        result = self.llm.invoke(prompt).content.lower().strip()
        if result not in ["procurement", "compliance", "vendor"]:
            result = "general"
        return result
