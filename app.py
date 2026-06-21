"""
================================================================================
PROYECTO: Modelado del Rendimiento de Servidores y Tráfico de Red usando EDOs
INSTITUCIÓN: Universidad de las Fuerzas Armadas - ESPE
ASIGNATURA: Tecnologías de la Información / Ecuaciones Diferenciales
================================================================================
DESCRIPCIÓN:
    Aplicación web interactiva desarrollada en Streamlit que modela la sobrecarga
    de servidores y el tráfico de red mediante Ecuaciones Diferenciales Ordinarias
    (EDOs). Utiliza SymPy para resolución analítica con salida en LaTeX y
    Matplotlib para visualización profesional.

TECNOLOGÍAS:
    - Streamlit   → Interfaz web interactiva
    - SymPy       → Cálculo simbólico y solución analítica de EDOs
    - Matplotlib  → Gráficas profesionales de alta calidad
    - NumPy       → Computación numérica

EJECUCIÓN:
    streamlit run app.py
================================================================================
"""

import streamlit as st
import sympy as sp
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import warnings

warnings.filterwarnings("ignore")

# ──────────────────────────────────────────────────────────────────────────────
# CONFIGURACIÓN GLOBAL DE LA PÁGINA
# ──────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="EDOs - Modelado de Servidores | ESPE",
    page_icon="🖥️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ──────────────────────────────────────────────────────────────────────────────
