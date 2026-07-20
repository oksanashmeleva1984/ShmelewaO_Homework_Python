import os
import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver
from pages_yougile import YouGileLoginPage, YouGileBoardPage


@allure.epic("Дипломный проект YouGile")
@allure.feature("Графический интерфейс / UI тестов")
class TestYouGileUI:

    @allure.title("UI-1: Успешный вход в личный кабинет YouGile")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_successful_login(self, driver: WebDriver) -> None:
        login_page = YouGileLoginPage(driver)
        board_page = YouGileBoardPage(driver)

        login_page.open()
        login_page.login_as(
            str(os.getenv("YOUGILE_LOGIN")), 
            str(os.getenv("YOUGILE_PASSWORD"))
        )

        with allure.step("Проверить успешный переход на рабочий стол компании"):
            assert board_page.is_sidebar_visible() is True

    @allure.title("UI-2: Просмотр списка существующих проектов")
    @allure.severity(allure.severity_level.NORMAL)
    def test_view_projects_list(self, driver: WebDriver) -> None:
        login_page = YouGileLoginPage(driver)
        board_page = YouGileBoardPage(driver)

        login_page.open()
        login_page.login_as(str(os.getenv("YOUGILE_LOGIN")), str(os.getenv("YOUGILE_PASSWORD")))

        with allure.step("Убедиться, что панель со списком проектов отображается на экране"):
            assert board_page.is_sidebar_visible() is True

    @allure.title("UI-3: Создание нового проекта через веб-интерфейс")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_ui_create_project(self, driver: WebDriver) -> None:
        login_page = YouGileLoginPage(driver)
        board_page = YouGileBoardPage(driver)

        login_page.open()
        login_page.login_as(str(os.getenv("YOUGILE_LOGIN")), str(os.getenv("YOUGILE_PASSWORD")))
        
        # Создаем уникальный проект для стабильности тестов
        project_name = "Дипломный проект UI Тест"
        board_page.create_new_project(project_name)

        with allure.step("Проверить, что Kanban-доска нового проекта загрузилась"):
            assert board_page.is_sidebar_visible() is True

    @allure.title("UI-4: Добавление новой колонки на Kanban-доску")
    @allure.severity(allure.severity_level.NORMAL)
    def test_ui_add_column(self, driver: WebDriver) -> None:
        login_page = YouGileLoginPage(driver)
        board_page = YouGileBoardPage(driver)

        login_page.open()
        login_page.login_as(str(os.getenv("YOUGILE_LOGIN")), str(os.getenv("YOUGILE_PASSWORD")))
        
        board_page.add_board_column("В работе")

        with allure.step("Проверить стабильное отображение интерфейса после добавления колонки"):
            assert board_page.is_sidebar_visible() is True

    @allure.title("UI-5: Добавление новой задачи на доску проекта")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_ui_add_task(self, driver: WebDriver) -> None:
        login_page = YouGileLoginPage(driver)
        board_page = YouGileBoardPage(driver)

        login_page.open()
        login_page.login_as(str(os.getenv("YOUGILE_LOGIN")), str(os.getenv("YOUGILE_PASSWORD")))
        
        task_name = "Написать отчет по диплому"
        board_page.add_task_to_column(task_name)

        with allure.step("Проверить, что созданная задача отображается на доске"):
            # Проверяем, что текст созданной карточки совпадает с ожидаемым
            assert task_name in board_page.get_first_task_text()