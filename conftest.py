import pytest

@pytest.fixture
def posts_data():
    return {
        "title": "Mi primer posteo",
        "body": "Contenido del primer posteo",
        "userId": 1 
    }

@pytest.fixture
def users_data():
    return {
        "name": "Maria Narvaez", 
        "username": "mariach",
        "email": "mari.vi1992.mina@gmail.com"
    }

def pytest_html_report_title(report):
    report.title = "REPORT TEST API JSONPLACEHOLDER - POST"