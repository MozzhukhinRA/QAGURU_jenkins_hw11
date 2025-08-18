import os

def pytest_addoption(parser):
    parser.addoption(
        "--browser_version",
        action="store",
        default=os.getenv("BROWSER_VERSION", "100.0"),
        help="Версия браузера (CLI перекрывает env BROWSER_VERSION)"
    )
    parser.addoption(
        "--browser",
        action="store",
        default=os.getenv("BROWSER", "chrome"),
        help="Браузер: chrome|firefox"
    )
