# PRESENTACIÓN DEL PROYECTO
<!-- DIAPOSITIVAS PARA EXPOSICIÓN ACADÉMICA -->
<!-- Estilo: Una diapositiva por sección --- -->

---

## 🖥️ DIAPOSITIVA 1 — PORTADA

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║   MODELADO DEL RENDIMIENTO DE SERVIDORES                    ║
║   Y TRÁFICO DE RED USANDO EDOs                              ║
║                                                              ║
║   Universidad de las Fuerzas Armadas – ESPE                 ║
║   Ecuaciones Diferenciales / Tecnologías de la Información  ║
║                                                              ║
║   Docente: Ing. NELSON VINUEZA                              ║
║                                                              ║
║   Integrantes:                                               ║
║     • Andy Jhonny                                           ║
║     • Lopez Ander                                           ║
║     • Andrade Darian                                        ║
║     • Muela Jordy                                           ║
║                                                              ║
║                       Junio 2026                            ║
╚══════════════════════════════════════════════════════════════╝
```

---

## 📌 DIAPOSITIVA 2 — PROBLEMA

### ¿Por qué los servidores fallan?

> **Un servidor no colapsa de golpe — colapsa gradualmente, y las matemáticas pueden predecirlo.**

| Situación | Consecuencia |
|-----------|-------------|
| 🟢 Tráfico normal | Servidor estable, carga se disipa |
| 🟡 Pico de tráfico | Oscilaciones, riesgo de saturación |
| 🔴 Ataque DDoS | Colapso inevitable sin intervención |

**Pregunta clave:**  
¿Podemos predecir *cuándo* un servidor va a colapsar *antes* de que ocurra?

> **Sí — usando Ecuaciones Diferenciales Ordinarias**

---

## 📐 DIAPOSITIVA 3 — EL MODELO MATEMÁTICO

### La EDO del Servidor

```
a·y''(t) + b·y'(t) + c·y(t) = g(t)
```

| Término | Significado en Servidores |
|---------|--------------------------|
| `y(t)` | Carga actual del servidor (CPU/Memoria) |
| `y'(t)` | Velocidad de cambio de carga |
| `y''(t)` | Aceleración de la carga (ráfagas) |
| `a` | Inercia del auto-scaling |
| `b` | Capacidad de disipación (procesamiento) |
| `c` | Control del balanceador de carga |
| `g(t)` | Tráfico externo entrante |

---

## 🔬 DIAPOSITIVA 4 — MÉTODO DE RESOLUCIÓN

### 4 Pasos para Resolver la EDO

