import logging
import sys
from pathlib import Path

# Ensure log directory exists in project root
log_dir = Path("logs")
log_dir.mkdir(exist_ok=True)

logger = logging.getLogger("vibe_teacher_pro")
logger.setLevel(logging.INFO)

# High-Signal Telemetry Formatter
formatter = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s'
)

# Stream to Terminal for local development
stream_handler = logging.StreamHandler(sys.stdout)
stream_handler.setFormatter(formatter)
logger.addHandler(stream_handler)

# Stream to persistent file for "Production Audits"
file_handler = logging.FileHandler("logs/system_heartbeat.log")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)

logger.info("DIAGNOSTIC HEARTBEAT: Industrial Architecture Online.")