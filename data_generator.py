"""
Proyecto: Motor de Backtesting Financiero y Detección de Fraudes
Autor: Gersain Barron
Sitio web: gersadesign.com
Derechos de autor: (c) 2024 Gersain Barron. Todos los derechos reservados.
"""
import json
import random
from datetime import datetime, timedelta

import uuid

def data_generator():
    transactions = []
    num_total = 5000
    normal_ratio = 0.99
    fraud_ratio = 0.01

    # Generar usuarios (1000 usuarios distintos)
    users = [f"user_{i:04d}" for i in range(1000)]

    # Montos normales espaciados regularmente entre $5 y $500
    normal_montos = list(range(5, 501, 5))

    for i in range(num_total):
        if random.random() < normal_ratio:
            # Transacción normal
            user = random.choice(users)
            monto = random.choice(normal_montos)
            timestamp = datetime.now() - timedelta(seconds=random.randint(0, 3600))
            transactions.append({
                "id": str(uuid.uuid4()),
                "usuario": user,
                "monto": monto,
                "timestamp": timestamp.isoformat(),
                "es_fraude": False
            })
        else:
            # Transacción fraudulenta
            user = random.choice(users)
            # Monto extremo
            monto = random.choice([10000, 50000, 100000])
            # Ráfaga de transacciones en un segundo para el mismo usuario
            num_frauds = random.randint(2, 5)
            # Añadiendo varianza de milisegundos como sugirió Aorus feedback
            base_time = datetime.now() - timedelta(seconds=random.randint(0, 3600))
            for j in range(num_frauds):
                ms_offset = timedelta(milliseconds=random.randint(10, 990))
                transactions.append({
                    "id": str(uuid.uuid4()),
                    "usuario": user,
                    "monto": monto,
                    "timestamp": (base_time + ms_offset).isoformat(),
                    "es_fraude": True
                })

    with open("data_generator.json", "w") as f:
        json.dump(transactions, f, indent=2)

if __name__ == "__main__":
    data_generator()
