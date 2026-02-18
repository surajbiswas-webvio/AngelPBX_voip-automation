"""
Standalone mock API server for testing AngelPBX VoIP automation.
Can be run independently or used with pytest fixtures.
"""
from flask import Flask, request, jsonify
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))
from config.config import API_TIMEOUT

app = Flask(__name__)

# Mock call storage
_calls = {}
_next_call_id = 1


@app.route("/api/call", methods=["POST"])
def make_call():
    """Create a new call."""
    global _next_call_id
    
    data = request.get_json()
    call_id = f"call_{_next_call_id}"
    _next_call_id += 1
    
    _calls[call_id] = {
        "from": data.get("from"),
        "to": data.get("to"),
        "status": "active",
        "on_hold": False
    }
    
    print(f"[+] Created call: {call_id} from {data.get('from')} to {data.get('to')}")
    return jsonify({"call_id": call_id, "status": "connected"}), 200


@app.route("/api/forward/<call_id>", methods=["POST"])
def forward_call(call_id):
    """Forward a call to another extension."""
    data = request.get_json()
    
    if call_id not in _calls:
        return jsonify({"error": "call not found"}), 404
    
    _calls[call_id]["forwarded_to"] = data.get("to")
    print(f"[+] Forwarded call {call_id} to {data.get('to')}")
    return jsonify({"status": "forwarded", "to": data.get("to")}), 200


@app.route("/api/hold/<call_id>", methods=["POST"])
def hold_call(call_id):
    """Put a call on hold."""
    if call_id not in _calls:
        return jsonify({"error": "call not found"}), 404
    
    _calls[call_id]["on_hold"] = True
    print(f"[+] Put call {call_id} on hold")
    return jsonify({"status": "on_hold"}), 200


@app.route("/api/unhold/<call_id>", methods=["POST"])
def unhold_call(call_id):
    """Resume a call from hold."""
    if call_id not in _calls:
        return jsonify({"error": "call not found"}), 404
    
    _calls[call_id]["on_hold"] = False
    print(f"[+] Resumed call {call_id} from hold")
    return jsonify({"status": "active"}), 200


@app.route("/api/calls", methods=["GET"])
def list_calls():
    """List all active calls."""
    return jsonify({"calls": _calls}), 200


@app.route("/api/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({"status": "healthy", "timestamp": ""}), 200


@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors."""
    return jsonify({"error": "endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors."""
    return jsonify({"error": "internal server error"}), 500


if __name__ == "__main__":
    print("=" * 60)
    print("AngelPBX VoIP Mock API Server")
    print("=" * 60)
    print("Starting server on http://localhost:8080")
    print("Endpoints:")
    print("  POST   /api/call              - Create a new call")
    print("  POST   /api/forward/<id>      - Forward a call")
    print("  POST   /api/hold/<id>         - Put call on hold")
    print("  POST   /api/unhold/<id>       - Resume call from hold")
    print("  GET    /api/calls             - List all calls")
    print("  GET    /api/health            - Health check")
    print("=" * 60)
    print("Press CTRL+C to stop\n")
    
    app.run(host="localhost", port=8080, debug=False)
