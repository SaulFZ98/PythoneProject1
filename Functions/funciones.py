import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import  expected_conditions as EC
from selenium.common import TimeoutException


class Funciones_globales:

    def __init__(self,driver):
        self.driver = driver

    def login(self, xpath, texto, tiempo):
        try:

            self.driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
            self.driver.maximize_window()
            user_input = WebDriverWait(self.driver,5).until(EC.presence_of_element_located((By.XPATH, xpath)))
            self.driver.execute_script("arguments[0].scrollIntoView();",user_input)
            user_input.clear()
            user_input.send_keys(texto)
            time.sleep(4)

        except TimeoutException as ex:
            print(ex.msg)
            print("TimeoutException: Elemento no se encontro " + xpath)


    def click(self, tipo,selector, tiempo):
        localizadores ={
            "xpath": By.XPATH,
            "id": By.ID,
            "name": By.NAME,
            "css": By.CSS_SELECTOR,
            "class":By.CLASS_NAME
        }

        try:
            if tipo not in localizadores:
                 raise ValueError(f"Tipo de selector no soportado: {tipo}")

            by = localizadores[tipo]
            val =WebDriverWait(self.driver,5).until(EC.presence_of_element_located((by, selector)))
            self.driver.execute_script("arguments[0].scrollIntoView();",val)
            val.click()

        except TimeoutException as ex:
            print(ex.msg)
            print("TimeoutException: Elemento no se encontro " + selector)

