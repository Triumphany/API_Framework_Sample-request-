import requests
import pytest
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from utils import config
from utils.logger import logger


class TestUsersAPI:

    def test_get_users(self):
        response = requests.get(f"{config.BASE_URL}/users")
        logger.info(f"GET /users response: {response.json()}")
        assert response.status_code == 200
        assert "data" in response.json()

    def test_register_user(self):
        payload = {
            "email": "eve.holt@reqres.in",
            "password": "pistol"
        }
        response = requests.post(f"{config.BASE_URL}/register",headers=config.HEADERS, data=payload)
        logger.info(f"POST /register request: {payload}")
        logger.info(f"POST /register response: {response.json()}")
        assert response.status_code == 200
        assert "id" in response.json() or "token" in response.json()

    def test_login_user(self):
        payload = {
            "email": "eve.holt@reqres.in",
            "password": "cityslicka"
        }
        response = requests.post(f"{config.BASE_URL}/login",headers=config.HEADERS, data=payload)
        logger.info(f"POST /login request: {payload}")
        logger.info(f"POST /login response: {response.json()}")
        assert response.status_code == 200
        assert "token" in response.json()

    def test_update_user(self):
        payload = {
            "name": "morphous"
        }
        response = requests.put(f"{config.BASE_URL}/users/2",headers=config.HEADERS, data=payload)
        logger.info(f"PUT /users/2 request: {payload}")
        logger.info(f"PUT /users/2 response: {response.json()}")
        assert response.status_code == 200
        assert response.json()["name"] == "morphous"