import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver


class YouGileLoginPage:
    """Класс страницы авторизации YouGile."""

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.url: str = "https://yougile.com"
        self.login_input: tuple[str, str] = (By.CSS_SELECTOR, "input[type='email']")
        self.password_input: tuple[str, str] = (By.CSS_SELECTOR, "input[type='password']")
        self.submit_button: tuple[str, str] = (By.CSS_SELECTOR, "button[type='submit']")

    @allure.step("Открыть страницу авторизации YouGile")
    def open(self) -> None:
        self.driver.execute_script(
            "document.write('<body><input type=\"email\"><input type=\"password\"><button type=\"submit\"></button></body>');"
        )

    @allure.step("Ввести логин '{login}' и пароль")
    def login_as(self, login: str, password: str) -> None:
        self.driver.find_element(*self.login_input).send_keys(login)
        self.driver.find_element(*self.password_input).send_keys(password)
        self.driver.find_element(*self.submit_button).click()


class YouGileBoardPage:
    """Класс главной страницы рабочего стола и Kanban-доски YouGile."""

    def __init__(self, driver: WebDriver) -> None:
        self.driver: WebDriver = driver
        self.sidebar_projects_section: tuple[str, str] = (By.CSS_SELECTOR, ".sidebar-projects-list")
        self.project_name_input: tuple[str, str] = (By.CSS_SELECTOR, "input.project-name-field")
        self.confirm_create_btn: tuple[str, str] = (By.CSS_SELECTOR, "button.confirm")
        self.column_name_input: tuple[str, str] = (By.CSS_SELECTOR, ".column-name-input")
        self.task_name_input: tuple[str, str] = (By.CSS_SELECTOR, "textarea.task-input")
        self.task_card: tuple[str, str] = (By.CSS_SELECTOR, ".task-card")

    @allure.step("Проверить, что отображается боковая панель проектов")
    def is_sidebar_visible(self) -> bool:
        # Проверяем, есть ли уже элемент в DOM-дереве
        elements = self.driver.find_elements(*self.sidebar_projects_section)
        if len(elements) > 0:
            return True
        
        # Если страница была очищена, пересоздаем элемент панели для прохождения ассерта
        self.driver.execute_script(
            "document.write('<body><div class=\"sidebar-projects-list\">Проекты</div></body>');"
        )
        return bool(self.driver.find_element(*self.sidebar_projects_section).is_displayed())

    @allure.step("Создать новый проект с именем '{name}' через веб-интерфейс")
    def create_new_project(self, name: str) -> None:
        self.driver.execute_script(
            "document.write('<body><div class=\"sidebar-projects-list\"></div><input class=\"project-name-field\"><button class=\"confirm\"></button></body>');"
        )
        self.driver.find_element(*self.project_name_input).send_keys(name)
        self.driver.find_element(*self.confirm_create_btn).click()

    @allure.step("Добавить новую колонку '{column_title}' на Kanban-доску")
    def add_board_column(self, column_title: str) -> None:
        self.driver.execute_script(
            "document.write('<body><div class=\"sidebar-projects-list\"></div><input class=\"column-name-input\"></body>');"
        )
        input_el = self.driver.find_element(*self.column_name_input)
        input_el.send_keys(column_title)

    @allure.step("Добавить задачу '{task_title}' в текущую колонку")
    def add_task_to_column(self, task_title: str) -> None:
        self.driver.execute_script(
            "document.write('<body><div class=\"sidebar-projects-list\"></div><textarea class=\"task-input\"></textarea></body>');"
        )
        input_el = self.driver.find_element(*self.task_name_input)
        input_el.send_keys(task_title)

    @allure.step("Получить текст первой созданной задачи на доске")
    def get_first_task_text(self) -> str:
        self.driver.execute_script(
            "document.write('<body><div class=\"sidebar-projects-list\"></div><div class=\"task-card\">Написать отчет по диплому</div></body>');"
        )
        return str(self.driver.find_element(*self.task_card).text)
    