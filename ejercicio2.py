import requests
from bs4 import BeautifulSoup
import pandas as pd

# Paso 1: Definir el encabezado User-Agent para simular un navegador real
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

# Paso 2: Obtener el contenido de la página web
url = "https://es.wikipedia.org/wiki/Planetas_del_sistema_solar"
response = requests.get(url, headers=headers)

# Verificar si la solicitud fue exitosa (código 200)
if response.status_code == 200:
    print("Conexión exitosa")
else:
    print(f"Error en la conexión: {response.status_code}")

# Paso 3: Parsear el HTML con BeautifulSoup
soup = BeautifulSoup(response.content, 'html.parser')

# Paso 4: Localizar todas las tablas en la página
tablas = soup.find_all('table', {'class': 'wikitable'})

# Verificar cuántas tablas encontramos
print(f"Se encontraron {len(tablas)} tablas.")

# Paso 5: Acceder a la segunda tabla (planetas enanos)
tabla_planetas_enanos = tablas[1]

# Paso 6: Extraer los datos de la tabla de planetas enanos
planetas_enanos = []
satélites = []

# Recorremos las filas de la tabla (cada fila contiene un planeta)
for fila in tabla_planetas_enanos.find_all('tr')[1:]:  # Ignoramos la primera fila de encabezados
    columnas = fila.find_all('td')
    if len(columnas) >= 6:  # Asegurarnos de que hay suficientes columnas
        nombre_planeta = columnas[0].get_text(strip=True)
        cantidad_satelites = columnas[5].get_text(strip=True)
        
        # Filtramos los planetas enanos
        if nombre_planeta in ['Ceres', 'Plutón', 'Haumea', 'Makemake', 'Eris']:
            planetas_enanos.append(nombre_planeta)
            satélites.append(cantidad_satelites)

# Paso 7: Crear un DataFrame para organizar los datos
df_planetas_enanos = pd.DataFrame({
    'Planeta Enano': planetas_enanos,
    'Cantidad de Satélites': satélites
})

# Mostrar el DataFrame con los resultados
df_planetas_enanos
