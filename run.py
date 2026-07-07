# run.py

import pytest
import sys
import os

if __name__ == "__main__":
    os.makedirs("reports/allure-results", exist_ok=True)
    
    args = [
        "-v",
        "--alluredir=reports/allure-results",
        "test_cases/"
    ]
    sys.exit(pytest.main(args))