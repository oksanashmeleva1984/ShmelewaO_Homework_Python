import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait


class LoginPage:

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.url: str = "https://saucedemo.com"
        self.username_input: tuple[str, str] = (By.CSS_SELECTOR, "#user-name")
        self.password_input: tuple[str, str] = (By.CSS_SELECTOR, "#password")
        self.login_button: tuple[str, str] = (By.CSS_SELECTOR, "#login-button")

    @allure.step("Открыть главную страницу магазина")
    def open(self) -> None:
        self.driver.get(self.url)

    @allure.step("Авторизоваться под пользователем {username}")
    def login(self, username: str, password: str) -> None:
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.username_input)
        )
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.login_button).click()


class InventoryPage:

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.cart_link: tuple[str, str] = (
            By.CSS_SELECTOR,
            ".shopping_cart_link",
        )

    @allure.step("Добавить товар '{item_name}' в корзину")
    def add_to_cart(self, item_name: str) -> None:
        add_button_xpath: str = (
            f"//div[text()='{item_name}']"
            "/ancestor::div[@class='inventory_item']//button"
        )
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, add_button_xpath))
        )
        self.driver.find_element(By.XPATH, add_button_xpath).click()

    @allure.step("Перейти в корзину покупок")
    def go_to_cart(self) -> None:
        self.driver.find_element(*self.cart_link).click()


class CartPage:

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.checkout_button: tuple[str, str] = (By.CSS_SELECTOR, "#checkout")
        self.cart_item_name: tuple[str, str] = (
            By.CSS_SELECTOR,
            ".inventory_item_name",
        )

    @allure.step("Получить список наименований товаров в корзине")
    def get_item_names(self) -> list[str]:
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.cart_item_name)
        )
        elements = self.driver.find_elements(*self.cart_item_name)
        return [el.text for el in elements]

    @allure.step("Нажать кнопку оформления заказа (Checkout)")
    def click_checkout(self) -> None:
        self.driver.find_element(*self.checkout_button).click()


class CheckoutPage:

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.first_name_input: tuple[str, str] = (
            By.CSS_SELECTOR,
            "#first-name",
        )
        self.last_name_input: tuple[str, str] = (By.CSS_SELECTOR, "#last-name")
        self.postal_code_input: tuple[str, str] = (
            By.CSS_SELECTOR,
            "#postal-code",
        )
        self.continue_button: tuple[str, str] = (By.CSS_SELECTOR, "#continue")
        self.total_label: tuple[str, str] = (
            By.CSS_SELECTOR,
            ".summary_total_label",
        )

    @allure.step("Заполнить форму заказа персональными данными")
    def fill_checkout_form(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.first_name_input)
        )
        self.driver.find_element(*self.first_name_input).send_keys(first_name)
        self.driver.find_element(*self.last_name_input).send_keys(last_name)
        self.driver.find_element(*self.postal_code_input).send_keys(
            postal_code
            )
        self.driver.find_element(*self.continue_button).click()

    @allure.step("Получить итоговую стоимость заказа (Total Price)")
    def get_total_price(self) -> str:
        WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located(self.total_label)
        )
        return str(self.driver.find_element(*self.total_label).text)
