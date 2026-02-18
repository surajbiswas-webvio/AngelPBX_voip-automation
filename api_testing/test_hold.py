import requests
import time
import sys
from pathlib import Path

# Add parent directory to path to import config
sys.path.insert(0, str(Path(__file__).parent.parent))
from config.config import BASE_URL, API_TIMEOUT

def test_hold_unhold(mock_api):
    """Test call hold/unhold functionality."""
    # First, create a call
    response = requests.post(
        f"{BASE_URL}/call",
        json={
            "from": "1001",
            "to": "1002"
        },
        timeout=API_TIMEOUT
    )
    assert response.status_code == 200
    call_id = response.json()["call_id"]

    # Put call on hold
    hold = requests.post(
        f"{BASE_URL}/hold/{call_id}",
        timeout=API_TIMEOUT
    )
    assert hold.status_code == 200
    assert "on_hold" in hold.json()["status"]

    # Resume call from hold
    unhold = requests.post(
        f"{BASE_URL}/unhold/{call_id}",
        timeout=API_TIMEOUT
    )
    assert unhold.status_code == 200
    assert "active" in unhold.json()["status"]
