import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class SlowCalculatorPage:

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.url: str = (
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html"
        )
        self.delay_input: tuple[str, str] = (By.CSS_SELECTOR, "#delay")
        self.result_screen: tuple[str, str] = (By.CSS_SELECTOR, ".screen")
        self.spinner: tuple[str, str] = (By.CSS_SELECTOR, "#spinner")

    @allure.step("Открыть страницу медленного калькулятора")
    def open(self) -> None:
        self.driver.get(self.url)

    @allure.step("Установить задержку калькулятора в {seconds} сек.")
    def set_delay(self, seconds: int) -> None:
        delay_element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.delay_input)
        )
        delay_element.clear()
        delay_element.send_keys(str(seconds))

    @allure.step("Нажать на кнопку калькулятора: '{text}'")
    def click_button(self, text: str) -> None:
        button_locator: tuple[str, str] = (
            By.XPATH,
            f"//span[text()='{text}']",
        )
        button_element = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(button_locator)
        )
        button_element.click()

    @allure.step("Получить итоговый результат на экране калькулятора")
    def get_result(self, timeout: int = 15) -> str:
        WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(self.spinner)
        )
        return str(self.driver.find_element(*self.result_screen).text)
