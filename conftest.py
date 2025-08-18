import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selene import browser
from selene.support.shared import config
import attach_utils

# Добавляем кастомные параметры командной строки
def pytest_addoption(parser):
    parser.addoption(
        "--browser_version",
        action="store",
        default="100.0",
        help="Версия браузера для запуска тестов"
    )
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Имя браузера для запуска тестов"
    )

# Фикстура для браузера
@pytest.fixture(scope="function")
def setup_browser(request):
    config._reset_driver = False

    browser_version = request.config.getoption("--browser_version")
    browser_name = request.config.getoption("--browser")

    options = Options()
    options.page_load_strategy = "eager"
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--disable-notifications")

    # Настройка Selenoid
    capabilities = {
        "browserName": browser_name,
        "browserVersion": browser_version,
        "selenoid:options": {
            "enableVNC": True,
            "enableVideo": True,
            "enableLog": True
        },
    }
    options.capabilities.update(capabilities)

    driver = webdriver.Remote(
        command_executor=f"https://{os.getenv('LOGIN')}:{os.getenv('PASSWORD')}@selenoid.autotests.cloud/wd/hub",
        options=options
    )

    # Настройка Selene
    config.driver = driver
    config.base_url = "https://demoqa.com"
    config.timeout = 10

    yield browser

    # Сбор артефактов
    attach_utils.add_screenshot(browser)
    attach_utils.add_logs(browser)
    attach_utils.add_html(browser)
    attach_utils.add_video(browser)

    # Закрытие драйвера
    driver.quit()
