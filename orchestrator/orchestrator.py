from agents.procurement_agent import ProcurementAgent
from agents.compliance_agent import ComplianceAgent
from agents.vendor_agent import VendorAgent
from orchestrator.intent_router import IntentRouter
from utils.llm_client import get_llm

class Orchestrator:
    def __init__(self):
        self.router = IntentRouter()
        self.procurement = ProcurementAgent()
        self.compliance = ComplianceAgent()
        self.vendor = VendorAgent()
        self.llm = get_llm()

    def handle_message(self, message: str):
        intent = self.router.detect_intent(message)

        if intent == "procurement":
            response = self.procurement.handle(message)
            agent = "ProcurementAgent"
        elif intent == "compliance":
            response = self.compliance.handle(message)
            agent = "ComplianceAgent"
        elif intent == "vendor":
            response = self.vendor.handle(message)
            agent = "VendorAgent"
        else:
            response = self.llm.invoke(f"You are a helpful assistant. {message}").content
            agent = "GeneralAssistant"

        return intent, agent, response
