# DP-800 Lab 05: Implement Security and Compliance with SQL

## 📄 Descripción
Práctica orientada a la implementación de mecanismos de seguridad e identidad en **Azure SQL Database**, cubriendo la protección de datos confidenciales mediante **Dynamic Data Masking (DDM)** y el control de acceso a nivel de fila con **Row-Level Security (RLS)**.

---

## 🛠️ Pasos Realizados

### 1. Despliegue y Configuración en Azure
* **Base de Datos:** Creación de la base de datos `SecurityLabDB` dentro del grupo de recursos `rg-lab04-db`.
* **Servidor SQL:** Configuración del servidor `serverdblab` en la región *(Europe) Austria East*, habilitando la autenticación por usuario administrador de SQL.

### 2. Creación del Esquema y Datos de Ejemplo
* Conexión a la base de datos mediante **Visual Studio Code** (extensión *SQL Server*).
* Ejecución del script `query1.sql` para crear e insertar datos en las tablas de prueba:
  * `dbo.Employees`: Información sensible de empleados (Email, SSN, Salary).
  * `dbo.Customers`: Información de clientes (CreditCardNumber, Phone, SalesRegion).

### 3. Implementación de Dynamic Data Masking (DDM)
* Configuración de máscaras de datos dinámicas en columnas críticas:
  * **SSN:** Máscara parcial mostrando solo los últimos 4 dígitos (`partial(0, "XXX-XX-", 4)`).
  * **Salary:** Máscara aleatoria (`random(50000, 150000)`).
  * **Email:** Máscara de correo predefinida (`email()`).
  * **CreditCardNumber y Phone:** Máscaras parciales en la tabla `dbo.Customers`.
* Creación del usuario de prueba `MaskedViewer` (sin permisos de `UNMASK`) para verificar que los campos restringidos se oculten correctamente al consultar.

### 4. Implementación de Row-Level Security (RLS)
* Creación de usuarios por región comercial: `WestSalesRep` y `EastSalesRep`.
* Creación del esquema `Security` y la función de predicado `Security.fn_RegionFilter` para filtrar los registros mostrados según la región asignada al usuario.
* Creación de la política de seguridad `CustomerRegionPolicy` vinculada a la tabla `dbo.Customers`.
* Validación del acceso:
  * `WestSalesRep`: Solo visualiza registros de la región *West*.
  * `EastSalesRep`: Solo visualiza registros de la región *East*.
  * Usuario Administrador: Conserva la visibilidad global de todas las regiones.

### 5. Limpieza de Recursos
* Ejecución de un script T-SQL para eliminar las políticas de seguridad, funciones, usuarios de prueba y tablas creadas (`dbo.Employees`, `dbo.Customers`).
* Eliminación del grupo de recursos `rg-lab04-db` desde el portal de Azure para evitar costes adicionales.

---

## 📌 Requisitos
* Suscripción activa a Azure (*Azure for Students*).
* **Visual Studio Code** con la extensión *SQL Server (mssql)* instalada.