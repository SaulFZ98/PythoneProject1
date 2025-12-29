from Pages.Actions.Base_Actions import BaseActions


class LoginPage(BaseActions):
    Usuario = "//input[@name='username']"
    Password = "//input[@type='password']"
    Click = "//button[@type='submit']"
    tipo = "xpath"

    def login(self,usuario,password,tiempo=10):
        self.escribir_texto(self.Usuario,usuario,tiempo)
        self.escribir_texto(self.Password,password,tiempo)

