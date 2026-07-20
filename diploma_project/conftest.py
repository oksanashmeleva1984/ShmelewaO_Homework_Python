import os
import pytest
import requests
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver

load_dotenv()


@pytest.fixture(scope="session")
def base_url() -> str:
    """Возвращает URL из файла .env (https://ru.yougile.com/api-v2)."""
    return str(os.getenv("YOUGILE_URL"))


@pytest.fixture(scope="session")
def api_token() -> str:
    """Возвращает токен авторизации YouGile API."""
    return str(os.getenv("YOUGILE_TOKEN"))


@pytest.fixture(scope="session")
def api_client(api_token: str) -> "requests.Session":
    """Создает сессию Requests для API-тестов с комбинированной авторизацией YouGile."""
    session = requests.Session()
    # Принудительно отключаем прокси внутри Python для стабильности
    session.trust_env = False
    
    # Отправляем токен всеми способами, которые понимает сервер YouGile
    session.headers.update(
        {
            "Authorization": f"Bearer {api_token}",
            "key": api_token,
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        }
    )
    yield session
    session.close()


@pytest.fixture
def driver() -> WebDriver:
    """Создает драйвер браузера Chrome с обходом блокировок и неявным ожиданием."""
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument("--maximize-window")
    
    # Флаги маскировки Selenium под обычного пользователя
    chrome_options.add_argument("--incognito")  # Режим инкогнито без кэша прокси
    chrome_options.add_argument("--disable-blink-features=AutomationControlled")
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    chrome_driver = webdriver.Chrome(options=chrome_options)
    
    # Скрипт очищает navigator.webdriver, чтобы сайт не видел автоматизацию
    chrome_driver.execute_cdp_cmd("Page.addScriptToEvaluateOnNewDocument", {
        "source": "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
    })
    
    chrome_driver.implicitly_wait(10)
    yield chrome_driver
    chrome_driver.quit()
