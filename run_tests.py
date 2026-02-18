"""
Script to run tests with different options.
"""
import sys
import subprocess
from pathlib import Path

def run_tests(test_type="all", verbose=True):
    """Run tests based on type."""
    
    cmd = [sys.executable, "-m", "pytest"]
    
    if test_type == "api":
        cmd.extend(["api_testing/", "-v" if verbose else ""])
    elif test_type == "ui":
        cmd.extend(["ui_tests/", "-v" if verbose else ""])
    elif test_type == "all":
        cmd.extend(["api_testing/", "ui_tests/", "-v" if verbose else ""])
    else:
        cmd.extend([test_type, "-v" if verbose else ""])
    
    # Filter out empty strings
    cmd = [c for c in cmd if c]
    
    print(f"\n{'='*60}")
    print(f"Running: {' '.join(cmd)}")
    print(f"{'='*60}\n")
    
    return subprocess.run(cmd).returncode

if __name__ == "__main__":
    if len(sys.argv) > 1:
        exit_code = run_tests(sys.argv[1])
    else:
        exit_code = run_tests("all")
    
    sys.exit(exit_code)