```
┌─────────────────────────────────────────────────────────┐
│                                                         │
│  PASO 1: Ecuación característica                        │
│          a·r² + b·r + c = 0  →  hallar r₁, r₂          │
│                                                         │
│  PASO 2: Solución homogénea Yc(t)                       │
│          Modela la respuesta del hardware               │
│                                                         │
│  PASO 3: Solución particular Yp(t)                      │
│          Variación de Parámetros con g(t) ≠ 0           │
│                                                         │
│  PASO 4: Aplicar condiciones iniciales y(0), y'(0)      │
│          Obtener solución exacta y(t)                   │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

---

## ⚡ DIAPOSITIVA 5 — ANÁLISIS DE ESTABILIDAD

### Las raíces dicen todo

| Raíces del polinomio | Comportamiento | Estado |
|---------------------|---------------|--------|
| **r₁, r₂ < 0** (reales negativas) | Carga decae exponencialmente | 🟢 ESTABLE |
| **r = α ± βi** (α < 0) | Oscilaciones amortiguadas | 🟢 ESTABLE OSCILATORIO |
| **r = ±βi** (α = 0) | Oscilaciones sostenidas | 🟡 MARGINAL |
| **Re(r) > 0** | Carga crece → colapso | 🔴 INESTABLE |

**Regla de oro:** Si todas las raíces tienen parte real negativa → el servidor es estable.

---

## 📊 DIAPOSITIVA 6 — CASOS PRÁCTICOS

### Tres escenarios reales simulados

#### ✅ CASO 1: Servidor Amortiguado
```
a=1, b=5, c=6, g(t)=0
Raíces: r₁=-2, r₂=-3  →  ESTABLE
y(t) = 6e⁻²ᵗ - 4e⁻³ᵗ  →  decae a 0
```
*Servidor bien dimensionado que estabiliza solo su carga*

#### ⚡ CASO 2: Tráfico Senoidal (Uso Diario)
```
a=1, b=2, c=5, g(t)=sin(t)
Raíces: r = -1 ± 2i  →  OSCILATORIO AMORTIGUADO
```
*Representa ciclos de uso diurno/nocturno en la red*

#### 🔴 CASO 3: Ataque DDoS
```
a=1, b=0.2, c=1, g(t)=10·sin(t)·e⁻⁰·¹ᵗ, Umbral=3
```
*La baja capacidad de procesamiento (b=0.2) no puede disipar el tráfico DDoS → COLAPSO*

---

## 🛠️ DIAPOSITIVA 7 — HERRAMIENTA DESARROLLADA

### Aplicación Web Interactiva

```
┌──────────────────┬──────────────────────────────────────┐
│  PANEL LATERAL   │      PANEL PRINCIPAL                 │
│                  │                                      │
│  • Tipo de EDO   │  📊 GRÁFICA y(t) vs tiempo          │
│  • Coeficientes  │     - Curva de carga                 │
│    a, b, c       │     - Umbral crítico (rojo)           │
│  • Perfil g(t)   │     - Punto de colapso               │
│  • Cond. iniciales│                                     │
│  • Umbral colapso│  📋 MÉTRICAS DEL SERVIDOR            │
│                  │     - Carga máx/min/promedio          │
│  [▶ SIMULAR]     │     - Estado: ESTABLE / COLAPSO      │
│                  │                                      │
│                  │  🔬 RESOLUCIÓN PASO A PASO (ABAJO)   │
│                  │     - EDO en LaTeX                   │
│                  │     - Raíces, Yc, Yp, y(t) exacta   │
└──────────────────┴──────────────────────────────────────┘
```

**Tecnologías:** Python · Streamlit · SymPy · Matplotlib · NumPy

---

## 🔍 DIAPOSITIVA 8 — RESULTADOS CLAVE

### ¿Qué encontramos?

> 1. **El coeficiente `b` es el más crítico:** determina si el servidor puede sobrevivir a un pico de tráfico. Un `b` pequeño = colapso casi seguro ante g(t) grande.

> 2. **El umbral de colapso es predecible:** la solución analítica y(t) nos da exactamente el tiempo `t_c` en que la carga supera el límite.

> 3. **Las EDOs de orden 3 mejoran la precisión** en clústeres multi-nodo, capturando el acoplamiento entre servicios.

> 4. **La Variación de Parámetros es el método más robusto** para cualquier perfil de tráfico g(t), sin necesidad de adivinar la forma de la solución particular.

---

## 💡 DIAPOSITIVA 9 — RECOMENDACIONES DE TI

### ¿Cómo usamos esto en la vida real?

| Recomendación | Acción en Infraestructura |
|---------------|--------------------------|
| 📈 Aumentar `b` | Optimizar procesamiento: liberar recursos, reducir latencia |
| ⚡ Reducir `a` | Auto-scaling agresivo: escalar en < 60 seg |
| 🔒 Definir umbral al 75% | No al 100%: dejar margen de reacción |
| 🛡️ Filtrar g(t) | Rate-limiting, WAF, anti-DDoS (Cloudflare) |
| 📊 Monitoreo continuo | Prometheus + Grafana para detectar y(t) → umbral |

---

## ✅ DIAPOSITIVA 10 — CONCLUSIONES

### Lo que aprendimos

1. **Las EDOs modelan perfectamente** la dinámica transitoria de servidores — algo que los modelos estacionarios no pueden hacer.

2. **Las raíces del polinomio característico** son el indicador definitivo de estabilidad de un servidor.

3. **Un modelo matemático simple** (a·y'' + b·y' + c·y = g(t)) puede predecir colapsos de infraestructura con alta precisión.

4. **La herramienta Streamlit** democratiza el análisis: cualquier ingeniero puede simular escenarios sin saber cálculo diferencial.

5. **Las EDOs conectan las matemáticas con la ingeniería real:** desde las ecuaciones hasta el monitoreo de servidores en producción.

---

## 🏛️ DIAPOSITIVA 11 — CIERRE

```
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║         ¡GRACIAS POR SU ATENCIÓN!                           ║
║                                                              ║
║   "Las matemáticas son el lenguaje con el que Dios         ║
║    escribió el universo — y también los servidores."        ║
║                                                              ║
║   Universidad de las Fuerzas Armadas – ESPE                 ║
║   Ecuaciones Diferenciales / Tecnologías de la Información  ║
║                                                              ║
║   🖥️ App: http://localhost:8501                             ║
║   📄 Informe: informe.md                                    ║
║                                                              ║
║   Integrantes:                                               ║
║     • Andy Jhonny  • Lopez Ander                            ║
║     • Andrade Darian  • Muela Jordy                         ║
║                                                              ║
║   Docente: Ing. NELSON VINUEZA                              ║
╚══════════════════════════════════════════════════════════════╝
```

---

*Presentación generada para la Universidad de las Fuerzas Armadas – ESPE · 2026*
