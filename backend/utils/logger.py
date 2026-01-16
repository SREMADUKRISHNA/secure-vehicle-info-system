import logging
import json
from datetime import datetime
import os

# Determine project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LOG_DIR = os.path.join(BASE_DIR, "logs", "audit")
os.makedirs(LOG_DIR, exist_ok=True)

class AuditLogger:
    def __init__(self):
        self.logger = logging.getLogger("audit_logger")
        self.logger.setLevel(logging.INFO)
        # Avoid adding multiple handlers if re-initialized
        if not self.logger.handlers:
            handler = logging.FileHandler(os.path.join(LOG_DIR, "audit.log"))
            formatter = logging.Formatter('%(message)s')
            handler.setFormatter(formatter)
            self.logger.addHandler(handler)

    def log_access(self, officer_id: str, action: str, resource: str, status: str, metadata: dict = None):
        """
        Append-only log entry for audit trails.
        """
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "officer_id": officer_id,
            "action": action,
            "resource": resource,
            "status": status,
            "metadata": metadata or {}
        }
        self.logger.info(json.dumps(log_entry))

audit_logger = AuditLogger()