import logging
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from google.genai import errors

# Hook into the industrial logger we established
logger = logging.getLogger("vibe_teacher_pro")


@retry(
    stop=stop_after_attempt(4),  # Will try a maximum of 4 times
    wait=wait_exponential(multiplier=1, min=2, max=10),  # Waits 2s, then 4s, then 8s, up to 10s
    retry=retry_if_exception_type((errors.APIError, ConnectionError, TimeoutError)),
    reraise=True
)
def resilient_generate_content(client, model: str, prompt: str):
    """
    Production-grade wrapper for API calls.
    Catches network failures and rate limits, automatically backing off and retrying.
    """
    logger.info(f"Attempting API request to {model}...")

    try:
        response = client.models.generate_content(
            model=model,
            contents=prompt
        )
        logger.info("API request successful.")
        return response.text
    except errors.ClientError as e:
        # A 400 or 404 error is usually a bad prompt or wrong model name, not a network drop.
        # We log it as a critical failure.
        logger.critical(f"Client Configuration Error: {e}")
        raise
    except Exception as e:
        logger.warning(f"Network or Quota Exception caught: {e}. Initiating backoff sequence...")
        raise