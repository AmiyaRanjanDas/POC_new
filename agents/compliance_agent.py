from utils.llm_client import get_llm

class ComplianceAgent:
    def __init__(self):
        self.llm = get_llm()

    def handle(self, message: str):
        prompt = f"""
        You are a Compliance Checker for procurement policies.
        Given user query: {message}
        Check if it follows standard company procurement rules. Summarize compliance issues or confirmations.
        """
        return self.llm.invoke(prompt).content
