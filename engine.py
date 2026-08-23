"""
Proyecto: Motor de Backtesting Financiero y Detección de Fraudes
Autor: Gersain Barron
Sitio web: gersadesign.com
Derechos de autor: (c) 2024 Gersain Barron. Todos los derechos reservados.
"""
import sqlite3
import pandas as pd
from sklearn.ensemble import IsolationForest

class FraudDetector:
    """
    Clase para detectar fraudes en transacciones utilizando SQLite en memoria y Isolation Forest.
    """
    def __init__(self):
        self.conn = sqlite3.connect(':memory:', check_same_thread=False)
        self._create_table()
        self.model = IsolationForest(contamination=0.05, random_state=42)
        self.is_trained = False

    def _create_table(self):
        with self.conn:
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS transacciones (
                    id_transaccion TEXT PRIMARY KEY,
                    id_usuario_anonimo TEXT,
                    timestamp DATETIME,
                    monto REAL,
                    es_fraude_real BOOLEAN
                )
            ''')

    def cargar_lote(self, df):
        """Carga un DataFrame de transacciones directo a SQLite para ingesta rápida."""
        df_db = df[['id', 'usuario', 'timestamp', 'monto', 'es_fraude']].rename(columns={
            'id': 'id_transaccion', 
            'usuario': 'id_usuario_anonimo',
            'es_fraude': 'es_fraude_real'
        })
        df_db.to_sql('transacciones', self.conn, if_exists='append', index=False)

    def obtener_datos(self):
        query = "SELECT * FROM transacciones ORDER BY timestamp ASC"
        return pd.read_sql_query(query, self.conn)

    def entrenar_modelo(self):
        df = self.obtener_datos()
        if df.empty:
            raise ValueError("No hay datos para entrenar el modelo.")
        X = df[['monto']]
        self.model.fit(X)
        self.is_trained = True

    def detectar_anomalias(self):
        df = self.obtener_datos()
        if df.empty or not self.is_trained:
            return df
        
        X = df[['monto']]
        df['anomalia_predicha'] = self.model.predict(X)
        # -1 = Anomalía, 1 = Normal
        df['anomalia_predicha'] = df['anomalia_predicha'].apply(lambda x: True if x == -1 else False)
        return df


    def predecir_transaccion_individual(self, monto):
        import pandas as pd
        if not self.is_trained:
            return False
        # Isolation forest espera 2D array
        pred = self.model.predict(pd.DataFrame({'monto': [monto]}))
        return True if pred[0] == -1 else False
