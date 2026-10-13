<img src="./imagenes/media/image11.png"
style="width:1.28125in;height:1.20833in" />

**DP-800 LAB 08**

**<u>Set up the sample database</u>**

-Usamos la BBDD

<img src="./imagenes/media/image22.png"
style="width:3.75in;height:0.58333in" />

-Creamos las tabla necesarias

<img src="./imagenes/media/image23.png"
style="width:4.38617in;height:6.09896in" />

-Insertamos datos de ejemplo

<img src="./imagenes/media/image4.png"
style="width:4.85938in;height:3.8423in" />

**<u>Install Data API Builder CLI</u>**

-Instalamos el CLI

<img src="./imagenes/media/image10.png"
style="width:5.97917in;height:0.89583in" />

-Verificamos

<img src="./imagenes/media/image12.png"
style="width:6.26772in;height:0.34722in" />

**<u>Create the initial configuration</u>**

-Creamos un nuevo directorio

<img src="./imagenes/media/image3.png"
style="width:6.26772in;height:0.34722in" />

-Inicializamos un archivo de configuración

<img src="./imagenes/media/image2.png"
style="width:6.26772in;height:1.20833in" />

-Verificamos la estructura de dab-config.json en el editor

<img src="./imagenes/media/image1.png"
style="width:5.16146in;height:3.81536in" />

**<u>Add entities for tables</u>**

-Agregamos la entidad categoría con el CLI

<img src="./imagenes/media/image24.png"
style="width:6.26772in;height:1.33333in" />

-Agregamos la entidad Product con lectura anónima

<img src="./imagenes/media/image15.png"
style="width:6.26772in;height:1.19444in" />

-Añadir gestión completa de datos con inicio de sesión

<img src="./imagenes/media/image13.png"
style="width:6.26772in;height:1.05556in" />

-Abrimos dab-config.json para ver los datos creados

<img src="./imagenes/media/image18.png"
style="width:2.48709in;height:6.53646in" />

**<u>Configure field mappings and relationships</u>**

-Modificamos dab-config.json para mapear los campos del producto

<img src="./imagenes/media/image21.png"
style="width:3.06693in;height:4.84896in" />

-Añadimos la relación inversa a la entidad Category, sustituyendo su
sección en dab-config.json

<img src="./imagenes/media/image14.png"
style="width:3.54167in;height:3.98958in" />

**<u>Add the view as a read-only entity</u>**

-Añadimos la vista usando la consola de comandos

<img src="./imagenes/media/image9.png"
style="width:6.26772in;height:1.48611in" />

-Verificamos que la entidad haya sido añadida correctamente

<img src="./imagenes/media/image7.png"
style="width:3.41003in;height:5.01528in" />

**<u>Test locally</u>**

-Seteamos la conexión como variable de entorno en .env

<img src="./imagenes/media/image16.png"
style="width:6.26772in;height:0.61111in" />

-Iniciamos Data Api Builder

<img src="./imagenes/media/image8.png"
style="width:6.26772in;height:5.84722in" />

-Abrimos el navegador y vamos a http://localhost:5000/api/Product para
probar la API

<img src="./imagenes/media/image19.png"
style="width:5.57813in;height:2.21078in" />

Vamos a http://localhost:5000/graphql para entrar al panel de GraphQL

<img src="./imagenes/media/image6.png"
style="width:3.33854in;height:3.94857in" />

-Pulsamos en "Create Document" para abrir una pestaña de consulta.
Pegamos la siguiente consulta de GraphQL y ejecutamos

<img src="./imagenes/media/image5.png"
style="width:5.10938in;height:3.43737in" />

-Paramos el servicio

<img src="./imagenes/media/image17.png"
style="width:2.96875in;height:0.38542in" />

**<u>Cleanup</u>**

-Eliminamos la BBDD

<img src="./imagenes/media/image20.png"
style="width:3.51042in;height:0.97917in" />
