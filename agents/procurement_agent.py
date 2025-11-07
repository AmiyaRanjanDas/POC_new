from utils.llm_client import get_llm

class ProcurementAgent:
    def __init__(self):
        self.llm = get_llm()

    def handle(self, message: str):
        prompt = f"""
        You are a Procurement Assistant. Help the user create or understand Purchase Requisitions.
        Message: {message}
        Respond clearly and ask for missing information if needed.
        """
        return self.llm.invoke(prompt).content
