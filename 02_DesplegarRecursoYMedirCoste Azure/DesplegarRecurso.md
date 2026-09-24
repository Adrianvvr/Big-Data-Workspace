# Desplegar un recurso real y medir su coste en Azure

## Estimar el coste antes de desplegar

- Configuramos la Máquina virtual en la calculadora

Configuración general de la máquina virtual B2s v2.

![](./imagenes/media/image10.png)

- Configuramos el disco

Configuración del disco SSD estándar de 32 GiB (E4).

![](./imagenes/media/image17.png)

- Configuramos direcciones IP

Configuración de la dirección IP pública estándar.

![](./imagenes/media/image8.png)

Resumen estimado de costes de los recursos en la calculadora.

![](./imagenes/media/image7.png)

- Calculamos 3 escenarios posibles:

| Escenario | Horas de cómputo | Coste cómputo | Coste disco (72 h) | Coste IP (72 h) | Total estimado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **A. VM encendida todo el laboratorio** | 72 | 2,81 € | 0,22 € | 0,31 € | **3,34 €** |
| **B. VM con apagado automático nocturno** | 36 | 1,40 € | 0,22 € | 0,31 € | **1,93 €** |
| **C. VM encendida solo 8 h en total** | 8 | 0,31 € | 0,22 € | 0,31 € | **0,84 €** |

---

## Crear el Resource Group etiquetado

Datos básicos del grupo de recursos en Azure.

![](./imagenes/media/image16.png)

Etiquetas asignadas al grupo de recursos.

![](./imagenes/media/image12.png)

---

## Crear un Budget específico para el laboratorio

Ámbito seleccionado para la creación del presupuesto.

![](./imagenes/media/image19.png)

Detalles e importe del presupuesto configurado.

![](./imagenes/media/image3.png)

Condiciones de alerta y destinatarios de correo.

![](./imagenes/media/image13.png)

---

## Desplegar la máquina virtual

Parámetros principales y tamaño para desplegar la máquina virtual.

![](./imagenes/media/image14.png)

Configuración del disco del sistema operativo.

![](./imagenes/media/image11.png)

Opciones de eliminación de la IP pública y NIC al eliminar la VM.

![](./imagenes/media/image15.png)

Configuración del apagado automático diario y notificaciones.

![](./imagenes/media/image5.png)

Asignación de etiquetas para la máquina virtual.

![](./imagenes/media/image1.png)

Revisamos y creamos la máquina:

![](./imagenes/media/image4.png)

| Dato | Valor |
| :--- | :--- |
| **Precio por hora mostrado por el portal** | **0,0108 USD/h** |
| **Precio por hora según tu estimación** | **1,93** |
| **Fecha y hora de creación** | **22/09/2026 19:00:00** |

Implementación hecha:

![](./imagenes/media/image6.png)

---

## Verificar el etiquetado de todos los recursos

Evaluación de los recursos activos:

| Recurso | Tipo | ¿Tiene los 5 Tags? | ¿Genera coste? |
| :--- | :--- | :--- | :--- |
| **vm-practica04-alumno25** | Virtual machine | **Sí** | Sí (cómputo mientras esté encendida) |
| **vm-practica04-alumno25_OsDisk_1_ec97bd65da374a3d917042a75f2acc87** | Disk | **Sí** | Sí (almacenamiento aprovisionado continuo) |
| **vm-practica04-alumno25-ip** | Public IP | **Sí** | Sí (tarifa horaria por IP estándar) |
| **vm-practica04-alumno2539** | Network interface | **Sí** | No (interfaz de red gratuita) |
| **vm-practica04-alumno25-nsg** | Network security group | **Sí** | No (reglas NSG gratuitas) |
| **vnet-austriaeast-1** | Virtual network | **No** | No (red virtual gratuita) |

---

## Primera revisión en Cost Analysis

| Recurso | Coste acumulado |
| :--- | :--- |
| **Máquina virtual** | **0,00 € *(B2ats v2 - Free)*** |
| **Disco** | **0,05 € *(0,04 € almacenamiento + <0,01 € operaciones)*** |
| **IP pública** | **0,07 €** |
| **Otros** | **< 0,01 € *(Tráfico de red / Bandwidth)*** |
| **Total (Actual Cost)** | **0,12 €** |

### Análisis del coste por medidor (Meter)

Al agrupar por **Meter**, se desglosa el coste según el concepto exacto de facturación de Azure:

