# nlu.py
from langchain_openai.chat_models import ChatOpenAI
import httpx

# Your existing configuration
client = httpx.Client(verify=False)

llm = ChatOpenAI(
    base_url="https://genailab.tcs.in",
    model="azure_ai/genailab-maas-DeepSeek-V3-0324",
    api_key="sk-INQ2XmqjeTK6C9fPzrqh4Q",
    http_client=client
)

INTENT_LABELS = [
    "create_purchase_request",
    "vendor_search",
    "invoice_query",
    "spend_analysis",
    "greeting"
]

def detect_intent(user_input: str) -> str:
    """
    Uses the available LLM to classify the user's procurement intent.
    The LLM must return *only one* label from INTENT_LABELS.
    """
    system_prompt = f"""
You are an NLU classifier for a procurement assistant. 
Your task is to determine the user's intent from their message.

Possible intents:
{INTENT_LABELS}

Return only the most relevant label from above, with no extra text.
Example:
User: I want to buy 10 Lenovo laptops for HR.
Output: create_purchase_request
    """

    message = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input}
    ]

    try:
        response = llm.invoke(message)
        label = response.content.strip().lower()

        # Validation step to ensure only valid label is returned
        if label not in INTENT_LABELS:
            label = "unknown"
        return label
    except Exception as e:
        print("Intent detection error:", e)
        return "unknown"
