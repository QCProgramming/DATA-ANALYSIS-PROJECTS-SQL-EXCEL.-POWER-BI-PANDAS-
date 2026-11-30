from src.database import lesson_memory
from src.utils.logger import logger
from src.utils.config import Config
from google import genai

client = genai.Client(api_key=Config.GEMINI_API_KEY)

def query_vector_db(user_query: str):
    """The 'Tool' the agent uses to look at its memory."""
    results = lesson_memory.query(query_texts=[user_query], n_results=1)
    if results['documents']:
        return results['documents']
    return "No specific lesson found."

def agentic_tutor_loop(user_input: str) -> str:
    """
    Implements Phase 2.2: The Autonomous Reasoning Loop.
    The Agent: THINKS (Plans) -> ACTS (Queries DB) -> OBSERVES (Reads) -> RESPONDS.
    """
    logger.info(f"Agentic Loop triggered for user input: {user_input}")

    # Step 1: The 'Internal Monologue' (System Instructions)
    system_prompt = (
        "You are an Autonomous AI Tutor. Your workflow: "
        "1. THINK: Decide if you need to search the database for a lesson. "
        "2. ACT: Retrieve the lesson content. "
        "3. OBSERVE: Read the lesson. "
        "4. RESPOND: Explain it to the user. "
        f"Context from Memory: {query_vector_db(user_input)}"
    )

    try:
        # Step 2: Execution
        response = client.models.generate_content(
            model=Config.MODEL_NAME,
            contents=f"{system_prompt}\n\nUser Question: {user_input}"
        )
        logger.info("Agent successfully completed reasoning loop.")
        return response.text
    except Exception as e:
        logger.error(f"Agentic Loop Failure: {e}")
        raise