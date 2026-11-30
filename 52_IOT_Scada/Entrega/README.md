# Respuestas al informe de analítica del edificio

1. **Lecturas y días cubiertos:**
   - **Días cubiertos:** **21 días** (según las barras del gráfico *Consumo diario*, que abarcan aproximadamente del 1 al 21 de abril).
   - **Número de lecturas:** *Dato no visible en la imagen adjunta (se encuentra en la cabecera del informe completo).*

2. **Sensor atascado:**
   - *Dato no visible en la imagen adjunta.* En el panel superior solo se indica que existen **8 problemas de dato**, pero falta el desglose de la sección `[Calidad del dato]` para identificar la zona, el valor constante y el día.

3. **Zonas con climatización bloqueada en ON (`DERROCHE`):**
   - **Aula:** desde el **sábado 18/04 a las 00:00** hasta el **domingo 19/04 a las 23:55** (`47.9 h`, exceso de `+50.1 kWh`).
   - **Recepción:** desde el **sábado 11/04 a las 19:00** hasta el **domingo 12/04 a las 06:55** (`11.9 h`, exceso de `+15.7 kWh`).

4. **Porcentaje de consumo total correspondiente a derroche:**
   - **6.2 %** (`66 kWh` de derroche sin ocupación sobre un total de `1,060 kWh`).



5. **Ahorro y pérdida al bajar la consigna de 22 °C a 20 °C:**
   - **Ahorro energético:** se ahorran **14.2 kWh** (el consumo baja de `283.9 kWh` a `269.7 kWh`, lo que supone un **5.0 %** menos de energía).
   - **Qué se pierde a cambio:** aumenta el disconfort térmico durante el horario de uso; las **horas ocupadas fuera de confort** suben de `2.5 h` a `3.5 h` (**+1.0 h** adicional).

6. **Por qué no es buena idea ventilar menos:**
   - Aunque el consumo eléctrico baja a `266.0 kWh` (un ahorro de **17.9 kWh** o **6.3 %** respecto a las reglas por defecto), la calidad del aire interior se degrada drásticamente: las **horas con CO₂ > 1000 ppm** se disparan de `0.2 h` a **`42.9 h`** (**+42.7 h** por encima del umbral recomendado), lo que provoca aire viciado, somnolencia y pérdida de rendimiento o bienestar en los ocupantes.
### 1. ¿Qué fallo cuesta más encontrar a simple vista y cómo lo detectaría el SCADA en tiempo real?

* **El fallo más difícil de detectar visualmente:**
  * **El sensor atascado:** si el valor congelado cae dentro de un rango plausible (por ejemplo, 21,5 °C o 450 ppm de CO₂), en una tabla larga de lecturas parece un dato normal a simple vista, a diferencia de un pico extremo o un valor nulo (`NaN`).
  * **El derroche en fin de semana o nocturno (si solo miras consumo):** en el gráfico de barras diarias, el sábado 18/04 y domingo 19/04 (con la climatización del Aula encendida sin ocupación) tienen una altura similar a la de un día laborable normal, por lo que pasan desapercibidos si no se cruzan con el calendario de ocupación.
* **Cómo lo detectaría el SCADA en tiempo real:**
  * **Para el sensor atascado:** configurando una **alarma de señal congelada (*stuck value*)** que dispare un aviso cuando la desviación estándar o la variación entre $N$ lecturas consecutivas sea exactamente `0` (todo sensor real presenta un mínimo ruido de medida).
  * **Para la climatización en ON sin ocupación:** mediante una **regla lógica cruzada (interbloqueo)** que evalúe estado + contexto: `SI (estado_clima == ON) Y (ocupacion == 0 O fuera_de_horario) DURANTE > 15 min -> lanzar alarma y forzar apagado`.

---


### 2. Como gestor del edificio, ¿qué regla de control cambiaría primero y por qué?

1. **Prioridad absoluta — Apagado estricto fuera de horario / sin ocupación:**
   * Antes de tocar el confort de los usuarios, automatizaría el corte de climatización en ausencia de ocupación. En el informe supone eliminar el **6,2 % del consumo total (`66 kWh`)** con **cero impacto** en el bienestar o la productividad, porque el edificio está vacío.
2. **Entre las reglas probadas en el experimento — Bajar la consigna térmica (de 22 °C a 20 °C) y no tocar la ventilación:**
   * **Por qué bajar la consigna sí:** reduce el consumo un **5,0 % (`-14,2 kWh`)** aumentando apenas **1 hora** el tiempo fuera de confort (de `2,5 h` a `3,5 h`), algo asumible y mitigado con ropa de abrigo.
   * **Por qué no reducir la ventilación (`--co2-on 1100`):** aunque ahorra un poco más (`6,3 %`), dispara las horas con **CO₂ > 1000 ppm de `0,2 h` a `42,9 h`**, degradando la calidad del aire interior, incumpliendo criterios básicos de salubridad (como el RITE) y provocando fatiga y pérdida de concentración en las aulas.

### Tabla rellena

| Comando | Energía (kWh) | Horas con CO₂ alto | Horas fuera de confort |
|---|---|---|---|
| sin opciones (consigna 22 °C) | 283.9 | 0.2 h | 2.5 h |
| `--consigna 20` | 269.7 | 0.2 h | 3.5 h |
| `--co2-on 1100 --co2-off 900` | 266.0 | 42.9 h | 2.5 h |
```[cite: 2]