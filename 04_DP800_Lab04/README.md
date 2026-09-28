# DP-800 Lab 04: IA para desarrollo de BDs

## 📄 Resumen
Práctica de despliegue de **Azure SQL Database** y uso de **GitHub Copilot** en VS Code para generar, explicar y optimizar código T-SQL[cite: 1].

---

## 🛠️ Pasos Realizados

1. **Azure SQL Database:** Se creó la base de datos `AdventureWorksLT` en el servidor `serverdblab`[cite: 1].
2. **Entorno VS Code:** Instalación de extensiones (*SQL Server*, *GitHub Copilot*) y conexión a la base de datos[cite: 1].
3. **Instrucciones para Copilot:** Configuración de `.github/copilot-instructions.md` con las reglas de estilo y buenas prácticas[cite: 1].
4. **Pruebas con Copilot:**
   * Generación del Stored Procedure `usp_GetCustomerOrderSummary`[cite: 1].
   * Generación de la Vista `vw_ProductSalesAnalysis`[cite: 1].
   * Explicación de vistas existentes mediante el chat de Copilot[cite: 1].
   * Optimización de una consulta T-SQL (`query_optimization.sql`)[cite: 1].
5. **Limpieza:** Eliminación del grupo de recursos en Azure al finalizar[cite: 1].