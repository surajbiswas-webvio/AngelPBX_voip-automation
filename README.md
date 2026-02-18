# AngelPBX VoIP Automation

A comprehensive automation testing suite for AngelPBX VoIP system including API tests and UI tests with integrated mock server.

## Project Structure

- `api_testing/` - API test cases for VoIP operations (call, forward, hold/unhold)
- `ui_tests/` - Playwright-based UI test cases
- `config/` - Configuration settings
- `sipp_scenarios/` - SIPp test scenarios
- `mock_server.py` - Standalone Flask mock API server for testing
- `docker-compose.yml` - Docker services configuration

## Prerequisites

- Python 3.11+
- Node.js 18+ (for UI testing)
- Docker & Docker Compose (optional, for full containerized setup)

## Installation

### 1. Set up Python environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Node dependencies (optional, for UI testing)

```bash
npm install
```

## Configuration

Edit `config/config.py` to adjust:
- `BASE_URL` - API server URL (default: http://localhost:8080/api)
- `UI_URL` - UI application URL (default: http://localhost:3000)
- `TEST_USERNAME` - Test user credentials
- `PLAYWRIGHT_TIMEOUT` - UI test timeout settings

## Running Tests

### Quick Start - Run all tests with built-in mock server

```bash
pytest api_testing/ -v
```

All tests automatically use the mock API server via pytest fixtures - **no additional setup needed!**

### Alternative Ways to Run Tests

```bash
# Run specific test file
pytest api_testing/test_call.py -v

# Run specific test function
pytest api_testing/test_call.py::test_make_call -v

# Run with detailed output
pytest api_testing/ -vv --tb=long

# Run UI tests (requires UI server running)
pytest ui_tests/ -v --headed  # Add --headed to see browser

# Run all tests
pytest -v
```

### Using the Test Runner Script

```bash
# Run all tests
python run_tests.py all

# Run only API tests
python run_tests.py api

# Run only UI tests  
python run_tests.py ui

# Run specific test file
python run_tests.py api_testing/test_call.py
```

## Mock API Server

The project includes a built-in mock API server that's automatically used for testing via pytest fixtures.

### Running the Mock Server Standalone

If you want to test endpoints manually or keep a server running:

```bash
python mock_server.py
```

This starts a Flask server on `http://localhost:8080` with endpoints:
- `POST /api/call` - Create a new call
- `POST /api/forward/<call_id>` - Forward a call
- `POST /api/hold/<call_id>` - Put call on hold
- `POST /api/unhold/<call_id>` - Resume call from hold
- `GET /api/calls` - List all active calls
- `GET /api/health` - Health check

### Testing Endpoints Manually

With the mock server running:

```bash
curl -X POST http://localhost:8080/api/call \
  -H "Content-Type: application/json" \
  -d '{"from": "1001", "to": "1002"}'

# Response:
# {"call_id": "call_1", "status": "connected"}

curl -X GET http://localhost:8080/api/calls
```

## Test Files

- **test_call.py** - Tests basic call creation
- **test_forward.py** - Tests call forwarding functionality
- **test_hold.py** - Tests hold/unhold functionality
- **test_call_ui.py** - Tests UI call controls with Playwright

## Docker Setup

### Using Docker Compose

```bash
# Start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

The `docker-compose.yml` includes:
- **pbx** - Asterisk PBX service
- **api** - Python API server with tests
- **ui** - Node.js UI application

## Troubleshooting

### Connection Refused Errors

**For pytest tests (using mock server):** 
- No action needed! The mock server is built-in and automatically used.
- If tests still fail, check that no other process is listening on port 8080.

**For manual testing with real server:**
- Ensure the API server is running on the configured BASE_URL
- Check firewall settings
- Verify configuration in `config/config.py`

### Playwright Browser Issues

```bash
# Install browser binaries
playwright install

# For Linux/WSL, install additional dependencies
playwright install-deps
```

### Import Errors

If you get import errors, ensure:
1. Virtual environment is activated
2. All dependencies are installed: `pip install -r requirements.txt`
3. Python path is correct: `which python` (should show venv path)

## Development

### Adding New Tests

1. Create test file in `api_testing/` or `ui_tests/`
2. Add `mock_api` fixture parameter to use mocked API:

```python
def test_new_feature(mock_api):
    response = requests.post(f"{BASE_URL}/api/endpoint", json={...})
    assert response.status_code == 200
```

### Extending the Mock Server

Edit `conftest.py` `mock_api` fixture or `mock_server.py` to add new endpoints.

## Performance Notes

- Tests run very fast thanks to mock API (~2 seconds for all API tests)
- UI tests require browser automation (slower)
- Docker setup adds container startup time (~30 seconds)

## License

Proprietary - AngelPBX VoIP Automation
