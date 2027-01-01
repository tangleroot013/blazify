# main.py
from report import generate_report
from review import run_code_review

from config import load_config

if __name__ == "__main__":
    config = load_config("config.ini")
    issues = run_code_review(config["directory"], config["flake8_settings"])
    generate_report(issues)
