import requests
import sys
from pathlib import Path

# Add parent directory to path to import config
sys.path.insert(0, str(Path(__file__).parent.parent))
from config.config import BASE_URL, API_TIMEOUT

def test_call_forward(mock_api):
    """Test call forwarding functionality."""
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

    # Then forward the call
    forward = requests.post(
        f"{BASE_URL}/forward/{call_id}",
        json={"to": "1003"},
        timeout=API_TIMEOUT
    )

    assert forward.status_code == 200
    assert "forwarded" in forward.json()["status"]
