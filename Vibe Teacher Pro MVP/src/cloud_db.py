from supabase import create_client, Client
from src.utils.config import Config
from src.utils.logger import logger

# Initialize Cloud Connection
supabase: Client = create_client(Config.SUPABASE_URL, Config.SUPABASE_KEY)

def test_cloud_connection():
    """The Cloud Migration Audit: Verifies database handshake."""
    try:
        supabase.table("user_progress").select("id").limit(1).execute()
        logger.info("CLOUD AUDIT SUCCESSFUL: Supabase Instance Verified.")
        return True
    except Exception as e:
        logger.error(f"CLOUD AUDIT FAILED: {e}")
        return False