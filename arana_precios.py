# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 17:12:09 2026

@author: pablo
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd

print("🕷️ Despertando a la araña web...")

# 1. EL OBJETIVO
# Esta es una página de pruebas legal y diseñada específicamente para practicar Web Scraping
url_objetivo = "http://books.toscrape.com/"

print(f"🌐 Navegando hacia: {url_objetivo}")

# 2. LA DESCARGA (Hacer la petición HTTP)
# Le pedimos a Python que entre a la página y descargue todo el código fuente
respuesta = requests.get(url_objetivo)

# Validamos que la página nos haya dejado entrar (El código 200 significa "OK")
if respuesta.status_code == 200:
    print("✅ Conexión exitosa. Analizando el código HTML...")
    
    # 3. EL PARSEO (Convertir texto plano en algo que Python entienda)
    sopa = BeautifulSoup(respuesta.text, 'html.parser')
    
    # 4. LA CAZA DE DATOS
    # Buscamos todos los contenedores que tienen la clase 'product_pod' (ahí vive cada libro/producto)
    productos = sopa.find_all('article', class_='product_pod')
    
    print(f"📦 ¡Se encontraron {len(productos)} productos en la página principal!")
    
    lista_datos = []
    
    # Extraemos la información de cada producto uno por uno
    for item in productos:
        # El título está dentro de una etiqueta <h3> y luego una etiqueta <a>
        titulo = item.h3.a['title']
        
        # El precio está dentro de un párrafo con la clase 'price_color'
        precio_texto = item.find('p', class_='price_color').text
        # Limpiamos el texto para quitar el símbolo de la moneda y dejar solo el número
        precio_limpio = float(precio_texto.replace('£', '').replace('Â', '').strip())
        
        # Guardamos lo que encontramos en un diccionario
        lista_datos.append({
            "Producto": titulo,
            "Precio_Libras": precio_limpio
        })
        
    # 5. EL EXPORT (Convertir a formato corporativo)
    print("📊 Transformando los datos extraídos en una base de datos estructurada...")
    df = pd.DataFrame(lista_datos)
    
    # Ordenamos de mayor a menor precio para ver los más caros primero
    df = df.sort_values(by="Precio_Libras", ascending=False)
    
    nombre_archivo = "Catalogo_Extraido.xlsx"
    df.to_excel(nombre_archivo, index=False)
    
    print(f"💾 Misión cumplida. Datos guardados en: {nombre_archivo}")
    print("-" * 40)
    print("Top 3 productos más caros encontrados:")
    print(df.head(3))
    print("-" * 40)
    
else:
    print(f"❌ Error al conectar. Código de estado: {respuesta.status_code}")