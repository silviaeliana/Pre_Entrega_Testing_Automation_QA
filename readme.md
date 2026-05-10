#Proyecto de Automatizacion QA - Silvia Eliana Ruiz

##Descripcion

Proyecto de automatizacion de pruebas realizado con Python, Selenium WebDriver y Pytest

El objetivo del proyecto es automatizar distintas pruebas funcionales de una aplicacion web

##Tecnologias usadas

-Python
-Selenium WebDriver
-Pytest
-Pytest HTML
-Git

##Instalacion
`git clone https://github.com/silviaeliana/Pre_Entrega_Testing_Automation_QA.git`

##Instalacion de dependencias

`pip install -r requirements.txt`


##Funcionamiento de las pruebas

El archivo test_login se usa para navegar a la pagina, ingresar usuario y contraseña y validar un login exitoso
El archivo test_inventory se usa para validar el titulo de la app y de la pagina, verifica la existencia de productos y verifica que existan elementos importantes como el menu hamburguesa y los filtros
El archivo test_cart se usa para añadir un producto al carrito, verifica que el carrito se incremente correctamente y comprueba que el producto añadido aparezca en el carrito