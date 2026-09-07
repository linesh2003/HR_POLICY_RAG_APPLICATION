"""Step 5: Wrap the retriever as a tool so that the Agent can call."""

from langchain.tools import tool
from hr_assistant.logger import get_logger

logger = get_logger(__name__)


def create_search_tool(retriever):
    """Return a @tool function that searches the HR Policy document."""

    @tool
    def search_hr_policy(question: str) -> str:
        """Search the HR policy document for relevant information."""

        logger.info(
            "search_hr_policy called with query: '%s'",
            question
        )

        matching_chunks = retriever.invoke(question)

        logger.info(
            "Found %d matching chunks",
            len(matching_chunks)
        )

        return "\n\n".join(
            chunk.page_content
            for chunk in matching_chunks
        )

    return search_hr_policy