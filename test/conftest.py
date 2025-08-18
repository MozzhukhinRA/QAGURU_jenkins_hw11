import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selene import browser
from selene.support.shared import config

import attach_utils


@pytest.fixture(scope='function')  # Лучше 'function', чем 'session' (изолированные тесты)
def setup_browser(request):
    # Настройки ChromeOptions
    driver_options = Options()
    driver_options.page_load_strategy = 'eager'
    driver_options.add_argument("--window-size=1920,1080")
    driver_options.add_argument("--disable-notifications")

    # Если нужно подключаться к Selenoid
    browser_version = request.config.getoption("--browser_version", default="100.0")  # Дефолтная версия
    selenoid_capabilities = {
        "browserName": "chrome",
        "browserVersion": browser_version,
        "selenoid:options": {
            "enableVNC": True,
            "enableVideo": True,
            "enableLog": True
        }
    }
    driver_options.capabilities.update(selenoid_capabilities)

    # Инициализация удалённого драйвера (Selenoid)
    driver = webdriver.Remote(
        command_executor=f"https://{os.getenv('LOGIN')}:{os.getenv('PASSWORD')}@selenoid.autotests.cloud/wd/hub",
        options=driver_options
    )

    # Настройка Selene
    config.driver = driver
    config.base_url = "https://demoqa.com/automation-practice-form"  # Пример базового URL
    config.timeout = 10  # Таймаут по умолчанию

    yield browser

    # Прикрепление артефактов
    attach_utils.add_screenshot(browser)
    attach_utils.add_logs(browser)
    attach_utils.add_html(browser)
    attach_utils.add_video(browser)

    # Закрытие браузера
    browser.quit()