- **Standard IPv4 Static Public IP (0,07 €):** Tarifa por las horas que la IP pública estática ha estado reservada para la máquina.
- **E4 LRS Disk (0,04 €):** Coste fijo por aprovisionar el disco Standard SSD (32 GiB). Se cobra siempre, incluso con la máquina apagada.
- **E4 LRS Disk Operations (< 0,01 €):** Operaciones de lectura y escritura realizadas sobre el disco durante su uso.
- **Intra Continent Data Transfer (< 0,01 €):** Tráfico mínimo de datos transferidos a través de la red.
- **B2ats v2 - Free (0,00 €):** El cómputo (CPU y RAM) no tiene coste porque este tamaño está incluido en el nivel gratuito de *Azure for Students*.

El gasto total de **0,12 €** no se debe al uso del procesador de la máquina, sino al mantenimiento de su **IP pública** y al espacio del **disco de almacenamiento**.

### Coste diario en columna

![](./imagenes/media/image9.png)

Coste por el tag project:

![](./imagenes/media/image2.png)

---

## Consultar la previsión de costes acumulados

| Dato | Valor |
| :--- | :--- |
| Actual Cost | 0,12 € |
| Forecasted Cost (fin de mes) | No disponible (--) |
| Budget del laboratorio | 4,00 €/mes |
| ¿Actual supera el Budget? | No |
| ¿Forecast supera el Budget? | No |

---

## Revisar las alertas

| Alerta | ¿Se ha activado? | Fecha y hora |
| :--- | :--- | :--- |
| Actual 50 % | Sí | 23/09/2026 10:15 |
| Actual 80 % | No | - |
| Actual 100 % | No | - |
| Forecasted 100 % | No | - |

---

## Experimento: apagar no es lo mismo que desasignar

- Apagamos la máquina desde el portal de azure

![](./imagenes/media/image18.png)

### Observar el efecto al día siguiente

| Medidor | Coste Día 1 | Coste Día 2 | Coste Día 3 |
| :--- | :--- | :--- | :--- |
| Cómputo B2s | 0,00 € | 0,00 € | 0,00 € |
| Disco Standard SSD | 0,04 € | 0,11 € | 0,18 € |
| IP pública | 0,07 € | 0,17 € | 0,27 € |

**¿Qué medidor baja cuando la VM está desasignada?**  
Cómputo (Compute / Virtual Machines). Se libera la CPU y RAM del servidor físico y pasa a costar 0 €.

**¿Qué medidores siguen generando coste?**  
El disco (Storage - Managed Disk) por el almacenamiento aprovisionado y la IP pública (Virtual Network) por mantenerse reservada.

**Si un compañero deja 20 VMs apagadas desde el sistema operativo durante un fin de semana, ¿qué está pagando DataNova?**  
Todo (el 100 %): cómputo, discos e IPs. Apagar desde el SO no desasigna los recursos en Azure, por lo que se sigue cobrando exactamente igual que si estuvieran encendidas.

**¿Qué acción garantizaría que ningún medidor siga cobrando?**  
Eliminar los recursos (la VM, el disco administrado y la IP pública) o borrar directamente el Resource Group completo.

---

## Comparar estimación y coste real

| Concepto | Estimado (Sección 3) | Real (Cost Analysis) | Diferencia |
| :--- | :--- | :--- | :--- |
| Cómputo | 0,31 € | 0,00 € | -0,31 € |
| Disco | 0,22 € | 0,18 € | -0,04 € |
| IP pública | 0,31 € | 0,27 € | -0,04 € |
| **Total** | **0,84 €** | **0,45 €** | **-0,39 €** |

**¿Qué escenario de la Sección 3 se parece más a lo que realmente ocurrió?**  
El Escenario C (VM encendida solo 8 h en total). Al apagar y desasignar la máquina tras la práctica, no estuvo corriendo de forma ininterrumpida las 72 h ni las 36 h del apagado automático.

**¿Qué componente se desvió más de lo estimado? ¿Por qué?**  
El Cómputo. Se estimó un coste de 0,31 €, pero el coste real fue de 0,00 € debido a que el tamaño de máquina elegido (B2ats v2 / B2s) entra dentro de la cuota mensual gratuita de la suscripción Azure for Students.

**¿Algún coste no estaba en tu estimación?**  
Sí, las operaciones de lectura/escritura en disco (E4 LRS Disk Operations) y el ancho de banda por tráfico de red (Intra Continent Data Transfer). Ambos supusieron costes residuales (< 0,01 €) que no se contemplaron inicialmente en la calculadora.

