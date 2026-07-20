import allure
import pytest
from calculator_page import SlowCalculatorPage
from selenium import webdriver
from selenium.webdriver.remote.webdriver import WebDriver


@pytest.fixture
def driver() -> WebDriver:  # type: ignore
    chrome_driver = webdriver.Chrome()
    chrome_driver.maximize_window()
    yield chrome_driver
    chrome_driver.quit()


@allure.title("Проверка работы медленного калькулятора с задержкой")
@allure.description(
    "Тест устанавливает задержку обработки, выполняет операцию 7 + 8 "
    "и ожидает правильного отображения результата 15 на экране."
)
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.NORMAL)
def test_slow_calculator(driver: WebDriver) -> None:
    page = SlowCalculatorPage(driver)

    page.open()
    page.set_delay(45)
    page.click_button("7")
    page.click_button("+")
    page.click_button("8")
    page.click_button("=")

    result: str = page.get_result(timeout=50)

    with allure.step("Проверить, что итоговый результат на экране равен 15"):
        assert result == "15", (
            f"Ожидался результат 15, но калькулятор показал: {result}"
        )
