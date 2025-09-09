from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
import time

# Configurar el driver de Chrome
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# 1. Abrir el sitio web
driver.get("https://www.demoblaze.com/index.html")

# 2. Esperar a que la página cargue completamente
WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, "signin2")))

# 3. Ir a la página de registro
sign_up_button = driver.find_element(By.ID, "signin2")
sign_up_button.click()

# 4. Esperar a que cargue la página de registro
WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, "sign-username")))

# 5. Ingresar el nombre y apellido en el formato "NombreApellidoITSQMET"
name = "PabloDCITSQMET"
password = "Pablo123"  # Puedes poner la contraseña que desees

# Llenar el formulario de registro con espera explícita
username_field = WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable((By.ID, "sign-username"))
)
password_field = driver.find_element(By.ID, "sign-password")

username_field.send_keys(name)
password_field.send_keys(password)

# 6. Hacer clic en el botón de registro
register_button = driver.find_element(By.XPATH, "//button[text()='Sign up']")
register_button.click()

# 7. Esperar un momento para que se registre el usuario
WebDriverWait(driver, 20).until(EC.alert_is_present())

# 8. Confirmar si el registro fue exitoso
alert = driver.switch_to.alert
alert.accept()

# 9. Regresar a la página principal
driver.get("https://www.demoblaze.com/index.html")

# 10. Ir a la página de login (iniciar sesión)
login_button = driver.find_element(By.ID, "login2")
login_button.click()

# 11. Esperar a que cargue la página de login
WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, "login-username")))

# 12. Ingresar las credenciales (nombre y contraseña)
login_username_field = WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable((By.ID, "login-username"))
)
login_password_field = driver.find_element(By.ID, "login-password")

login_username_field.send_keys(name)
login_password_field.send_keys(password)

# 13. Hacer clic en el botón de login
login_submit_button = driver.find_element(By.XPATH, "//button[text()='Log in']")
login_submit_button.click()

# 14. Esperar un momento para que se inicie sesión
WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.ID, "nameofuser")))

# 15. Confirmar si el login fue exitoso
user_profile = driver.find_element(By.ID, "nameofuser")
print(f"Usuario {name} ha iniciado sesión correctamente.")

# 16. Cerrar el navegador
driver.quit()
