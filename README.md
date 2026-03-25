# 🕷️ Web Scraper & Price Tracker (Competitive Intelligence)

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Web Scraping](https://img.shields.io/badge/Web%20Scraping-BeautifulSoup4-orange.svg)
![Data Extraction](https://img.shields.io/badge/Data%20Extraction-Requests-green.svg)
![Pandas](https://img.shields.io/badge/Data-Pandas-150458.svg)

## 📌 Visión General
Este proyecto es un motor de extracción de datos automatizado (Web Scraper) diseñado para Inteligencia Competitiva. Permite escanear catálogos de productos en línea, extraer información clave (títulos, precios, disponibilidad) y estructurarla en una base de datos relacional para su análisis.

El objetivo de negocio es automatizar el monitoreo de precios de la competencia, eliminando la recolección manual de datos y habilitando estrategias de *Dynamic Pricing*.

## 🚀 Arquitectura del Motor de Extracción

* **1. Peticiones HTTP (`requests`):** Conexión programática a los servidores web objetivo para descargar el código fuente (HTML) eludiendo bloqueos básicos.
* **2. Parseo y Navegación del DOM (`BeautifulSoup4`):** Análisis estructural del documento web para localizar nodos específicos (etiquetas, clases e identificadores) que contienen la información de valor.
* **3. Limpieza de Datos al Vuelo:** Transformación de cadenas de texto crudas (ej. remoción de símbolos de moneda, caracteres especiales) a tipos de datos numéricos flotantes listos para el cálculo.
* **4. Estructuración y Exportación (`pandas`):** Consolidación de los datos extraídos en un *DataFrame*, ordenamiento por valor y exportación automatizada a formatos tabulares (Excel/CSV).

## 💡 Impacto de Negocio
Demuestra la capacidad técnica para construir fuentes de datos desde cero cuando no existen APIs oficiales disponibles, una habilidad crítica para la ingesta de datos en plataformas de Business Intelligence y el monitoreo del mercado en tiempo real.
