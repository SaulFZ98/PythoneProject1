from sys import exception

from selenium.common import TimeoutException
from selenium.webdriver.support.wait import  WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class BaseActions:
    def __init__(self, driver):
        self.driver = driver


    def load(self,url):
        try:
            self.driver.get(url)
            self.driver.maximize_window()
        except Exception as ex:
            print(f"Page not found {url}: {ex}")

    def escribir_texto(self, xpath, texto, tiempo=10):

        try:
            elemento = WebDriverWait(self.driver, tiempo).until(
                EC.presence_of_element_located((By.XPATH, xpath))
            )
            self.driver.execute_script("arguments[0].scrollIntoView();", elemento)
            elemento.clear()
            elemento.send_keys(texto)
        except TimeoutException:
            print(f"TimeoutException: No se encontró el elemento {xpath}")
        except Exception as ex:
            print(f"Error al escribir en el elemento {xpath}: {ex}")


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


