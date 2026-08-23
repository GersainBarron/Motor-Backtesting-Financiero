"""
Proyecto: Motor de Backtesting Financiero y Detección de Fraudes
Autor: Gersain Barron
Sitio web: gersadesign.com
Derechos de autor: (c) 2024 Gersain Barron. Todos los derechos reservados.
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.ensemble import GradientBoostingClassifier
import random
import time
from datetime import datetime, timedelta

st.set_page_config(page_title="Fintech Live Fraud Engine", layout="wide", page_icon="🏦")
st.markdown("<style>.metric-card { background-color: #1E1E1E; padding: 20px; border-radius: 10px; border-left: 5px solid #00ff88; color: white; }</style>", unsafe_allow_html=True)
st.title("🏦 Motor Financiero: Auto-Evolutivo (Simulador Rápido)")

class SmartFraudDetector:
    def __init__(self):
        self.model = GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, max_depth=3, random_state=42)
        self.is_trained = False
        self.version = 1
        self.memory_X = []
        self.memory_y = []
        
    def pre_train(self, base_samples=1000):
        for _ in range(base_samples):
            dia = random.randint(0,6)
            limite = 4000 if dia >= 5 else 300
            acumulado = random.uniform(0, limite)
            frecuencia = random.randint(1, 10)
            es_fraude = random.random() < 0.05
            if es_fraude:
                # Fraude Sutil (Apenas por encima del limite o del comportamiento normal)
                tx = random.uniform(350, 500) if dia < 5 else random.uniform(4100, 4500)
                # O la frecuencia es extraña (alta frecuencia de micropagos)
                if random.random() < 0.5:
                    frecuencia = random.randint(15, 30)
                    tx = random.uniform(10, 50)
                label = 1
            else:
                tx = random.uniform(5, 50) if dia < 5 else random.uniform(50, 500)
                label = 0
            self.memory_X.append([tx, acumulado, dia, frecuencia])
            self.memory_y.append(label)
        self.model.fit(self.memory_X, self.memory_y)
        self.is_trained = True
        
    def learn_from_mistakes(self, new_X, new_y):
        self.memory_X.extend(new_X)
        self.memory_y.extend(new_y)
        self.memory_X = self.memory_X[-10000:]
        self.memory_y = self.memory_y[-10000:]
        self.model.fit(self.memory_X, self.memory_y)
        self.version += 1

    def predict(self, tx, acumulado, dia, frecuencia):
        if not self.is_trained: return False
        return True if self.model.predict([[tx, acumulado, dia, frecuencia]])[0] == 1 else False

if 'engine' not in st.session_state:
    e = SmartFraudDetector()
    e.pre_train()
    st.session_state['engine'] = e

engine = st.session_state['engine']

if 'live_data' not in st.session_state:
    st.session_state['live_data'] = []
    st.session_state['current_date'] = datetime(2024, 1, 1)
    st.session_state['acumulado_hoy'] = 0.0
    st.session_state['logs'] = []
    st.session_state['errores'] = 0
    st.session_state['errores_consecutivos'] = 0

st.sidebar.header("Control Rápido")
if st.sidebar.button("🔴 Detener"): st.session_state.streaming = False
if st.sidebar.button("▶️ Iniciar Simulador Rápido"): st.session_state.streaming = True
# Velocidad super rapida para ver meses enteros (0.001 a 0.5)
velocidad = st.sidebar.slider("Latencia UI (segundos)", 0.001, 0.5, 0.05)


placeholder = st.empty()



if st.session_state.get('streaming', False):
    while st.session_state.streaming:
        
        
            
        curr_date = st.session_state['current_date']
        dia_sim = curr_date.weekday()
        limite_diario = 4000 if dia_sim >= 5 else 300
        
        if 'frecuencia_hoy' not in st.session_state: st.session_state['frecuencia_hoy'] = 0
        st.session_state['frecuencia_hoy'] += 1
        frecuencia = st.session_state['frecuencia_hoy']
        
        espacio_restante = max(10, limite_diario - st.session_state['acumulado_hoy'])
        es_fraude = random.random() < 0.05
        
        if es_fraude:
            # Nuevo comportamiento: Micro-fraudes sutiles pegados al limite
            monto = random.uniform(350, 500) if dia_sim < 5 else random.uniform(4100, 4500)
            if random.random() < 0.5:
                # O ataque de fuerza bruta (muchas tx chicas)
                monto = random.uniform(10, 50)
                st.session_state['frecuencia_hoy'] += random.randint(10, 20)
                frecuencia = st.session_state['frecuencia_hoy']
        else:
            monto = random.uniform(5, min(50, espacio_restante)) if dia_sim < 5 else random.uniform(50, min(500, espacio_restante))
            
        st.session_state['acumulado_hoy'] += monto
        acumulado = st.session_state['acumulado_hoy']
        
        bloqueado = engine.predict(monto, acumulado, dia_sim, frecuencia)
        
        if bloqueado != es_fraude:
            st.session_state['errores'] += 1
            st.session_state['errores_consecutivos'] += 1
            tipo = "Falso Positivo" if bloqueado else "Falso Negativo"
            st.session_state['logs'].append(f"{tipo}: Monto ${monto:.1f}, Acum ${acumulado:.1f} (Dia {dia_sim})")
        else:
            st.session_state['errores_consecutivos'] = max(0, st.session_state['errores_consecutivos'] - 1)
            
        st.session_state['live_data'].append({
            "timestamp": curr_date, "monto": monto, "acumulado": acumulado, 
            "es_fraude": es_fraude, "bloqueado": bloqueado, "dia": dia_sim, "frecuencia": frecuencia
        })
        
        # Mantener los últimos 300 puntos para ver la evolución de un mes completo
        if len(st.session_state['live_data']) > 300: st.session_state['live_data'].pop(0)
        
        # Avanzar el reloj. Si ya topamos el limite o aleatoriamente, pasamos al siguiente dia
        if acumulado >= limite_diario or random.random() < 0.1:
            st.session_state['current_date'] += timedelta(days=1)
            st.session_state['acumulado_hoy'] = 0.0
            st.session_state['frecuencia_hoy'] = 0
            # Avanzamos horas aleatorias
        else:
            st.session_state['current_date'] += timedelta(hours=random.randint(1, 4))
            
        with placeholder.container():
            col1, col2, col3 = st.columns(3)
            col1.metric("Fecha del Simulador", curr_date.strftime('%Y-%m-%d'))
            col2.metric("Errores IA Acumulados", st.session_state['errores'])
            col3.metric("Versión Motor IA", f"v{engine.version}")
            
            df = pd.DataFrame(st.session_state['live_data'])
            # Graficamos el historico usando scatter
            fig = px.scatter(df, x="timestamp", y="monto", color="bloqueado", 
                             size="acumulado", title="Monitoreo Histórico Rápido (Línea de Tiempo 1 Mes)",
                             color_discrete_map={False: '#00ff88', True: '#ff3333'})
            fig.update_layout(template="plotly_dark", margin=dict(l=0,r=0,t=40,b=0))
            st.plotly_chart(fig, key=f"plot_{time.time()}", use_container_width=True)
            

            
            # Tabla de auditoría (Fraudes reales y bloqueos)
            st.markdown("### 📋 Auditoría: Fraudes y Evaluaciones de IA")
            df_auditoria = df[(df['es_fraude'] == True) | (df['bloqueado'] == True)]
            if not df_auditoria.empty:
                # Crear columna de diagnóstico
                def diagnostico(row):
                    if row['es_fraude'] and row['bloqueado']: return "✅ Acierto (Bloqueo Correcto)"
                    if not row['es_fraude'] and row['bloqueado']: return "❌ Falso Positivo (Inocente Bloqueado)"
                    if row['es_fraude'] and not row['bloqueado']: return "❌ Falso Negativo (Fraude Evadido)"
                    return "Normal"
                df_auditoria['Diagnóstico'] = df_auditoria.apply(diagnostico, axis=1)
                st.dataframe(df_auditoria[['timestamp', 'monto', 'dia', 'Diagnóstico']].sort_values(by='timestamp', ascending=False), use_container_width=True)
            else:
                st.info("No hay incidentes (fraudes o bloqueos) en la ventana actual de tiempo.")

            
        time.sleep(velocidad)


else:
    if len(st.session_state['live_data']) > 0:
        st.markdown("---")
        st.markdown("## ⏸️ Simulación Pausada: Reporte Analítico")
        df = pd.DataFrame(st.session_state['live_data'])
        
        tot = len(df)
        fraudes_reales = df['es_fraude'].sum()
        bloqueos = df['bloqueado'].sum()
        
        tp = len(df[(df['es_fraude'] == True) & (df['bloqueado'] == True)])
        fp = len(df[(df['es_fraude'] == False) & (df['bloqueado'] == True)])
        fn = len(df[(df['es_fraude'] == True) & (df['bloqueado'] == False)])
        tn = len(df[(df['es_fraude'] == False) & (df['bloqueado'] == False)])
        
        precision = (tp / (tp + fp) * 100) if (tp + fp) > 0 else 100.0
        recall = (tp / (tp + fn) * 100) if (tp + fn) > 0 else 100.0
        accuracy = ((tp + tn) / tot * 100) if tot > 0 else 100.0
        
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Transacciones Evaluadas", tot)
        c2.metric("Exactitud Global (Accuracy)", f"{accuracy:.1f}%")
        c3.metric("Precisión (Falsos Positivos)", f"{precision:.1f}%", help="Qué tan correctos fueron los bloqueos.")
        c4.metric("Sensibilidad (Fraudes Detectados)", f"{recall:.1f}%", help="Cuántos fraudes reales logró atrapar.")
        
        col_a, col_b = st.columns(2)
        with col_a:
            st.markdown("#### Matriz de Confusión Lógica")
            st.write(f"- ✅ **Verdaderos Positivos (Bloqueos Correctos):** {tp}")
            st.write(f"- ❌ **Falsos Positivos (Inocentes Afectados):** {fp}")
            st.write(f"- ❌ **Falsos Negativos (Fraudes Evasores):** {fn}")
            st.write(f"- ✅ **Verdaderos Negativos (Transacciones Sanas):** {tn}")
            
        with col_b:
            st.markdown("#### Capital Protegido")
            capital_salvado = df[(df['es_fraude'] == True) & (df['bloqueado'] == True)]['monto'].sum()
            capital_robado = df[(df['es_fraude'] == True) & (df['bloqueado'] == False)]['monto'].sum()
            st.metric("Dinero Salvado por IA", f"${capital_salvado:,.2f}")
            st.metric("Dinero Perdido", f"${capital_robado:,.2f}")
            
        st.markdown("---")
        st.info("Presiona '▶️ Iniciar Simulador Rápido' para reanudar.")
    else:
        st.info("Presiona '▶️ Iniciar Simulador Rápido' en el panel lateral para encender el motor.")
