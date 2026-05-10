from selenium import webdriver
from selenium.webdriver.common.by import By

import pytest


# Fixture intermedio: devuelve el driver ya logueado
@pytest.fixture
def driver_logged(login_in_driver):
    driver = login_in_driver
    return driver



# 1. Validar título de la aplicación y de la página de inventario
def test_inventory_title(driver_logged):
    # Título global de la aplicación (pestaña del navegador)
    titulo_app = driver_logged.title
    assert titulo_app == "Swag Labs", "El titulo de la pagina a la que se accede no es correcto"

    # Título específico de la página de inventario
    titulo_pagina = driver_logged.find_element(By.CLASS_NAME, "title").text
    assert titulo_pagina == "Products"


# 2. Validar presencia de productos
def test_productos_visibles(driver_logged):
    productos = driver_logged.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0

# 3. Validar que elementos importantes de la pagina (menu,filtros esten presentes)

def test_ui_elements(driver_logged):
    # Validamos que el menú hamburguesa esté presente
    menu = driver_logged.find_element(By.ID, "react-burger-menu-btn")
    assert menu.is_displayed(), "El icono del menu no esta presente en la pagina"

    # Validamos que el filtro de productos esté presente
    filtro = driver_logged.find_element(By.CLASS_NAME, "product_sort_container")
    assert filtro.is_displayed(), "El filtro del catalogo no esta presente en la pagina"


# 4 Listar nombre y precio del primero
def test_ui_elements(driver_logged):
    productos = driver_logged.find_elements(By.CLASS_NAME, "inventory_item")
    nombre = productos[0].find_element(By.CLASS_NAME, "inventory_item_name").text
    precio = productos[0].find_element(By.CLASS_NAME, "inventory_item_price").text
    print(f"Primer producto: {nombre} - {precio}")
    assert nombre != "" and precio != ""
  


