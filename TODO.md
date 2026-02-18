# Code Review Fixes - TODO List

## Priority 1: Critical Issues
- [ ] 1. conftest.py - Fix global variables for test isolation
- [ ] 2. mock_server.py - Add thread safety for concurrent requests

## Priority 2: Medium Issues
- [ ] 3. test_hold.py - Remove time.sleep(2)
- [ ] 4. test_call.py - Use config values for extension numbers
- [ ] 5. test_forward.py - Use config values for extension numbers
- [ ] 6. test_call_ui.py - Fix duplicate fixture issue

## Priority 3: Minor Issues
- [ ] 7. config/config.py - Add validation for required config values
- [ ] 8. requirements.txt - Add pytest-xdist for parallel testing

## Completed
- [ ] Code review completed
