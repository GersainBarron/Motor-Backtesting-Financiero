# 🏦 Motor de Backtesting Financiero y Detección de Fraudes (IA Auto-Evolutiva)

**Autor:** Gersain Barron  
**Sitio web:** [gersadesign.com](https://gersadesign.com)  
**Derechos de autor:** (c) 2024 Gersain Barron. Todos los derechos reservados.

---

## 📖 Descripción del Proyecto
Este proyecto es un simulador financiero de alta frecuencia construido en **Streamlit** y respaldado por un ecosistema de **Machine Learning (Scikit-Learn)**. Demuestra cómo construir un motor de detección de fraudes capaz de procesar transacciones en tiempo real, diagnosticar anomalías matemáticas, y evaluar su propio rendimiento (Capital Salvado vs. Capital Perdido).

El sistema fue diseñado desde cero para modelar datos sintéticos ultrarrealistas, diseñar la interfaz de monitoreo en tiempo real, y optimizar iterativamente los algoritmos de detección para cazar anomalías altamente complejas.

---

## ⚙️ Arquitectura y Flujo de Trabajo

### 1. Generador Sintético de Comportamiento (Verdad Base)
Para entrenar a la red neuronal, primero desarrollé un simulador temporal que respeta una estacionalidad estricta para crear un patrón humano estadísticamente válido:
*   **Lunes a Viernes:** Gastos acumulados diarios entre `$200 y $300` (comportamiento base).
*   **Fines de Semana (Sábados/Domingos):** Gastos acumulados diarios saltan de `$3,000 a $4,000` (comportamiento de ocio).

![Comportamiento Real Crudo](raw_synthetic_graph.png)

### 2. Detección de Anomalías (Autoencoder MLP)
Inicialmente, los datos base pasaron por una **Red Neuronal (MLPRegressor)** actuando como Autoencoder para medir qué tan errático era el perfil. 

**Resultados Matemáticos del Perfil:**
*   **Media Error Cuadrático (MSE):** `0.0175` *(Indica que el patrón es altamente predecible)*
*   **Varianza del Error:** `0.0010`
*   **Umbral Anómalo (95% Percentil):** `0.0885`

Cualquier transacción que desvíe la rutina de reconstrucción por encima del umbral `0.0885` es matemáticamente imposible para el perfil. Al principio, la IA no supervisada marcaba los fines de semana como anomalías (puntos rojos) hasta que aprendió a asimilar la estacionalidad:

![Evaluación de la Red Neuronal](nn_synthetic_graph.png)

---

## 🧠 Evolución del Motor de Machine Learning

Durante la construcción del motor en tiempo real, el algoritmo evolucionó mediante un proceso de refactorización en 3 fases:

1.  **Isolation Forest (No Supervisado):** Detectaba fraudes masivos basándose únicamente en el `Monto`. **Problema:** Generaba falsos positivos los fines de semana al confundir gastos recreativos con robos, y dejaba pasar micro-fraudes.
2.  **Random Forest Classifier (Supervisado):** Se agregaron variables como `Acumulado Diario` y `Día de la Semana`. Diseñé un sistema de retroalimentación donde la IA inyectaba los errores pasados a su memoria con la etiqueta correcta, logrando "Auto-Sanación" (Auto-Healing) sobre la marcha.
3.  **Gradient Boosting Classifier (El Modelo Final):** Para detectar estafadores sutiles que roban montos imperceptibles ($350 entre semana), implementé un paso crucial de **Ingeniería de Características (Feature Engineering)**. 
    *   Matriz 4D Actual: `[Monto de Transacción, Acumulado Diario, Día de la Semana, Frecuencia de Compra]`
    *   **Resultado:** La IA ahora logra bloquear ataques de fuerza bruta (e.g. 20 compras de $10 pesos en un minuto) gracias a la nueva variable temporal de "frecuencia".

---

## 💻 Características del Panel Web (Streamlit)

El frontend funciona como un dashboard interactivo de analítica bancaria:
*   **Motor Chronológico Rápido:** Capaz de simular meses enteros de transacciones en segundos.
*   **Gráfica Viva:** Monitoreo scatter que dibuja el tamaño de transacción y pinta de rojo instantáneamente los bloqueos preventivos de la IA.
*   **Pausa Analítica:** Al detener el stream, el sistema genera una matriz de confusión calculando:
    *   *Verdaderos Positivos / Falsos Positivos*
    *   *Exactitud Global (Accuracy) y Sensibilidad (Recall)*
    *   *ROI (Retorno de Inversión): Capital protegido por la IA vs. Capital robado.*

## 🚀 Cómo ejecutarlo

Asegúrate de tener un entorno virtual activo e instala las dependencias:
```bash
pip install streamlit pandas plotly scikit-learn numpy matplotlib seaborn
```

Ejecuta el servidor de Streamlit:
```bash
streamlit run app.py
```
