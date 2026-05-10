from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest


def test_cart (login_in_driver):
    driver = login_in_driver

# 1. Agregar producto y ver el badge (el número 1)

    driver.find_elements(By.CLASS_NAME, "btn_inventory")[0].click()

    #Verificamos el contador del carrito
    
    contador_cart = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
    assert contador_cart.text =="1", "La cantidad de productos no se agrego correctamente"
 

    # Obtener nombre del primer producto
    product_name = driver.find_elements(By.CLASS_NAME, "inventory_item_name")[0].text
    
   # Ir al carrito y hacer click

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
 
   #Obtener el nombre del producto en el carrito

    cart_item = driver.find_element(By.CLASS_NAME, "inventory_item_name").text



# 3. Verificamos que el producto aparece en el carrito
    assert cart_item == product_name, "El producto agregado no coincide"


  