import json

from langchain_openai import ChatOpenAI
from portkey_ai import createHeaders, PORTKEY_GATEWAY_URL

from hr_assistant import config
from hr_assistant.logger import get_logger


logger = get_logger(__name__)

# The one Groq integration set up in the Portkey dashboard for this
# workspace (see module docstring for why there's only one).
PRIMARY_PROVIDER = "@hrpolicy"

PRIMARY_TARGET = {
    "provider": "@hr-rag",
    "override_params": {
        "model": config.LLM_MODEL_NAME
    }
}


FALLBACK_TARGET = {
    "provider": "@hr-rag-backup",
    "override_params": {
        "model": "openai/gpt-oss-20b"
    }
}



def get_gateway_llm() -> ChatOpenAI:

    logger.info(
        "Routing LLM through Portkey Gateway "
        "(primary = hr-rag-backup)."
    )

    headers = createHeaders(
        api_key=config.PORTKEY_API_KEY,
        provider="@hr-rag-backup"
    )

    return ChatOpenAI(
        api_key=config.PORTKEY_API_KEY,
        base_url=PORTKEY_GATEWAY_URL,
        default_headers=headers,
        model=config.LLM_MODEL_NAME
    )