# CSS PERSONALIZADO (MODO CLARO - FONDO BLANCO, DISEÑO PARA PROYECTOR)
# ──────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
        background-color: #FFFFFF !important;
        color: #0F172A !important;
    }
    .main .block-container {
        background-color: #FFFFFF;
        padding-top: 1rem;
        max-width: 1200px;
    }

    /* ── Encabezado institucional ── */
    .header-institucional {
        background: linear-gradient(135deg, #1e3a5f 0%, #2563EB 50%, #1e40af 100%);
        border-radius: 16px;
        padding: 28px 36px;
        color: white;
        margin-bottom: 24px;
        box-shadow: 0 8px 32px rgba(37,99,235,0.25);
        border: 1px solid rgba(255,255,255,0.1);
    }
    .header-title {
        font-size: 1.85rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        margin: 0 0 6px 0;
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }
    .header-subtitle {
        font-size: 1.05rem;
        font-weight: 400;
        opacity: 0.88;
        margin: 0 0 18px 0;
    }
    .header-meta {
        display: flex;
        gap: 32px;
        flex-wrap: wrap;
        font-size: 0.88rem;
        opacity: 0.92;
        border-top: 1px solid rgba(255,255,255,0.25);
        padding-top: 14px;
        margin-top: 6px;
    }
    .header-meta-item {
        display: flex;
        flex-direction: column;
        gap: 2px;
    }
    .header-meta-label {
        font-weight: 600;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        opacity: 0.75;
    }
    .header-meta-value {
        font-weight: 500;
        font-size: 0.92rem;
    }

    /* ── Tarjetas de sección ── */
    .section-card {
        background: #F8FAFC;
        border: 2px solid #E2E8F0;
        border-radius: 12px;
        padding: 22px 26px;
        margin-bottom: 20px;
    }
    .section-card-blue {
        background: #EFF6FF;
        border: 2px solid #BFDBFE;
        border-radius: 12px;
        padding: 22px 26px;
        margin-bottom: 20px;
    }
    .section-card-green {
        background: #F0FDF4;
        border: 2px solid #BBF7D0;
        border-radius: 12px;
        padding: 22px 26px;
        margin-bottom: 20px;
    }
    .section-card-red {
        background: #FFF1F2;
        border: 2px solid #FECDD3;
        border-radius: 12px;
        padding: 22px 26px;
        margin-bottom: 20px;
    }

    /* ── Títulos de sección ── */
    .section-title {
        font-size: 1.2rem;
        font-weight: 700;
        color: #1E3A5F;
        margin: 0 0 12px 0;
        display: flex;
        align-items: center;
        gap: 8px;
        padding-bottom: 10px;
        border-bottom: 2px solid #BFDBFE;
    }
    .step-badge {
        background: #2563EB;
        color: white;
        font-size: 0.75rem;
        font-weight: 700;
        padding: 3px 10px;
        border-radius: 20px;
        letter-spacing: 0.05em;
    }

    /* ── LaTeX y expresiones matemáticas ── */
    .stLatex {
        font-size: 1.15rem !important;
        text-align: center;
        padding: 12px;
        background: #F1F5F9;
        border-radius: 8px;
        border-left: 4px solid #2563EB;
        margin: 8px 0;
    }
    .math-explanation {
        font-size: 0.93rem;
        color: #334155;
        padding: 10px 14px;
        background: #F8FAFC;
        border-radius: 8px;
        border-left: 3px solid #93C5FD;
        margin: 8px 0;
        line-height: 1.6;
    }

    /* ── Sidebar estilo profesional ── */
    section[data-testid="stSidebar"] {
        background-color: #F8FAFC !important;
        border-right: 2px solid #E2E8F0;
    }
    section[data-testid="stSidebar"] .stMarkdown h2 {
        color: #1E3A5F;
        font-weight: 700;
        font-size: 1.1rem;
        border-bottom: 2px solid #2563EB;
        padding-bottom: 8px;
    }
    section[data-testid="stSidebar"] .stMarkdown h3 {
        color: #374151;
        font-weight: 600;
        font-size: 0.92rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
        margin-top: 16px;
    }

    /* ── Métricas y alertas ── */
    [data-testid="stMetric"] {
        background: #EFF6FF;
        border: 1px solid #BFDBFE;
        border-radius: 10px;
        padding: 12px 16px;
    }
    [data-testid="stMetricValue"] {
        color: #1E40AF !important;
        font-weight: 700 !important;
    }

    /* ── Divisor ── */
    hr {
        border: none;
        border-top: 2px solid #E2E8F0;
        margin: 20px 0;
    }

    /* ── Código ── */
    code {
        font-family: 'JetBrains Mono', monospace;
        background: #F1F5F9;
        padding: 2px 6px;
        border-radius: 4px;
        font-size: 0.88rem;
        color: #1E3A5F;
    }

    /* ── Separador de sección ── */
    .justificacion-header {
        background: linear-gradient(90deg, #1e3a5f, #2563EB);
        color: white;
        border-radius: 10px;
        padding: 14px 22px;
        font-size: 1.1rem;
        font-weight: 700;
        letter-spacing: 0.02em;
        margin: 32px 0 20px 0;
        display: flex;
        align-items: center;
        gap: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────────
# ENCABEZADO INSTITUCIONAL
# ──────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-institucional">
    <div class="header-title">
        📡 Modelado del Rendimiento de Servidores y Tráfico de Red usando EDOs
    </div>
    <div class="header-subtitle">
        Simulación y análisis de la sobrecarga de servidores mediante Ecuaciones Diferenciales Ordinarias
    </div>
    <div class="header-meta">
        <div class="header-meta-item">
            <span class="header-meta-label">🏛️ Institución</span>
            <span class="header-meta-value">Universidad de las Fuerzas Armadas – ESPE</span>
        </div>
        <div class="header-meta-item">
            <span class="header-meta-label">📚 Asignatura</span>
            <span class="header-meta-value">Ecuaciones Diferenciales / Tecnologías de la Información</span>
        </div>
        <div class="header-meta-item">
            <span class="header-meta-label">👩‍💼 Docente</span>
            <span class="header-meta-value">Ing. NELSON VINUEZA</span>
        </div>
        <div class="header-meta-item">
            <span class="header-meta-label">👥 Integrantes del Grupo</span>
            <span class="header-meta-value">Andy Jhonny · Lopez Ander · Andrade Darian · Muela Jordy</span>
        </div>
        <div class="header-meta-item">
            <span class="header-meta-label">📅 Período</span>
            <span class="header-meta-value">2026 – Período Académico</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────────
# VARIABLES SIMBÓLICAS GLOBALES
# ──────────────────────────────────────────────────────────────────────────────
t, C1, C2, C3 = sp.symbols('t C1 C2 C3')
y = sp.Function('y')

# ──────────────────────────────────────────────────────────────────────────────
# FUNCIONES AUXILIARES
# ──────────────────────────────────────────────────────────────────────────────

def safe_sympify(expr_str: str):
    allowed = {
        'sin': sp.sin, 'cos': sp.cos, 'tan': sp.tan,
        'exp': sp.exp, 'log': sp.log, 'sqrt': sp.sqrt,
        'pi': sp.pi, 'E': sp.E, 'e': sp.E,
        't': t, '**': '**',
    }
    try:
        expr = sp.sympify(expr_str.strip(), locals={'t': t, **allowed})
        return expr, None
    except Exception as ex:
        return None, str(ex)


def raices_ecuacion_caracteristica(a_val, b_val, c_val, order: int, a3=None):
    r = sp.Symbol('r')
    if order == 2:
        poly = a_val * r**2 + b_val * r + c_val
    else:
        poly = a3 * r**3 + a_val * r**2 + b_val * r + c_val
    roots = sp.solve(poly, r)
    return poly, roots


def construir_solucion_homogenea(roots, order: int):
    Yc = sp.Integer(0)
    desc_parts = []

    roots_counted = []
    for r_val in roots:
        found = False
        for item in roots_counted:
            if sp.simplify(item[0] - r_val) == 0:
                item[1] += 1
                found = True
                break
        if not found:
            roots_counted.append([r_val, 1])

    const_idx = 1
    for r_val, mult in roots_counted:
        r_simplified = sp.simplify(r_val)
        real_part = sp.re(r_simplified)
        imag_part = sp.im(r_simplified)

        imag_numeric = complex(sp.N(imag_part)).real
        real_numeric = complex(sp.N(real_part)).real

        if abs(imag_numeric) < 1e-9:
            for m in range(mult):
                const = sp.Symbol(f'C{const_idx}')
                term = const * t**m * sp.exp(r_simplified * t)
                Yc += term
                if m == 0:
                    desc_parts.append(
                        f"C_{{{const_idx}}} e^{{{sp.latex(r_simplified)} t}}"
                    )
                else:
                    desc_parts.append(
                        f"C_{{{const_idx}}} t^{m} e^{{{sp.latex(r_simplified)} t}}"
                    )
                const_idx += 1
        else:
            alpha = sp.re(r_simplified)
            beta  = sp.Abs(sp.im(r_simplified))
            alpha_s = sp.latex(sp.nsimplify(alpha, rational=False))
            beta_s  = sp.latex(sp.nsimplify(beta,  rational=False))
            for m in range(mult):
                cA = sp.Symbol(f'C{const_idx}')
                cB = sp.Symbol(f'C{const_idx+1}')
                term = (t**m * sp.exp(alpha * t) *
                        (cA * sp.cos(beta * t) + cB * sp.sin(beta * t)))
                Yc += term
                prefix = f"t^{m}" if m > 0 else ""
                desc_parts.append(
                    f"C_{{{const_idx}}} {prefix} e^{{{alpha_s} t}} \\cos({beta_s} t) + "
                    f"C_{{{const_idx+1}}} {prefix} e^{{{alpha_s} t}} \\sin({beta_s} t)"
                )
                const_idx += 2
            break

    return Yc, " + ".join(desc_parts) if desc_parts else "0"


def resolver_edo_completa(a_val, b_val, c_val, g_expr, y0, dy0, order=2,
                           a3_val=None, d2y0=None):
    if order == 2:
        if g_expr == 0 or g_expr == sp.Integer(0):
            ode = a_val*y(t).diff(t,2) + b_val*y(t).diff(t) + c_val*y(t)
        else:
            ode = a_val*y(t).diff(t,2) + b_val*y(t).diff(t) + c_val*y(t) - g_expr

        sol_general = sp.dsolve(
            ode, y(t),
            ics={y(0): y0, y(t).diff(t).subs(t, 0): dy0}
        )
        return {
            'sol_general': sol_general.rhs,
            'ode_expr': ode,
        }
    else:
        if g_expr == 0 or g_expr == sp.Integer(0):
            ode = a3_val*y(t).diff(t,3) + a_val*y(t).diff(t,2) + b_val*y(t).diff(t) + c_val*y(t)
        else:
            ode = a3_val*y(t).diff(t,3) + a_val*y(t).diff(t,2) + b_val*y(t).diff(t) + c_val*y(t) - g_expr

        sol_general = sp.dsolve(
            ode, y(t),
            ics={
                y(0): y0,
                y(t).diff(t).subs(t, 0): dy0,
                y(t).diff(t,2).subs(t, 0): d2y0,
            }
        )
        return {
            'sol_general': sol_general.rhs,
            'ode_expr': ode,
        }


def evaluar_solucion_numerica(sol_expr, t_vals):
    try:
        f_num = sp.lambdify(t, sol_expr, modules=['numpy'])
        y_vals = f_num(t_vals)
        if np.isscalar(y_vals) or (hasattr(y_vals, 'shape') and y_vals.shape == ()):
            y_vals = np.full_like(t_vals, float(np.real(y_vals)), dtype=float)
        elif np.iscomplexobj(y_vals):
            y_vals = np.real(y_vals)
        return np.array(y_vals, dtype=float)
    except Exception:
        y_vals = []
        for tv in t_vals:
            try:
                v = complex(sol_expr.subs(t, tv))
                y_vals.append(v.real)
            except Exception:
                y_vals.append(np.nan)
        return np.array(y_vals, dtype=float)


def graficar_solucion(t_vals, y_vals, umbral, titulo="Respuesta del Sistema"):
    fig, ax = plt.subplots(figsize=(13, 6))
    fig.patch.set_facecolor('#FFFFFF')
    ax.set_facecolor('#FFFFFF')

    ax.fill_between(t_vals, y_vals, alpha=0.08, color='#2563EB')

    ax.plot(
        t_vals, y_vals,
        color='#1D4ED8',
        linewidth=3.2,
        label='$y(t)$ — Carga del servidor',
        zorder=5,
        solid_capstyle='round',
    )

    ax.axhline(
        y=umbral,
        color='#DC2626',
        linewidth=2.5,
        linestyle='--',
        label=f'Umbral crítico de colapso = {umbral}',
        zorder=4,
        alpha=0.85,
    )

    ylim_top = ax.get_ylim()[1]
    if ylim_top > umbral:
        ax.axhspan(umbral, ylim_top, alpha=0.04, color='#DC2626')

    above = y_vals > umbral
    crossings = np.where(np.diff(above.astype(int)))[0]
    if len(crossings) > 0:
        idx = crossings[0]
        t_cross = t_vals[idx]
        ax.axvline(
            x=t_cross,
            color='#DC2626',
            linewidth=2.0,
            linestyle=':',
            alpha=0.7,
            label=f'Colapso detectado en t ≈ {t_cross:.2f} s',
            zorder=3,
        )
        ax.plot(t_cross, umbral, 'o', color='#DC2626', markersize=10,
                zorder=6, label='Punto de cruce', markeredgecolor='white',
                markeredgewidth=2)

    ax.plot(t_vals[0], y_vals[0], 'o', color='#059669', markersize=9,
            zorder=7, label=f'$y(0) = {y_vals[0]:.3f}$',
            markeredgecolor='white', markeredgewidth=2)

    ax.grid(True, linestyle='--', linewidth=0.7, color='#CBD5E1', alpha=0.8)
    ax.set_xlabel('Tiempo $t$ (segundos)', fontsize=14, fontweight='600',
                  color='#1E293B', labelpad=10)
    ax.set_ylabel('Carga del Servidor $y(t)$', fontsize=14, fontweight='600',
                  color='#1E293B', labelpad=10)
    ax.set_title(titulo, fontsize=16, fontweight='700',
                 color='#0F172A', pad=16)

    for spine in ax.spines.values():
        spine.set_edgecolor('#CBD5E1')
        spine.set_linewidth(1.2)

    legend = ax.legend(
        fontsize=11,
        framealpha=0.95,
        edgecolor='#CBD5E1',
        facecolor='white',
        loc='upper right',
        frameon=True,
    )
    legend.get_frame().set_linewidth(1.2)

    ax.tick_params(axis='both', which='major', labelsize=11,
                   colors='#374151', width=1.2, length=5)

    plt.tight_layout(pad=2.0)
    return fig


# ──────────────────────────────────────────────────────────────────────────────
# PANEL LATERAL — CONFIGURACIÓN DINÁMICA E INTERACTIVA
# ──────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Panel de Configuración")
    st.markdown("Modifica los parámetros del sistema de servidor en tiempo real.")

    st.markdown("### 🏗️ Arquitectura del Sistema")
    arch = st.selectbox(
        "Tipo de servidor",
        options=["Servidor Estándar (Orden 2)", "Clúster Complejo (Orden 3)"],
        index=0,
        help="Orden 2: modelo con inercia y amortiguamiento. Orden 3: clústeres con acoplamiento complejo.",
    )
    order = 2 if "2" in arch else 3

    st.markdown("### 🩺 Estado del Servidor")
    estado = st.selectbox(
        "Condición del sistema",
        options=[
            "Saludable (Coeficientes Constantes)",
            "Con Fuga de Memoria (Euler-Cauchy / Coeficientes Variables)",
        ],
        index=0,
    )
    euler_cauchy = "Euler" in estado

    st.divider()

    st.markdown("### 📐 Coeficientes de la EDO")
    col_a, col_b = st.columns(2)
    with col_a:
        if order == 3:
            a3_val_input = st.number_input(
                "a₃ — Grado de acoplamiento",
                value=1.0, step=0.5, format="%.2f",
            )
        a_val_input = st.number_input(
            "a — Inercia de Auto-escalado",
            value=1.0, step=0.5, format="%.2f",
        )
    with col_b:
        b_val_input = st.number_input(
            "b — Capacidad de Procesamiento",
            value=3.0, step=0.5, format="%.2f",
        )
        c_val_input = st.number_input(
            "c — Agresividad del Balanceador",
            value=2.0, step=0.5, format="%.2f",
        )

    st.divider()

    st.markdown("### 📶 Patrón de Tráfico Entrante g(t)")
    g_opciones = {
        "Sin tráfico (Homogénea)": "0",
        "Carga senoidal": "sin(t)",
        "Pulso coseno": "cos(2*t)",
        "Carga exponencial": "exp(-t)",
        "Pico de tráfico": "10*sin(t)*exp(-0.1*t)",
        "Carga constante (DDoS)": "5",
        "Personalizada…": "__custom__",
    }
    g_preset = st.selectbox("Perfil de tráfico predefinido", list(g_opciones.keys()))

    if g_opciones[g_preset] == "__custom__":
        g_input_str = st.text_input(
            "Ingresa g(t) usando notación Python",
            value="3*sin(2*t)",
            placeholder="Ej: 5*sin(t) + exp(-t)",
        )
    else:
        g_input_str = g_opciones[g_preset]
        st.code(f"g(t) = {g_input_str}", language="python")

    st.divider()

    st.markdown("### 🎯 Condiciones Iniciales")
    ci_col1, ci_col2 = st.columns(2)
    with ci_col1:
        y0_input = st.number_input("y(0) — Carga inicial", value=0.0, step=0.5, format="%.2f")
    with ci_col2:
        dy0_input = st.number_input("y'(0) — Tasa de cambio inicial", value=0.0, step=0.5, format="%.2f")
    if order == 3:
        d2y0_input = st.number_input("y''(0) — Aceleración de carga inicial", value=0.0, step=0.5, format="%.2f")
    else:
        d2y0_input = 0.0

    st.divider()

    st.markdown("### 🕐 Parámetros de Simulación")
    t_max = st.slider("Tiempo máximo de simulación (s)", min_value=5, max_value=60, value=20, step=5)
    umbral_colapso = st.number_input("🔴 Umbral Crítico de Colapso", value=5.0, step=0.5, format="%.1f")

    st.divider()
    calcular = st.button("▶ EJECUTAR SIMULACIÓN", use_container_width=True, type="primary")

# ──────────────────────────────────────────────────────────────────────────────
# ESTADO INICIAL — si no se ha ejecutado la simulación
# ──────────────────────────────────────────────────────────────────────────────
if not calcular:
    st.markdown("""
    <div class="section-card-blue">
        <div class="section-title">🚀 Instrucciones de Uso</div>
    </div>
    """, unsafe_allow_html=True)

    col_g1, col_g2, col_g3 = st.columns(3)
    with col_g1:
        st.markdown("""
        <div class="section-card">
        <b>1️⃣ Configurar el Sistema</b><br><br>
        Usa el panel lateral izquierdo para:
        <ul>
          <li>Seleccionar la arquitectura (Orden 2 o 3)</li>
          <li>Elegir el estado del servidor</li>
          <li>Ajustar los coeficientes a, b, c</li>
          <li>Definir el patrón de tráfico g(t)</li>
          <li>Establecer condiciones iniciales</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_g2:
        st.markdown("""
        <div class="section-card">
        <b>2️⃣ Ejecutar la Simulación</b><br><br>
        Presiona el botón <b>"▶ EJECUTAR SIMULACIÓN"</b> para:
        <ul>
          <li>Ver la gráfica de y(t) al instante</li>
          <li>Obtener métricas del servidor</li>
          <li>Detectar colapsos automáticamente</li>
          <li>Ver resolución analítica completa</li>
          <li>Leer la justificación de cada paso</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    with col_g3:
        st.markdown("""
        <div class="section-card">
        <b>3️⃣ Analizar Resultados</b><br><br>
        Observa en la sección de resultados:
        <ul>
          <li>Gráfica de y(t) vs tiempo</li>
          <li>Umbral crítico de colapso (rojo)</li>
          <li>Alertas de colapso o estabilidad</li>
          <li>Tiempo exacto de colapso (si aplica)</li>
          <li>Justificación matemática completa</li>
        </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 💡 Ejemplos Típicos para la Presentación")
    ej_cols = st.columns(3)

    with ej_cols[0]:
        st.markdown("""
        <div class="section-card-green">
        <b>✅ Servidor Estable Amortiguado</b><br>
        <code>a=1, b=5, c=6, g(t)=0</code><br>
        y(0)=2, y'(0)=0<br><br>
        <i>Demuestra un servidor que estabiliza su carga naturalmente.</i>
        </div>
        """, unsafe_allow_html=True)

    with ej_cols[1]:
        st.markdown("""
        <div class="section-card">
        <b>⚡ Respuesta Oscilatoria (Tráfico Senoidal)</b><br>
        <code>a=1, b=2, c=5, g(t)=sin(t)</code><br>
        y(0)=0, y'(0)=1<br><br>
        <i>Demuestra oscilaciones bajo tráfico periódico (patrones diarios).</i>
        </div>
        """, unsafe_allow_html=True)

    with ej_cols[2]:
        st.markdown("""
        <div class="section-card-red">
        <b>🔴 Colapso por DDoS</b><br>
        <code>a=1, b=0.2, c=1, g(t)=10*sin(t)</code><br>
        y(0)=0, y'(0)=0, Umbral=3<br><br>
        <i>Simula un ataque DDoS que colapsa el servidor.</i>
        </div>
        """, unsafe_allow_html=True)

# ──────────────────────────────────────────────────────────────────────────────
# EJECUCIÓN DE LA SIMULACIÓN AL PRESIONAR EL BOTÓN
# ──────────────────────────────────────────────────────────────────────────────
if calcular:
    # ─── Parsear g(t) ───
    g_expr, g_error = safe_sympify(g_input_str)
    if g_error or g_expr is None:
        st.error(f"""
        ❌ **Error en la función g(t):** No se pudo interpretar `{g_input_str}`.

        **Causa:** {g_error}

        **Sugerencias:**
        - Usa `*` para multiplicación: `3*sin(t)` no `3sin(t)`
        - Usa `**` para potencias: `t**2` no `t^2`
        - Funciones válidas: `sin`, `cos`, `exp`, `log`, `sqrt`
        - Variable independiente: solo `t`
        """)
        st.stop()

    a_s = sp.Rational(a_val_input).limit_denominator(100)
    b_s = sp.Rational(b_val_input).limit_denominator(100)
    c_s = sp.Rational(c_val_input).limit_denominator(100)
    a3_s = sp.Rational(a3_val_input if order == 3 else 1).limit_denominator(100)

    tipo_estado = "Saludable" if not euler_cauchy else "Fuga de Memoria (Euler-Cauchy)"
    tipo_edo = "Homogénea" if (g_expr == sp.Integer(0) or str(g_expr) == "0") else "No Homogénea"

    # ─── Resolver la EDO ───
    try:
        with st.spinner("🔄 Resolviendo EDO con SymPy... por favor espera."):
            resultado = resolver_edo_completa(
                a_val=a_s, b_val=b_s, c_val=c_s,
                g_expr=g_expr,
                y0=sp.Rational(y0_input).limit_denominator(100),
                dy0=sp.Rational(dy0_input).limit_denominator(100),
                order=order,
                a3_val=a3_s if order == 3 else None,
                d2y0=sp.Rational(d2y0_input).limit_denominator(100) if order == 3 else None,
            )

        sol_final = resultado['sol_general']
        sol_final_simplified = sp.simplify(sol_final)

    except Exception as ex:
        st.error(f"""
        ❌ **Error al resolver la EDO:**

        SymPy no pudo resolver analíticamente esta combinación de parámetros.

        **Detalles técnicos:** `{str(ex)[:300]}`

        **Sugerencias:**
        - Verifica que los coeficientes no sean todos cero
        - Prueba con g(t) más simple (ej. `sin(t)` o `0`)
        """)
        st.stop()

    # ─── Evaluación numérica ───
    t_vals = np.linspace(0.001 if euler_cauchy else 0.0, t_max, 2000)

    with st.spinner("📈 Generando visualización..."):
        y_vals = evaluar_solucion_numerica(sol_final_simplified, t_vals)

    nan_ratio = np.sum(np.isnan(y_vals)) / len(y_vals)
    if nan_ratio > 0.8:
        st.error("⚠️ La solución genera valores inválidos. Ajusta los parámetros o usa g(t) más simple.")
        st.stop()

    y_vals_clean = y_vals[np.isfinite(y_vals)]
    if len(y_vals_clean) == 0:
        st.error("No se pudieron calcular valores finitos. Revisa los parámetros.")
        st.stop()

    y_max_val   = np.max(np.abs(y_vals_clean))
    y_mean_val  = np.mean(y_vals_clean)
    y_final_val = y_vals_clean[-1]

    # ════════════════════════════════════════════════════════════════════════
    # ▶▶ SECCIÓN 1: GRÁFICA PRINCIPAL — SIEMPRE PRIMERO
    # ════════════════════════════════════════════════════════════════════════
    st.markdown("""
    <div class="section-card-blue">
        <div class="section-title">
            📊 Simulación del Rendimiento del Servidor en el Tiempo
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Métricas del sistema
    mc1, mc2, mc3, mc4 = st.columns(4)
    with mc1:
        st.metric("📈 Carga Máxima", f"{y_max_val:.3f}")
    with mc2:
        st.metric("📊 Carga Promedio", f"{y_mean_val:.3f}")
    with mc3:
        st.metric("🏁 Carga Final (t_max)", f"{y_final_val:.3f}")
    with mc4:
        st.metric("🔴 Umbral Crítico", f"{umbral_colapso:.1f}")

    # ── Gráfica principal ──
    titulo_grafica = (
        f"Simulación de Carga del Servidor — "
        f"{'Orden 2' if order == 2 else 'Orden 3'} | "
        f"a={float(a_s):.2f}, b={float(b_s):.2f}, c={float(c_s):.2f} | "
        f"g(t)={g_input_str}"
    )
    fig = graficar_solucion(t_vals, y_vals, umbral_colapso, titulo_grafica)
    st.pyplot(fig, use_container_width=True)

    # ── Detección de colapso ──
    above_threshold = y_vals > umbral_colapso
    crossings = np.where(np.diff(above_threshold.astype(int)) > 0)[0]

    st.markdown("### 🔍 Análisis de Estabilidad y Umbral de Colapso")

    if len(crossings) > 0:
        t_colapso = t_vals[crossings[0]]
        y_colapso = y_vals[crossings[0]]
        st.error(f"""
        🚨 **¡ALERTA CRÍTICA: COLAPSO DEL SERVIDOR DETECTADO!**

        El sistema cruza el umbral crítico en:

        **t ≈ {t_colapso:.4f} segundos**  |  **y({t_colapso:.2f}) ≈ {y_colapso:.4f}**

        **Umbral de colapso:** {umbral_colapso}

        **Recomendación de TI:** Implementar auto-escalado inmediato, aumentar 
        la capacidad de procesamiento (coeficiente b) o reducir el tráfico 
        mediante rate-limiting.
        """)
        if len(crossings) > 1:
            st.markdown("**Momentos adicionales de cruce del umbral:**")
            cruce_data = []
            for idx in crossings[:5]:
                cruce_data.append({
                    "Cruce #": len(cruce_data) + 1,
                    "Tiempo t (s)": f"{t_vals[idx]:.4f}",
                    "Carga y(t)": f"{y_vals[idx]:.4f}",
                    "Estado": "⬆️ Sobrecarga" if above_threshold[idx+1] else "⬇️ Recuperación",
                })
            st.table(cruce_data)
    else:
        margen = umbral_colapso - np.max(y_vals_clean)
        st.success(f"""
        ✅ **SISTEMA ESTABLE — No se detectó colapso del servidor**

        La carga máxima alcanzada fue **y_max = {np.max(y_vals_clean):.4f}**, 
        por debajo del umbral crítico de **{umbral_colapso}**.

        **Margen de seguridad:** {margen:.4f} unidades ({(margen/umbral_colapso*100):.1f}% del umbral)

        El sistema puede absorber picos adicionales de hasta {margen:.2f} unidades.
        """)

    # ── Tablas de informe técnico ──
    st.markdown("### 📋 Informe Técnico del Sistema")
    col_rep1, col_rep2 = st.columns(2)

    with col_rep1:
        st.markdown("""
        <div class="section-card">
        <b>📌 Resumen de la EDO Modelada</b>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        | Parámetro | Valor |
        |-----------|-------|
        | Orden de la EDO | {order} |
        | Tipo | {tipo_edo} |
        | Estado | {tipo_estado} |
        | Coef. a (Inercia) | {float(a_s):.4f} |
        | Coef. b (Procesamiento) | {float(b_s):.4f} |
        | Coef. c (Balanceador) | {float(c_s):.4f} |
        | g(t) — Tráfico | `{g_input_str}` |
        | y(0) | {y0_input} |
        | y'(0) | {dy0_input} |
        | Tiempo simulado | {t_max} s |
        """)
        st.markdown("</div>", unsafe_allow_html=True)

    with col_rep2:
        st.markdown("""
        <div class="section-card">
        <b>📊 Estadísticas del Servidor Simulado</b>
        """, unsafe_allow_html=True)
        st.markdown(f"""
        | Métrica | Valor |
        |---------|-------|
        | Carga máxima | {np.max(y_vals_clean):.4f} |
        | Carga mínima | {np.min(y_vals_clean):.4f} |
        | Carga promedio | {np.mean(y_vals_clean):.4f} |
        | Desviación estándar | {np.std(y_vals_clean):.4f} |
        | Carga en t=0 | {y_vals[0]:.4f} |
        | Carga en t={t_max} | {y_vals_clean[-1]:.4f} |
        | Umbral crítico | {umbral_colapso} |
        | Estado final | {"⚠️ CRÍTICO" if y_vals_clean[-1] > umbral_colapso else "✅ ESTABLE"} |
        | Colapso detectado | {"🔴 SÍ" if len(crossings) > 0 else "🟢 NO"} |
        """)
        st.markdown("</div>", unsafe_allow_html=True)

    plt.close('all')

    # ════════════════════════════════════════════════════════════════════════
    # ▶▶ SECCIÓN 2: JUSTIFICACIÓN MATEMÁTICA COMPLETA — DEBAJO DE LA GRÁFICA
    # ════════════════════════════════════════════════════════════════════════
    st.markdown("""
    <div class="justificacion-header">
        🔬 Justificación Matemática — Resolución Analítica Paso a Paso
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="math-explanation">
    <b>¿Por qué usamos EDOs para modelar servidores?</b><br>
    Un servidor bajo carga es un <b>sistema dinámico lineal</b>: su estado en cada instante
    depende de su estado anterior y de las solicitudes entrantes. La EDO captura exactamente
    esta relación: el término <b>y''(t)</b> representa las ráfagas de peticiones (aceleración
    de carga), <b>y'(t)</b> la velocidad de procesamiento y <b>y(t)</b> la carga acumulada.
    El forzamiento <b>g(t)</b> es el tráfico externo que el servidor debe absorber.
    </div>
    """, unsafe_allow_html=True)

    # ── PASO 0: EDO planteada ──
    st.markdown("""
    <div class="section-card-blue">
        <div class="section-title">
            <span class="step-badge">PASO 0</span>
            Planteamiento del Modelo Matemático
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_info1, col_info2, col_info3 = st.columns(3)
    with col_info1:
        st.metric("Tipo de EDO", tipo_edo)
    with col_info2:
        st.metric("Estado del Sistema", "Saludable" if not euler_cauchy else "Fuga Mem.")
    with col_info3:
        st.metric("Orden", str(order))

    if order == 2:
        if not euler_cauchy:
            latex_ode = (
                rf"{sp.latex(a_s)} y''(t) + {sp.latex(b_s)} y'(t) + "
                rf"{sp.latex(c_s)} y(t) = {sp.latex(g_expr)}"
            )
        else:
            latex_ode = (
                rf"{sp.latex(a_s)} t^2 y''(t) + {sp.latex(b_s)} t\, y'(t) + "
                rf"{sp.latex(c_s)} y(t) = {sp.latex(g_expr)}"
            )
    else:
        if not euler_cauchy:
            latex_ode = (
                rf"{sp.latex(a3_s)} y'''(t) + {sp.latex(a_s)} y''(t) + "
                rf"{sp.latex(b_s)} y'(t) + {sp.latex(c_s)} y(t) = {sp.latex(g_expr)}"
            )
        else:
            latex_ode = (
                rf"{sp.latex(a3_s)} t^3 y'''(t) + {sp.latex(a_s)} t^2 y''(t) + "
                rf"{sp.latex(b_s)} t\, y'(t) + {sp.latex(c_s)} y(t) = {sp.latex(g_expr)}"
            )

    st.markdown("**Ecuación diferencial del sistema de servidor:**")
    st.latex(latex_ode)

    st.markdown("""
    <div class="math-explanation">
    <b>Interpretación física:</b> Esta ecuación describe cómo evoluciona la carga y(t)
    del servidor en el tiempo. El lado izquierdo representa la <b>dinámica interna del
    hardware</b> (inercia, disipación y retroalimentación del balanceador). El lado
    derecho g(t) es el <b>tráfico externo</b> que actúa como fuerza externa sobre el sistema.
    Resolver esta ecuación nos dice exactamente cuánta carga tendrá el servidor en
    cada momento del tiempo, incluyendo si llegará o no al umbral de colapso.
    </div>
    """, unsafe_allow_html=True)

    # ── PASO 1: Ecuación Característica y Raíces ──
    st.markdown("""
    <div class="section-card">
        <div class="section-title">
            <span class="step-badge">PASO 1</span>
            Ecuación Característica y sus Raíces
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="math-explanation">
    <b>¿Por qué la ecuación característica?</b><br>
    Para resolver la parte homogénea de la EDO, proponemos la solución de la forma
    <b>y = e<sup>rt</sup></b>. Al sustituir en la EDO (con g=0), los términos exponenciales
    se cancelan y obtenemos un <b>polinomio algebraico en r</b>: la ecuación característica.
    Sus raíces determinan completamente el comportamiento del sistema:
    raíces negativas → estabilidad; raíces positivas → colapso; raíces complejas → oscilaciones.
    </div>
    """, unsafe_allow_html=True)

    if not euler_cauchy:
        poly_char, roots_char = raices_ecuacion_caracteristica(
            a_s, b_s, c_s, order,
            a3=a3_s if order == 3 else None
        )
    else:
        m = sp.Symbol('m')
        if order == 2:
            poly_char = a_s * m * (m - 1) + b_s * m + c_s
        else:
            poly_char = (a3_s * m*(m-1)*(m-2) + a_s * m*(m-1) + b_s * m + c_s)
        roots_char = sp.solve(poly_char, m)

    st.markdown(f"**{'Polinomio' if not euler_cauchy else 'Ecuación indicial'} característico:**")
    latex_poly = sp.latex(poly_char) + " = 0"
    st.latex(latex_poly.replace("m", r"r") if not euler_cauchy else latex_poly)

    st.markdown("**Raíces obtenidas:**")
    raices_cols = st.columns(min(len(roots_char), 4))
    for i, r_val in enumerate(roots_char):
        with raices_cols[i % len(raices_cols)]:
            r_simplified = sp.nsimplify(sp.simplify(r_val), rational=False)
            label = "r" if not euler_cauchy else "m"
            st.latex(rf"{label}_{{{i+1}}} = {sp.latex(r_simplified)}")

    real_parts_all = [float(sp.re(sp.N(r))) for r in roots_char]
    imag_parts_all = [abs(float(sp.im(sp.N(r)))) for r in roots_char]
    has_complex  = any(ip > 1e-9 for ip in imag_parts_all)
    all_negative = all(rp < 0 for rp in real_parts_all)
    any_positive = any(rp > 0 for rp in real_parts_all)

    if has_complex:
        tipo_raiz = "⚡ Raíces complejas conjugadas → Respuesta oscilatoria"
    elif len(set([round(float(sp.re(sp.N(r))), 8) for r in roots_char])) < len(roots_char):
        tipo_raiz = "🔁 Raíces reales repetidas → Respuesta crítica (resonancia)"
    else:
        tipo_raiz = "📉 Raíces reales distintas → Respuesta exponencial"

    if any_positive:
        estabilidad = "🔴 **Sistema INESTABLE** — La carga crece indefinidamente"
        est_expl = """
        <div class="math-explanation" style="border-left-color:#DC2626;">
        <b>¿Qué implica la inestabilidad en un servidor?</b><br>
        Al tener raíces con parte real positiva, la solución y(t) contiene términos
        de la forma <b>e<sup>rt</sup></b> con r > 0. Esto significa que la carga crece
        <b>exponencialmente</b> sin límite. En la práctica: el servidor acumula solicitudes
        más rápido de lo que puede procesarlas → colapso inevitable sin intervención.
        <b>Acción recomendada:</b> aumentar b (capacidad de procesamiento) o implementar
        rate-limiting para reducir g(t).
        </div>
        """
    elif all_negative:
        estabilidad = "🟢 **Sistema ESTABLE** — La respuesta transitoria decae a cero"
        est_expl = """
        <div class="math-explanation" style="border-left-color:#059669;">
        <b>¿Qué implica la estabilidad en un servidor?</b><br>
        Todas las raíces tienen parte real negativa, por lo que los términos <b>e<sup>rt</sup></b>
        decaen a cero con el tiempo. Esto significa que la respuesta transitoria (el comportamiento
        inicial del servidor) se disipa y el sistema alcanza un <b>estado estacionario estable</b>.
        El servidor puede absorber el tráfico g(t) sin colapsar, siempre que el estado
        estacionario esté por debajo del umbral crítico.
        </div>
        """
    else:
        estabilidad = "🟡 **Sistema MARGINALMENTE ESTABLE** — Oscilación sostenida"
        est_expl = """
        <div class="math-explanation" style="border-left-color:#D97706;">
        <b>¿Qué implica la estabilidad marginal en un servidor?</b><br>
        Existen raíces con parte real nula (puramente imaginarias). Esto genera
        <b>oscilaciones sostenidas</b> que nunca se amortiguan ni crecen. En la práctica,
        el servidor oscila indefinidamente entre estados de alta y baja carga.
        Cualquier perturbación adicional puede llevar al sistema a la inestabilidad.
        <b>Acción recomendada:</b> aumentar ligeramente b para garantizar amortiguamiento.
        </div>
        """

    st.info(tipo_raiz)
    st.markdown(f"**Análisis de estabilidad:** {estabilidad}")
    st.markdown(est_expl, unsafe_allow_html=True)

    # ── PASO 2: Solución Homogénea (Yc) ──
    st.markdown("""
    <div class="section-card">
        <div class="section-title">
            <span class="step-badge">PASO 2</span>
            Solución Homogénea Y<sub>c</sub>(t) — Respuesta Transitoria del Hardware
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="math-explanation">
    <b>¿Qué es Y<sub>c</sub>(t) y qué modela en el servidor?</b><br>
    La solución homogénea (o complementaria) modela la <b>respuesta transitoria</b>
    del servidor: cómo se comporta el sistema desde el momento de inicio <i>sin considerar
    el tráfico externo</i>. Es la "huella digital" del hardware — determinada únicamente
    por la arquitectura del servidor (coeficientes a, b, c) y las condiciones iniciales.
    Representa fenómenos como el arranque del servidor, la respuesta del auto-scaling
    ante perturbaciones internas, o la disipación de carga al reiniciar servicios.
    </div>
    """, unsafe_allow_html=True)

    Yc_expr, Yc_latex_desc = construir_solucion_homogenea(roots_char, order)

    if not euler_cauchy:
        st.markdown("**Solución complementaria/homogénea:**")
        st.latex(rf"Y_c(t) = {Yc_latex_desc}")
    else:
        st.markdown("**Solución de la parte homogénea (Euler-Cauchy):**")
        latex_ec_parts = []
        for i, m_val in enumerate(roots_char):
            m_s = sp.nsimplify(sp.simplify(m_val), rational=False)
            latex_ec_parts.append(f"C_{{{i+1}}} \\cdot t^{{{sp.latex(m_s)}}}")
        yc_ec_latex = " + ".join(latex_ec_parts)
        st.latex(rf"Y_c(t) = {yc_ec_latex}")

    st.markdown("""
    <div class="math-explanation">
    <b>Regla de construcción de Y<sub>c</sub>(t):</b><br>
    • <b>Raíces reales distintas r₁, r₂:</b> Y<sub>c</sub> = C₁e<sup>r₁t</sup> + C₂e<sup>r₂t</sup> — decaimiento/crecimiento exponencial<br>
    • <b>Raíces reales repetidas r:</b> Y<sub>c</sub> = (C₁ + C₂t)e<sup>rt</sup> — caso críticamente amortiguado<br>
    • <b>Raíces complejas α±βi:</b> Y<sub>c</sub> = e<sup>αt</sup>(C₁cos(βt) + C₂sin(βt)) — oscilaciones amortiguadas/crecientes
    </div>
    """, unsafe_allow_html=True)

    # ── PASO 3: Solución Particular (Yp) ──
    g_es_cero = (g_expr == sp.Integer(0) or str(g_expr).strip() == "0")

    if not g_es_cero:
        st.markdown("""
        <div class="section-card-green">
            <div class="section-title">
                <span class="step-badge">PASO 3</span>
                Solución Particular Y<sub>p</sub>(t) — Método de Variación de Parámetros
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class="math-explanation">
        <b>¿Qué modela Y<sub>p</sub>(t) en el servidor?</b><br>
        La solución particular captura la <b>respuesta en régimen permanente</b> del servidor
        frente al tráfico externo g(t). Mientras Y<sub>c</sub>(t) se disipa con el tiempo,
        Y<sub>p</sub>(t) persiste indefinidamente y representa cómo el servidor "absorbe"
        el patrón de tráfico g(t) = <b>{g_input_str}</b> de forma continua.<br><br>
        Usamos el <b>Método de Variación de Parámetros</b> porque es el más general:
        funciona para cualquier g(t) continua, sin necesidad de adivinar la forma de Y<sub>p</sub>.
        Propone Y<sub>p</sub> = u₁(t)·y₁ + u₂(t)·y₂ donde u₁, u₂ se determinan por el sistema
        del Wronskiano.
        </div>
        """, unsafe_allow_html=True)

        if order == 2:
            st.latex(
                r"Y_p = -y_1 \int \frac{y_2 \cdot g(t)}{W(y_1,y_2)}\,dt "
                r"+ y_2 \int \frac{y_1 \cdot g(t)}{W(y_1,y_2)}\,dt"
            )
        st.markdown(f"**Tráfico aplicado al servidor:** `g(t) = {g_input_str}`")
        st.latex(rf"g(t) = {sp.latex(g_expr)}")
    else:
        st.markdown("""
        <div class="section-card">
            <div class="section-title">
                <span class="step-badge">PASO 3</span>
                Solución Particular — EDO Homogénea (sin tráfico externo)
            </div>
        </div>
        """, unsafe_allow_html=True)
        st.info("ℹ️ `g(t) = 0` → La EDO es **homogénea**. No existe solución particular.")
        st.markdown("""
        <div class="math-explanation">
        <b>Interpretación:</b> Al no haber tráfico externo (g(t) = 0), el servidor solo
        responde a sus condiciones iniciales. No hay fuerza externa que lo perturbe. La
        solución general es directamente <b>Y(t) = Y<sub>c</sub>(t)</b>. Este escenario
        modela un servidor en modo de estabilización interna: luego de un reinicio o
        migración, sin nuevas solicitudes entrantes.
        </div>
        """, unsafe_allow_html=True)

    # ── PASO 4: Solución General con Condiciones Iniciales ──
    st.markdown("""
    <div class="section-card-blue">
        <div class="section-title">
            <span class="step-badge">PASO 4</span>
            Solución General con Condiciones Iniciales Aplicadas
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div class="math-explanation">
    <b>¿Por qué necesitamos condiciones iniciales?</b><br>
    La solución general Y(t) = Y<sub>c</sub>(t) + Y<sub>p</sub>(t) contiene constantes
    arbitrarias C₁, C₂ (y C₃ para orden 3) que hacen que la solución no sea única.
    Las <b>condiciones iniciales</b> representan el estado exacto del servidor en t=0
    y nos permiten determinar esas constantes, obteniendo la solución particular que
    corresponde exactamente a nuestra situación:<br>
    <ul>
      <li><b>y(0) = {y0_input}</b> → Carga del servidor en el instante inicial</li>
      <li><b>y'(0) = {dy0_input}</b> → Tasa de cambio de carga en t=0 (solicitudes/segundo)</li>
      {"<li><b>y''(0) = " + str(d2y0_input) + "</b> → Aceleración de carga inicial (Orden 3)</li>" if order == 3 else ""}
    </ul>
    SymPy resuelve el sistema algebraico para determinar C₁ y C₂, obteniendo la solución exacta.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("**✅ Solución general exacta y(t) con condiciones iniciales:**")
    try:
        latex_sol = sp.latex(sol_final_simplified)
        st.latex(rf"y(t) = {latex_sol}")
    except Exception:
        st.latex(rf"y(t) = {sp.latex(sol_final)}")

    # Verificación de condiciones iniciales
    try:
        val_y0_check  = float(sp.re(sp.N(sol_final_simplified.subs(t, 0))))
        val_dy0_check = float(sp.re(sp.N(sol_final_simplified.diff(t).subs(t, 0))))
        st.markdown("""
        <div class="section-card-green">
        <b>✅ Verificación de Condiciones Iniciales:</b>
        </div>
        """, unsafe_allow_html=True)
        col_v1, col_v2 = st.columns(2)
        with col_v1:
            diff_y0 = abs(val_y0_check - y0_input)
            st.metric("y(0) calculado", f"{val_y0_check:.4f}", delta=f"Error: {diff_y0:.2e}")
        with col_v2:
            diff_dy0 = abs(val_dy0_check - dy0_input)
            st.metric("y'(0) calculado", f"{val_dy0_check:.4f}", delta=f"Error: {diff_dy0:.2e}")
    except Exception:
        pass

    st.markdown("""
    <div class="math-explanation">
    <b>Interpretación de la solución y(t):</b><br>
    Esta expresión matemática predice exactamente la carga del servidor en cualquier
    instante futuro. Al evaluarla numéricamente y graficarla, obtenemos la curva azul
    que vimos al inicio. Si y(t) supera el umbral crítico, el servidor colapsa.
    Si permanece por debajo, el servidor opera dentro de parámetros normales.
    La solución analítica es la herramienta que nos permite tomar decisiones de
    infraestructura <i>antes</i> de que ocurra el problema.
    </div>
    """, unsafe_allow_html=True)


# ──────────────────────────────────────────────────────────────────────────────
# PIE DE PÁGINA
# ──────────────────────────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="text-align:center; color:#94A3B8; font-size:0.82rem; padding:10px 0 20px 0;">
    🏛️ <b>Universidad de las Fuerzas Armadas – ESPE</b> &nbsp;|&nbsp; 
    Ecuaciones Diferenciales / Tecnologías de la Información &nbsp;|&nbsp;
    Desarrollado con Streamlit · SymPy · Matplotlib &nbsp;|&nbsp;
    © 2026
</div>
""", unsafe_allow_html=True)