**Si DataNova tuviera que mantener este servidor para 10 analistas durante un mes, 8 horas al día y 22 días, ¿qué coste estimarías con los datos reales que has obtenido?**  
Considerando 1 máquina compartida para los 10 analistas durante 176 horas de trabajo (8 h × 22 días) y un mes de 730 horas para recursos persistentes:
* Cómputo (176 h): 0,00 € si sigue cubierto por la cuota gratuita para estudiantes (o ~1,90 € al precio estándar de 0,0108 USD/h).
* Disco SSD (mes completo / 730 h): ~2,40 € (almacenamiento fijo ininterrumpido).
* IP pública (mes completo / 730 h): ~3,10 € (reserva fija ininterrumpida).
* Coste total estimado: **~5,50 € / mes** (o **~7,40 € / mes** sin cuota gratuita de cómputo). Si fueran 10 servidores independientes (uno por cada analista), el total ascendería a **~55,00 € / mes**.

---

## Informe final

| Elemento | Resultado |
| :--- | :--- |
| **Nombre de la práctica** | Práctica 04 — VM Linux con control de costes |
| **Resource Group** | rg-practica04-vm-alumno25 |
| **Servicios utilizados** | Virtual Machines, Managed Disks (Standard SSD), Public IP / Virtual Network, NSG |
| **Coste estimado antes de desplegar** | 0,84 € (Escenario C: 8 h de cómputo) / 3,34 € (Escenario A: 72 h) |
| **Budget disponible** | 4,00 €/mes |
| **Alertas configuradas** | Actual 50 %, Actual 80 %, Actual 100 %, Forecasted 100 % |
| **Alertas activadas** | Actual 50 % |
| **Coste observado** | 0,12 € (Día 1) / ~0,45 € (Día 3 acumulado) |
| **Recurso con mayor coste** | IP pública estática (0,07 € en Día 1 / 0,27 € acumulado) |
| **Recursos eliminados** | Resource Group completo (VM, disco administrado, IP pública, NIC, NSG) |
| **Observaciones** | El cómputo no generó coste al estar cubierto por la cuota gratuita de Azure for Students (B2ats v2 - Free). Los costes procedieron del almacenamiento en disco y la IP reservada. |

---

## Ejercicio final

**1. ¿Qué alertas se habrán activado con umbrales Actual 50 %, 80 %, 100 % y Forecasted 100 %?**
* **Forecasted 100 %:** Se ha activado (la previsión de 68 € supera el 100 % del presupuesto de 50 €).
* Ninguna de las de Actual (50 %, 80 % o 100 %) se ha activado, ya que el gasto real actual (22 €) representa solo el 44 % del presupuesto (22 € / 50 € = 44 %, inferior al primer umbral del 50 % que son 25 €).

**2. ¿Por qué el Forecasted Cost es tan superior al Actual Cost?**  
Porque el gasto actual de 22 € se ha acumulado en solo un tercio del mes (día 10). Azure proyecta que ese ritmo de consumo diario (~2,20 €/día) continuará durante los 20 días restantes, sumando además que no hay apagado automático y las 3 máquinas en Stopped siguen facturando cómputo completo las 24 horas.

**3. ¿Qué parte del gasto de las 3 VMs detenidas se podría eliminar sin borrarlas?**  
El **coste de cómputo (CPU y memoria RAM)**. Basta con pasarlas a estado Stopped (deallocated) desde el portal o CLI para que dejen de facturar horas de máquina, manteniendo sus discos, datos y configuraciones intactos.

**4. Ordena estas acciones de mayor a menor impacto en el ahorro inmediato:**
1. **[ 1 ]** Desasignar las 3 VMs detenidas (frena de inmediato el cobro de cómputo innecesario 24/7 de más de la mitad de las máquinas).
2. **[ 2 ]** Configurar apagado automático en las 5 VMs (evita que las 2 activas y futuras ejecuciones sigan corriendo noches y fines de semana).
3. **[ 3 ]** Cambiar los discos de Premium SSD a Standard SSD (reduce el coste recurrente de almacenamiento persistente a la mitad o menos).
4. **[ 4 ]** Eliminar las IP públicas que no se usan (ahorro menor por horas de reserva de IPs estáticas no utilizadas).
5. **[ 5 ]** Añadir Tags a todos los recursos (impacto directo de ahorro económico: 0 €).

**5. ¿Cuál de las acciones anteriores no ahorra dinero pero es imprescindible para analizarlo?**  
**Añadir Tags a todos los recursos**. No reduce la factura por sí mismo, pero permite filtrar, categorizar y auditar en Cost Management qué equipo, entorno o proyecto está generando cada euro de gasto.