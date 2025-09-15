import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

# Chilean Spanish locale
fake = Faker('es_CL')

# 35 Chilean food products
productos = [
    "Pan amasado", "Completo", "Empanada de pino", "Sopaipilla", "Cazuela", "Charquicán", "Porotos granados", "Pastel de choclo", "Humitas", "Mote con huesillo", "Cuchuflí", "Churrasco", "Lomo saltado", "Arrollado de huaso", "Pebre", "Choripán", "Leche asada", "Torta de mil hojas", "Calzones rotos", "Caldillo de congrio", "Marraqueta", "Tuna", "Palta", "Queso mantecoso", "Manjar", "Chirimoya alegre", "Ceviche", "Paila marina", "Curanto", "Sierra frita", "Longaniza de Chillán", "Choclo", "Papaya de La Serena", "Cordero magallánico", "Piure", "Locos"
]

categorias = ["Panadería", "Comida rápida", "Plato típico", "Postre", "Bebida", "Mariscos", "Carnes", "Frutas", "Lácteos"]

start_date = datetime(2024, 9, 1)
end_date = datetime(2025, 8, 31)

def random_date():
    delta = end_date - start_date
    random_days = random.randint(0, delta.days)
    return start_date + timedelta(days=random_days)

data = []
for _ in range(10000):
    producto = random.choice(productos)
    categoria = random.choice(categorias)
    sku = fake.bothify(text='SKU-####-??')
    fecha = random_date().strftime('%Y-%m-%d')
    cantidad = random.randint(1, 100)
    precio = round(random.uniform(500, 10000), 2)
    total_sales = round(cantidad * precio, 2)
    costo_unitario = round(precio * random.uniform(0.5, 0.9), 2)
    total_cost = round(cantidad * costo_unitario, 2)
    contribucion = round(total_sales - total_cost, 2)
    data.append({
        "date": fecha,
        "SKU": sku,
        "product": producto,
        "category": categoria,
        "quantity": cantidad,
        "price": precio,
        "total_sales": total_sales,
        "total_cost": total_cost,
        "contribution": contribucion
    })

df = pd.DataFrame(data)
df.to_csv("./data/toy_dataset.csv", index=False)
print("Dataset generado: ./data/toy_dataset.csv")
