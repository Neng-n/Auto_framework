# run.py

import pytest
import sys

if __name__ == "__main__":
    args = [
        "-v",
        "test_cases/"
    ]
    sys.exit(pytest.main(args))