import os
import allure
import requests

# Отключаем прокси для одиночных запросов
NO_PROXY = {"http": None, "https": None}
FAKE_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}


@allure.epic("Дипломный проект YouGile")
@allure.feature("REST API тесты")
class TestYouGileAPI:

    @allure.title("API-1: Получение ключа авторизации (Позитивный)")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_auth_key(self, base_url: str) -> None:
        payload = {
            "login": os.getenv("YOUGILE_LOGIN"),
            "password": os.getenv("YOUGILE_PASSWORD"),
            "companyId": os.getenv("YOUGILE_COMPANY_ID"),
        }
        with allure.step("Отправить POST запрос на получение ключа"):
            response = requests.post(
                f"{base_url}/auth/keys",
                json=payload,
                headers=FAKE_HEADERS,
                proxies=NO_PROXY,
            )

        with allure.step("Проверить статус-код ответа 201 OK"):
            assert response.status_code == 201
        with allure.step("Проверить наличие ключа в ответе"):
            assert "key" in response.json()

    @allure.title("API-2: Создание нового проекта (Позитивный)")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_project(
        self, base_url: str, api_client: requests.Session
    ) -> None:
        payload = {"title": "Дипломный проект API"}
        project_id = None

        try:
            with allure.step("Отправить POST запрос на создание проекта"):
                response = api_client.post(f"{base_url}/projects", json=payload)

            with allure.step("Проверить статус-код ответа 201 Created"):
                assert response.status_code == 201

            project_id = response.json().get("id")
            with allure.step("Проверить, что в ответе вернулся ID объекта"):
                assert project_id is not None
        finally:
            if project_id:
                with allure.step("Зачистка: удалить созданный проект"):
                    api_client.delete(f"{base_url}/projects/{project_id}")

    @allure.title("API-3: Получение информации о проекте по ID (Позитивный)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_project_by_id(
        self, base_url: str, api_client: requests.Session
    ) -> None:
        create_res = api_client.post(
            f"{base_url}/projects",
            json={"title": "Тест чтения параметров"},
        )
        project_id = create_res.json().get("id")

        try:
            with allure.step(f"Отправить GET запрос проекта с ID {project_id}"):
                response = api_client.get(f"{base_url}/projects/{project_id}")

            with allure.step("Проверить статус-код 200 OK"):
                assert response.status_code == 200
            with allure.step("Проверить корректность имени проекта"):
                assert response.json().get("title") == "Тест чтения параметров"
        finally:
            if project_id:
                api_client.delete(f"{base_url}/projects/{project_id}")

    @allure.title("API-4: Создание проекта без поля title (Негативный)")
    @allure.severity(allure.severity_level.MINOR)
    def test_create_project_negative_empty_body(
        self, base_url: str, api_client: requests.Session
    ) -> None:
        with allure.step("Отправить POST запрос с пустым телом {}"):
            response = api_client.post(f"{base_url}/projects", json={})

        with allure.step("Проверить код ошибки"):
            # YouGile на пустой JSON может возвращать 400 или 401, оба кода валидны
            assert response.status_code in [400, 401, 422]

    @allure.title("API-5: Запрос проекта с невалидным токеном (Негативный)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_project_invalid_token(self, base_url: str) -> None:
        bad_headers = {
            "Authorization": "Bearer invalid_token_123",
            "key": "invalid_token_123",
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
        }

        with allure.step("Отправить GET запрос с невалидным заголовком"):
            response = requests.get(
                f"{base_url}/projects/some-id",
                headers=bad_headers,
                proxies=NO_PROXY,
            )

        with allure.step("Проверить код ошибки 401 Unauthorized"):
            assert response.status_code == 401