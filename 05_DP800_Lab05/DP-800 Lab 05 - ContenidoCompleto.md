# DP-800 LAB 05

## Provision an Azure SQL Database

- Configuramos la BBDD

![](./media/media/image10.png)

![](./media/media/image1.png)

- Creamos el servidor nuevo:

![](./media/media/image12.png)

- Implementación completa

![](./media/media/image6.png)

---

## Create sample tables

- Nos conectamos a la BBDD a través de VSCode

![](./media/media/image3.png)

![](./media/media/image14.png)

![](./media/media/image11.png)

- Pegamos una query para introducir los datos de ejemplo a la BBDD

![](./media/media/image2.png)

...

![](./media/media/image16.png)

---

## Implement Dynamic Data Masking

- Agregamos una máscara a `Employees`

![](./media/media/image15.png)

- Agregamos una máscara a `Customers`

![](./media/media/image8.png)

- Creamos un usuario de prueba sin permiso de `UNMASK` y verificamos

![](./media/media/image13.png)

- Observamos cómo se ven campos como email o Credit Card Number (`XXXXXX...`)

---

## Implement Row-Level Security

- Creamos usuarios para representar ventas en diferentes regiones

![](./media/media/image20.png)

- Creamos un esquema de seguridad y una función de predicado que filtre filas según la región del usuario

![](./media/media/image18.png)

- Creamos una política de seguridad que aplique la función de filtro a la tabla Cliente

![](./media/media/image5.png)

- Probamos el nivel de seguridad aplicado con diferentes usuarios

![](./media/media/image17.png)

---

## Cleanup

- Ejecutamos el siguiente script SQL de limpieza

![](./media/media/image19.png)

- Limpiamos en Azure Resource Groups

![](./media/media/image9.png)

![](./media/media/image4.png)