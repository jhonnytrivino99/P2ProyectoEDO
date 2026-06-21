# INFORME TÉCNICO-ACADÉMICO

---

# Modelado del Rendimiento de Servidores y Tráfico de Red usando Ecuaciones Diferenciales Ordinarias (EDOs)

---

**Universidad:** Universidad de las Fuerzas Armadas – ESPE  
**Asignatura:** Ecuaciones Diferenciales / Tecnologías de la Información  
**Docente:** Ing. NELSON VINUEZA  
**Integrantes:** Andy Jhonny · Lopez Ander · Andrade Darian · Muela Jordy  
**Período Académico:** 2026  
**Fecha:** Junio 2026  

---

## TABLA DE CONTENIDOS

1. [Introducción](#1-introducción)
2. [Objetivos](#2-objetivos)
3. [Marco Teórico](#3-marco-teórico)
4. [Metodología](#4-metodología)
5. [Desarrollo del Modelo](#5-desarrollo-del-modelo)
6. [Análisis de Casos Prácticos](#6-análisis-de-casos-prácticos)
7. [Herramienta Interactiva](#7-herramienta-interactiva)
8. [Resultados y Discusión](#8-resultados-y-discusión)
9. [Recomendaciones](#9-recomendaciones)
10. [Conclusiones](#10-conclusiones)
11. [Referencias](#11-referencias)

---

## 1. INTRODUCCIÓN

En la era digital, los servidores son la columna vertebral de toda infraestructura tecnológica. Desde servicios bancarios hasta plataformas de streaming, la estabilidad y el rendimiento de un servidor determinan directamente la calidad de experiencia del usuario final. Sin embargo, la carga en un servidor no es constante: varía segundo a segundo según patrones de tráfico que pueden ser periódicos (jornadas laborales), aleatorios (ataques DDoS) o exponenciales (viralización de contenido).

Los modelos matemáticos clásicos de teoría de colas (M/M/1, M/M/c) describen el comportamiento **estacionario** de los sistemas de colas, pero **no capturan la dinámica transitoria**: el comportamiento del servidor durante los primeros instantes de un pico de tráfico, o cómo recupera la estabilidad luego de una sobrecarga. Para esto, las **Ecuaciones Diferenciales Ordinarias (EDOs)** son la herramienta matemática idónea.

Este proyecto propone un **modelo EDO de orden 2 y 3** para la carga de servidores, implementado en una aplicación web interactiva que permite visualizar la evolución temporal del sistema, detectar puntos de colapso y analizar la estabilidad bajo diferentes condiciones de tráfico.

---

## 2. OBJETIVOS

### 2.1 Objetivo General

Desarrollar e implementar un modelo matemático basado en Ecuaciones Diferenciales Ordinarias (EDOs) que permita simular y analizar el rendimiento de servidores y el comportamiento del tráfico de red, integrando herramientas computacionales para la resolución simbólica y la visualización dinámica.

### 2.2 Objetivos Específicos

- Formular una EDO de segundo y tercer orden que modele la carga dinámica de un servidor en función del tiempo, considerando los parámetros de inercia, capacidad de procesamiento y control del balanceador de carga.

- Resolver analíticamente la EDO mediante los métodos de la ecuación característica, construcción de la solución homogénea y Variación de Parámetros, usando SymPy para obtener expresiones exactas en LaTeX.

- Implementar un entorno de simulación interactivo en Streamlit que permita modificar parámetros en tiempo real y visualizar la evolución de y(t) con gráficas profesionales.

- Identificar y analizar los escenarios críticos: servidor estable amortiguado, respuesta oscilatoria bajo tráfico periódico y colapso por sobrecarga (DDoS).

- Establecer criterios de estabilidad para determinar si un servidor puede absorber el tráfico entrante sin alcanzar el umbral crítico de colapso.

---

## 3. MARCO TEÓRICO

### 3.1 Ecuaciones Diferenciales Ordinarias

Una **Ecuación Diferencial Ordinaria (EDO)** es una ecuación que relaciona una función desconocida con sus derivadas respecto a una sola variable independiente. En nuestro contexto:

- La **variable independiente** es el tiempo `t` (en segundos)
- La **variable dependiente** `y(t)` representa la carga del servidor (% CPU, solicitudes en cola, etc.)

La forma general de una EDO lineal de orden 2 con coeficientes constantes es:

```
a·y''(t) + b·y'(t) + c·y(t) = g(t)
```

Y de orden 3:

```
a₃·y'''(t) + a·y''(t) + b·y'(t) + c·y(t) = g(t)
```

### 3.2 Interpretación Física de los Coeficientes

| Coeficiente | Nombre en el Modelo | Interpretación en Servidores |
|-------------|---------------------|-------------------------------|
| `a` | Inercia de Auto-escalado | Resistencia del sistema a cambios bruscos de carga. Mayor `a` → respuesta más lenta del auto-scaling |
| `b` | Capacidad de Procesamiento | Velocidad con la que el servidor disipa (procesa) la carga acumulada. Mayor `b` → amortiguamiento más rápido |
| `c` | Agresividad del Balanceador | Sensibilidad del balanceador de carga. Mayor `c` → mayor tendencia a redistribuir/oscilar |
| `g(t)` | Tráfico Entrante | Patrón de solicitudes externas: DDoS (constante), tráfico diario (senoidal), burst (exponencial) |

### 3.3 Tipos de EDO en el Contexto de Servidores

#### 3.3.1 EDO Homogénea `[g(t) = 0]`
Representa un servidor **sin tráfico externo**: solo se modela la respuesta interna del hardware. Equivale a observar cómo el servidor se estabiliza o inestabiliza por sus propias características (inercia, procesamiento, balanceo).

#### 3.3.2 EDO No Homogénea `[g(t) ≠ 0]`
Representa un servidor **bajo tráfico activo**. La función `g(t)` puede ser:

| Perfil | Expresión | Escenario Real |
|--------|-----------|----------------|
| Tráfico senoidal | `sin(t)` | Patrones de uso diarios (día/noche) |
| Pulso coseno | `cos(2t)` | Ciclos de trabajo con períodos dobles |
| Carga exponencial | `e^{-t}` | Burst inicial que decae (lanzamiento viral) |
| Pico de tráfico | `10·sin(t)·e^{-0.1t}` | Evento masivo con decay natural |
| Carga constante | `5` | Ataque DDoS sostenido de intensidad fija |

### 3.4 Método de Resolución: Ecuación Característica

Para resolver la parte homogénea, se propone la solución `y = e^{rt}` y se sustituye en la EDO homogénea, obteniendo el **polinomio característico**:

**Para orden 2:**
```
a·r² + b·r + c = 0
```

Las raíces `r₁, r₂` determinan el comportamiento del sistema:

| Tipo de Raíces | Condición | Solución Homogénea | Comportamiento |
|---------------|-----------|-------------------|----------------|
| Reales distintas | Δ > 0 | `C₁e^{r₁t} + C₂e^{r₂t}` | Exponencial (rápido) |
| Reales repetidas | Δ = 0 | `(C₁ + C₂t)e^{r₁t}` | Crítico (resonancia) |
| Complejas conjugadas | Δ < 0 | `e^{αt}(C₁cos(βt) + C₂sin(βt))` | Oscilatorio |

### 3.5 Análisis de Estabilidad

El análisis de estabilidad se basa en la **parte real de las raíces** del polinomio característico:

| Condición | Clasificación | Implicación en Servidores |
|-----------|--------------|--------------------------|
| Re(r) < 0 para todas las raíces | **ESTABLE** | La respuesta transitoria decae → el servidor se estabiliza |
| Re(r) = 0 para alguna raíz | **MARGINALMENTE ESTABLE** | Oscilaciones sostenidas sin amortiguamiento |
| Re(r) > 0 para alguna raíz | **INESTABLE** | Carga crece indefinidamente → colapso inevitable |

### 3.6 Método de Variación de Parámetros

Para obtener la **solución particular** `Yp(t)` cuando `g(t) ≠ 0`, se emplea el Método de Variación de Parámetros. Este método es el más general y funciona para cualquier `g(t)` continua.

Dado que `y₁` e `y₂` son soluciones linealmente independientes de la ecuación homogénea, la solución particular se expresa como:

```
Yp = -y₁·∫[y₂·g(t)/W(y₁,y₂)]dt + y₂·∫[y₁·g(t)/W(y₁,y₂)]dt
```

Donde `W(y₁,y₂)` es el **Wronskiano** de las soluciones fundamentales.

### 3.7 Solución General

La solución completa de la EDO es la suma de la solución complementaria y la particular:

```
y(t) = Yc(t) + Yp(t)
```

Las constantes `C₁, C₂` (y `C₃` en orden 3) se determinan aplicando las **condiciones iniciales**: `y(0)`, `y'(0)` y, si aplica, `y''(0)`.

### 3.8 Ecuación de Euler-Cauchy (Coeficientes Variables)

Para modelar un servidor con **fuga de memoria** (donde los parámetros cambian con el tiempo), se emplea la ecuación de Euler-Cauchy:

```
a·t²·y''(t) + b·t·y'(t) + c·y(t) = g(t)
```

La sustitución `y = t^m` conduce a la **ecuación indicial**:
```
a·m(m-1) + b·m + c = 0
```

---

## 4. METODOLOGÍA

El desarrollo del proyecto siguió una metodología estructurada en cuatro fases:

### Fase 1 — Modelado Matemático
- Definición de variables y parámetros del sistema servidor
- Formulación de la EDO de orden 2 y 3
- Identificación de los perfiles de tráfico representativos

### Fase 2 — Resolución Analítica
- Implementación del método de la ecuación característica con SymPy
- Clasificación automática de raíces y determinación de la solución homogénea
- Aplicación del Método de Variación de Parámetros para la solución particular
- Aplicación de condiciones iniciales para obtener la solución exacta

### Fase 3 — Implementación Computacional
- Desarrollo de la interfaz en Streamlit (Python)
- Visualización con Matplotlib: curvas de y(t), umbral de colapso, puntos críticos
- Validación de condiciones iniciales y verificación de resultados

### Fase 4 — Análisis y Validación
- Prueba de tres escenarios críticos: estable, oscilatorio y colapso (DDoS)
- Análisis de estabilidad basado en raíces características
- Detección automática del tiempo de colapso

---

## 5. DESARROLLO DEL MODELO

### 5.1 Planteamiento de la EDO

El modelo propuesto para la carga del servidor `y(t)` es:

**Servidor Estándar (Orden 2):**
```
a·y''(t) + b·y'(t) + c·y(t) = g(t)
```

**Clúster Complejo (Orden 3):**
```
a₃·y'''(t) + a·y''(t) + b·y'(t) + c·y(t) = g(t)
```

Cada término tiene un significado computacional preciso:

- `a·y''(t)` → Inercia del sistema de auto-escalado (cuán rápido puede agregar o quitar nodos)
- `b·y'(t)` → Disipación de carga: velocidad de procesamiento y liberación de recursos
- `c·y(t)` → Retroalimentación del balanceador: redistribución activa de solicitudes
- `g(t)` → Tráfico entrante externo (el "forzamiento" del sistema)

### 5.2 Proceso de Resolución Paso a Paso

**Paso 0:** Identificar tipo de EDO (homogénea/no homogénea) y coeficientes.

**Paso 1:** Resolver el polinomio característico `a·r² + b·r + c = 0` y clasificar las raíces.

**Paso 2:** Construir `Yc(t)` según el tipo de raíces obtenidas.

**Paso 3:** Si `g(t) ≠ 0`, calcular `Yp(t)` mediante Variación de Parámetros.

**Paso 4:** Formar `Y(t) = Yc(t) + Yp(t)` y aplicar condiciones iniciales para hallar `C₁, C₂`.

**Paso 5:** Evaluar numéricamente `y(t)` y graficar la evolución temporal del servidor.

---

## 6. ANÁLISIS DE CASOS PRÁCTICOS

### Caso 1 — Servidor Estable Amortiguado

**Parámetros:** `a=1, b=5, c=6, g(t)=0, y(0)=2, y'(0)=0`

**Polinomio característico:** `r² + 5r + 6 = 0` → Raíces: `r₁=-2, r₂=-3`

**Solución:** `y(t) = C₁·e^{-2t} + C₂·e^{-3t}` → Con CIs: `y(t) = 6e^{-2t} - 4e^{-3t}`

**Interpretación:** Ambas raíces son reales y negativas → sistema estable. La carga decae exponencialmente hasta cero. El servidor absorbe su carga inicial sin necesidad de intervención.

**Resultado de estabilidad:** 🟢 ESTABLE

---

### Caso 2 — Respuesta Oscilatoria bajo Tráfico Senoidal

**Parámetros:** `a=1, b=2, c=5, g(t)=sin(t), y(0)=0, y'(0)=1`

**Polinomio característico:** `r² + 2r + 5 = 0` → Raíces: `r = -1 ± 2i`

**Solución homogénea:** `Yc = e^{-t}(C₁cos(2t) + C₂sin(2t))`

**Interpretación:** Raíces complejas con parte real negativa → respuesta oscilatoria amortiguada. La carga del servidor oscila sincronizada con el tráfico senoidal, pero el amortiguamiento garantiza que no se dispare. Modela perfectamente los ciclos de uso diarios (horas pico/valle).

**Resultado de estabilidad:** 🟢 ESTABLE con oscilaciones amortiguadas

---

### Caso 3 — Colapso por Ataque DDoS

**Parámetros:** `a=1, b=0.2, c=1, g(t)=10·sin(t)·e^{-0.1t}, y(0)=0, y'(0)=0, Umbral=3`

**Polinomio característico:** `r² + 0.2r + 1 = 0` → Raíces: `r = -0.1 ± 0.995i`

**Interpretación:** El bajo coeficiente `b` (poca capacidad de disipación) combinado con un tráfico `g(t)` de alta magnitud provoca que la carga supere el umbral crítico. El servidor entra en zona roja y colapsa en un tiempo `t_c` determinado por la simulación.

**Resultado de estabilidad:** 🔴 COLAPSO DETECTADO

---

## 7. HERRAMIENTA INTERACTIVA

La aplicación desarrollada en **Streamlit** (`app.py`) integra:

| Componente | Tecnología | Función |
|------------|------------|---------|
| Interfaz Web | Streamlit | Panel de configuración en tiempo real |
| Cálculo Simbólico | SymPy | Resolución exacta de EDOs con salida LaTeX |
| Visualización | Matplotlib | Gráficas profesionales con umbral de colapso |
| Cálculo Numérico | NumPy | Evaluación vectorizada de la solución |

### Funcionalidades principales:

- ✅ Selección de arquitectura: Orden 2 (servidor estándar) u Orden 3 (clúster)
- ✅ Modo de coeficientes constantes o variables (Euler-Cauchy)
- ✅ 6 perfiles de tráfico predefinidos + entrada personalizada
- ✅ Resolución analítica completa con pasos en LaTeX
- ✅ Gráfica de y(t) con umbral crítico, zona de peligro y punto de colapso
- ✅ Detección automática del tiempo de colapso
- ✅ Informe técnico con tabla de métricas del servidor simulado

---

## 8. RESULTADOS Y DISCUSIÓN

### 8.1 Eficacia del Modelo EDO

El modelo EDO de segundo orden captura adecuadamente los tres regímenes de comportamiento de un servidor:

1. **Régimen estable:** Cuando `Re(r) < 0`, la carga decae a cero o a un valor de régimen permanente finito. Esto representa servidores bien dimensionados que pueden absorber picos de tráfico.

2. **Régimen oscilatorio:** Raíces complejas con parte real negativa generan oscilaciones amortiguadas, características de sistemas con retroalimentación activa del balanceador.

3. **Régimen de colapso:** Cuando `Re(r) > 0` o cuando la magnitud de `g(t)` supera la capacidad de disipación `b`, la carga crece sin límite hasta superar el umbral crítico.

### 8.2 Limitaciones del Modelo

- El modelo asume **coeficientes fijos** (salvo en Euler-Cauchy), mientras que en la realidad los parámetros de un servidor cambian dinámicamente (CPU throttling, garbage collection).
- No se modelan **efectos de latencia de red** ni la **cola de solicitudes** (teoría de colas M/M/1).
- La función `g(t)` es determinística; el tráfico real tiene componentes estocásticas.

### 8.3 Validación

La verificación de condiciones iniciales `y(0)` e `y'(0)` en la solución analítica confirma la corrección del método. La comparación visual de los tres casos de prueba muestra resultados coherentes con la teoría de sistemas dinámicos lineales.

---

## 9. RECOMENDACIONES

### Para el Diseño de Infraestructura de Servidores:

1. **Maximizar el coeficiente `b` (capacidad de procesamiento):** Un mayor amortiguamiento garantiza que el servidor disipe picos de carga más rápidamente. En términos de TI, esto equivale a optimizar el tiempo de procesamiento de solicitudes y liberar recursos (memoria, conexiones DB) eficientemente.

2. **Monitorear en tiempo real:** Implementar herramientas como Prometheus/Grafana para detectar cuando y(t) se acerca al umbral crítico, permitiendo escalar antes del colapso.

3. **Implementar auto-scaling con baja inercia (`a` pequeño):** Un `a` pequeño significa que el sistema puede ajustar su capacidad rápidamente. En AWS/Azure, esto equivale a políticas de scaling agresivas con tiempos de respuesta menores a 60 segundos.

4. **Dimensionar el umbral de colapso correctamente:** El umbral crítico debe establecerse al 70-80% de la capacidad máxima real, no al 100%, para dar margen de reacción.

5. **Usar modelos de orden superior para clústeres:** Para arquitecturas de microservicios con múltiples nodos, el modelo de orden 3 captura mejor el acoplamiento entre servicios.

6. **Protección ante DDoS:** Cuando `g(t)` es una carga constante elevada, el único mecanismo de defensa que el modelo sugiere es aumentar `b` o implementar rate-limiting (equivalente matemático a filtrar `g(t)` antes de que afecte al sistema).

### Para la Aplicación de EDOs en Tecnologías de la Información:

7. **Extender el modelo a EDOs estocásticas (SDEs)** para incorporar el carácter aleatorio del tráfico real, usando el proceso de Wiener como componente de ruido.

8. **Acoplar con modelos de colas M/M/1** para obtener predicciones más precisas del tiempo de respuesta promedio.

---

## 10. CONCLUSIONES

1. Las EDOs de segundo orden son una herramienta matemática efectiva para modelar la dinámica de carga de servidores, capturando comportamientos que los modelos estacionarios de teoría de colas no pueden describir: respuesta transitoria, oscilaciones y colapso.

2. El análisis de la ecuación característica y la clasificación de sus raíces permite predecir *a priori* si un servidor será estable, oscilatorio o inestable, únicamente a partir de los parámetros de hardware (a, b, c), sin necesidad de simulación.

3. El Método de Variación de Parámetros demostró ser el método más robusto para obtener la solución particular bajo cualquier perfil de tráfico g(t), especialmente cuando la forma funcional de la solución particular no es evidente.

4. La herramienta interactiva desarrollada en Streamlit + SymPy + Matplotlib permite democratizar el análisis de servidores: un ingeniero de TI puede evaluar escenarios de sobrecarga sin necesidad de conocimientos avanzados de cálculo diferencial.

5. Los tres casos de prueba (estable, oscilatorio, DDoS) validaron el modelo y demostraron su aplicabilidad práctica en el dimensionamiento de infraestructura tecnológica.

6. La integración de EDOs con herramientas computacionales modernas representa un puente efectivo entre las matemáticas teóricas y la ingeniería de sistemas, reforzando la relevancia de las ecuaciones diferenciales en la formación de ingenieros en TI.

---

## 11. REFERENCIAS

1. Boyce, W. E., & DiPrima, R. C. (2012). *Elementary Differential Equations and Boundary Value Problems* (10th ed.). John Wiley & Sons.

2. Zill, D. G. (2018). *A First Course in Differential Equations with Modeling Applications* (11th ed.). Cengage Learning.

3. Meyn, S., & Tweedie, R. L. (2009). *Markov Chains and Stochastic Stability*. Cambridge University Press.

4. Kleinrock, L. (1975). *Queueing Systems, Volume 1: Theory*. Wiley-Interscience.

5. SymPy Development Team. (2023). *SymPy: Python library for symbolic mathematics*. https://sympy.org

6. Streamlit Inc. (2023). *Streamlit Documentation*. https://docs.streamlit.io

7. AWS Documentation. (2024). *Amazon EC2 Auto Scaling*. https://docs.aws.amazon.com/autoscaling/

8. Strogatz, S. H. (2015). *Nonlinear Dynamics and Chaos* (2nd ed.). Westview Press.

---

*Informe elaborado para la Universidad de las Fuerzas Armadas – ESPE · Período Académico 2026*  
*Integrantes: Andy Jhonny · Lopez Ander · Andrade Darian · Muela Jordy*
