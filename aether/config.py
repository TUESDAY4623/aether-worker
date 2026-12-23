"""
Aether Configuration — Settings for controller and worker nodes.
"""
from __future__ import annotations

import os

CONTROLLER_HOST = os.environ.get("AETHER_CONTROLLER_HOST", "0.0.0.0")
CONTROLLER_PORT = int(os.environ.get("AETHER_CONTROLLER_PORT", "8765"))
DISCOVERY_PORT = int(os.environ.get("AETHER_DISCOVERY_PORT", "8766"))
MAX_PAYLOAD_MB = int(os.environ.get("AETHER_MAX_PAYLOAD_MB", "64"))
DEFAULT_CAPACITY_MB = int(os.environ.get("AETHER_CAPACITY_MB", "4096"))
