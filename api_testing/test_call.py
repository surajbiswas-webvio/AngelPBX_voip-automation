import requests
import time
import sys
from pathlib import Path

# Add parent directory to path to import config
sys.path.insert(0, str(Path(__file__).parent.parent))
from config.config import BASE_URL, API_TIMEOUT

def test_make_call(mock_api):
    """Test making a call."""
    response = requests.post(
        f"{BASE_URL}/call",
        json={
            "from": "1001",
            "to": "1002"
        },
        timeout=API_TIMEOUT
    )
    assert response.status_code == 200
    call_data = response.json()
    assert "call_id" in call_data
    call_id = call_data["call_id"]
    assert call_id.startswith("call_")
