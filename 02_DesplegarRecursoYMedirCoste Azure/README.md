# Práctica 04 — VM Linux con Control de Costes en Azure

Repositorio con la documentación y análisis de monitorización de costes para el despliegue de una máquina virtual Linux en Microsoft Azure.

---

## 📌 Objetivos de la práctica
- Estimar el gasto de infraestructura cloud mediante la calculadora oficial de Azure.
- Implementar un grupo de recursos con políticas de etiquetado (`Tags`) para asignación de costes.
- Configurar un presupuesto mensual (`Budget`) y alertas automáticas de gasto.
- Desplegar una máquina virtual Linux optimizando costes con apagado programado.
- Analizar el consumo real por medidor (`Meter`) y comprender la diferencia entre detener (*Stopped*) y desasignar (*Deallocated*).

---

## 🛠️ Recursos desplegados

- **Grupo de recursos:** `rg-practica04-vm-alumno25`
- **Máquina virtual:** `vm-practica04-alumno25` (Tamaño B2s / B2ats v2)
- **Almacenamiento:** Disco administrado de 32 GiB Standard SSD (E4 LRS)
- **Red:** IP pública estática IPv4, interfaz de red (NIC) y Network Security Group (NSG)

---

## 📊 Resumen de costes (Día 1 vs Estimación)

| Concepto | Estimado (Escenario C - 8h) | Real observado | Observaciones |
| :--- | :---: | :---: | :--- |
| **Cómputo (VM)** | 0,31 € | 0,00 € | Incluido en la capa gratuita de Azure for Students. |
| **Disco SSD (E4)** | 0,22 € | 0,05 € | Capacidad fija aprovisionada y operaciones I/O. |
| **IP pública** | 0,31 € | 0,07 € | Coste por reserva horaria de IP estática. |
| **Otros (Red)** | 0,00 € | < 0,01 € | Tráfico interregional mínimo. |
| **Total** | **0,84 €** | **0,12 €** | Muy por debajo del presupuesto mensual (4,00 €). |

---

## ⚙️ Control presupuestario y alertas

- **Presupuesto asignado:** 4,00 €/mes
- **Alertas configuradas:**
  - `Actual 50 %` (2,00 €)
  - `Actual 80 %` (3,20 €)
  - `Actual 100 %` (4,00 €)
  - `Forecasted 100 %` (Previsión de superar 4,00 € a fin de mes)

---

## 💡 Conclusiones clave sobre FinOps

1. **Apagado vs Desasignación:**  
   Apagar el sistema operativo desde dentro de la máquina virtual no detiene el cobro de cómputo en Azure. Debe ejecutarse **Detener** desde el portal para que quede en estado *Stopped (deallocated)* y el coste de CPU/RAM baje a **0 €**.
2. **Costes residuales:**  
   Una máquina desasignada sigue facturando por el espacio de su **disco administrado** y por la **IP pública estática reservada**.
3. **Etiquetado (`Tags`):**  
   Aunque añadir etiquetas no reduce el coste directamente, es el mecanismo indispensable para auditar, filtrar y repartir el gasto en *Azure Cost Management*.
4. **Limpieza total:**  
   Para asegurar un gasto de 0,00 € al finalizar los laboratorios, es obligatorio eliminar el **Resource Group** completo.