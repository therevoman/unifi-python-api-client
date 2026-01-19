# config.py
"""
Configuration for modify_pdu_outlets.py
"""

# Controller details
CONTROLLER_URL = "https://unifi.example.com"  # or https://udm-pro:443
USERNAME = "unifi_user"
PASSWORD = "unifi_password"

# Site short name (as in UniFi URL: /manage/site/<site>/)
SITE = "default"

# MAC address of the SmartPower PDU / Strip (lowercase, no dashes)
PDU_MAC = "AA:BB:CC:DD:EE:FF"

# SSL verification:
# - set to True if you have valid certs
# - set to False to ignore (not recommended for production)
VERIFY_SSL = False

# Debug mode:
# - set to True to enable debug output
# - set to False to disable debug output
DEBUG = False
