from utils.llm_client import get_llm

class VendorAgent:
    def __init__(self):
        self.llm = get_llm()

    def handle(self, message: str):
        prompt = f"""
        You are a Vendor Analysis Assistant.
        Analyze or summarize vendor performance, compliance, and reliability based on provided data or context.
        User query: {message}
        """
        return self.llm.invoke(prompt).content
