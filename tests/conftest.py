import time
import requests
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    yield driver
    driver.quit()


@pytest.fixture(scope="session")
def account():
    timestr = int(time.time()*1000)
    email = f"john{timestr}@doe.example"
    password = 'Xq7$Lm2#Rt9'
    payload = {
        "first_name": "Joni",
        "last_name": "Zhu",
        "address": {
            "street": "Street 1",
            "house_number": "12",
            "city": "City",
            "state": "State",
            "country": "Country",
            "postal_code": "1234AA"
        },
        "phone": "0987654321",
        "dob": "1970-01-01",
        "password": password,
        "email": email
    }
    response = requests.post(
        url='https://api.practicesoftwaretesting.com/users/register',
        json=payload
    )
    assert response.status_code == 201, response.text
    creds = {'email':email, 'password':password}
    return creds
