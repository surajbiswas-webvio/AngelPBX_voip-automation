"""Pytest configuration and fixtures."""
import sys
from pathlib import Path
import json
import re
import pytest
import responses
from unittest.mock import MagicMock

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))
from config.config import BASE_URL


class MockCallStorage:
    """Thread-safe mock call storage for test isolation."""
    
    def __init__(self):
        self._calls = {}
        self._call_id = 1
        self._lock = __import__('threading').Lock()
    
    def create_call(self, from_ext, to_ext):
        with self._lock:
            call_id = f"call_{self._call_id}"
            self._call_id += 1
            self._calls[call_id] = {
                "from": from_ext,
                "to": to_ext,
                "status": "active",
                "on_hold": False
            }
            return call_id
    
    def get_call(self, call_id):
        return self._calls.get(call_id)
    
    def update_call(self, call_id, **kwargs):
        if call_id in self._calls:
            self._calls[call_id].update(kwargs)
            return True
        return False
    
    def forward_call(self, call_id, to_ext):
        with self._lock:
            if call_id in self._calls:
                self._calls[call_id]["forwarded_to"] = to_ext
                return True
            return False
    
    def hold_call(self, call_id):
        with self._lock:
            if call_id in self._calls:
                self._calls[call_id]["on_hold"] = True
                return True
            return False
    
    def unhold_call(self, call_id):
        with self._lock:
            if call_id in self._calls:
                self._calls[call_id]["on_hold"] = False
                return True
            return False


def pytest_configure(config):
    """Configure pytest."""
    config.addinivalue_line(
        "markers", "api: mark test as an API test"
    )
    config.addinivalue_line(
        "markers", "ui: mark test as a UI test"
    )


def pytest_collection_modifyitems(config, items):
    """Automatically mark tests based on their location and add mocking."""
    for item in items:
        if "api_testing" in str(item.fspath):
            item.add_marker("api")
            # Add responses mock fixture to all API tests
            item.fixturenames.append("mock_api")
        elif "ui_tests" in str(item.fspath):
            item.add_marker("ui")


@pytest.fixture
def mock_api():
    """Mock API server for testing with proper test isolation."""
    # Create isolated storage for each test
    storage = MockCallStorage()
    
    with responses.RequestsMock(assert_all_requests_are_fired=False) as rsps:
        # Mock POST /api/call
        def call_callback(request):
            data = json.loads(request.body)
            call_id = storage.create_call(
                data.get("from"),
                data.get("to")
            )
            return (200, {}, json.dumps({"call_id": call_id, "status": "connected"}))
        
        rsps.add_callback(
            responses.POST,
            re.compile(f"{re.escape(BASE_URL)}/call"),
            callback=call_callback,
            content_type="application/json"
        )
        
        # Mock POST /api/forward/{call_id}
        def forward_callback(request):
            call_id = request.url.split("/")[-1]
            data = json.loads(request.body)
            if storage.forward_call(call_id, data.get("to")):
                return (200, {}, json.dumps({"status": "forwarded", "to": data.get("to")}))
            return (404, {}, json.dumps({"error": "call not found"}))
        
        rsps.add_callback(
            responses.POST,
            re.compile(f"{re.escape(BASE_URL)}/forward/.*"),
            callback=forward_callback,
            content_type="application/json"
        )
        
        # Mock POST /api/hold/{call_id}
        def hold_callback(request):
            call_id = request.url.split("/")[-1]
            if storage.hold_call(call_id):
                return (200, {}, json.dumps({"status": "on_hold"}))
            return (404, {}, json.dumps({"error": "call not found"}))
        
        rsps.add_callback(
            responses.POST,
            re.compile(f"{re.escape(BASE_URL)}/hold/.*"),
            callback=hold_callback,
            content_type="application/json"
        )
        
        # Mock POST /api/unhold/{call_id}
        def unhold_callback(request):
            call_id = request.url.split("/")[-1]
            if storage.unhold_call(call_id):
                return (200, {}, json.dumps({"status": "active"}))
            return (404, {}, json.dumps({"error": "call not found"}))
        
        rsps.add_callback(
            responses.POST,
            re.compile(f"{re.escape(BASE_URL)}/unhold/.*"),
            callback=unhold_callback,
            content_type="application/json"
        )
        
        yield rsps


@pytest.fixture
def mock_browser():
    """Mock browser for UI testing."""
    browser = MagicMock()
    context = MagicMock()
    page = MagicMock()
    
    browser.new_context.return_value = context
    context.new_page.return_value = page
    context.close = MagicMock()
    
    return browser
