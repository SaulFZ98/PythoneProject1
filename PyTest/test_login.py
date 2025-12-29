import pytest
import allure
import time

from allure_commons.types import AttachmentType
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select
from Pages.Pages_objects.Login_Page import LoginPage


@pytest.fixture(scope="module")
def setup_Login():
    driver =webdriver.Chrome()
    print("sistema uno")
    yield driver
    print("saliendo del sistema uno")
    driver.quit()


@allure.feature("autenticaion")
@allure.story("Login exitoso")
def test_login(setup_Login):
    driver = setup_Login
    f = LoginPage(driver)
    with allure.step("Load browser"):
        f.load("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    with allure.step("Enter Credentials"):
        f.login("Admin","123")
    time.sleep(4)







