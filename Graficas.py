# ------------------------------------------------------------
# PROYECTO: GRÁFICAS DE MUESTRA (10 PERSONAS)
# ------------------------------------------------------------
# En este código estamos haciendo 4 tipos de gráficas:
# 1 De líneas: cuántas horas durmió cada maje anoche
# 2 De barras: cuántas tazas de café toma al día
# 3 De pastel: cuál red social usan más
# 4 De histograma: cuántos minutos se tardan en llegar a la U
# Todo esto se hace con datos de 10 personas y usando pandas + matplotlib.
# ------------------------------------------------------------

import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# Aquí metemos los datos de nuestra muestra de 10 compañeros que entrevistamos.
# ------------------------------------------------------------
data = {
    "Nombre": [
        "David Alfonso Alvarenga",
        "Alondra Aminta Andrade",
        "Danery Alfredo Ascencio",
        "Alejandra María Baires",
        "Samuel Alejandro Batres",
        "Francisca del Carmen Bonilla",
        "Yensi Valladares Ventura",
        "Brayan Isaac Carranza",
        "Jeremias Neftaly Fuentes",
        "Kevin Antonio Castro"
    ],
    "Horas_Dormidas": [6, 7, 5, 8, 6, 7, 5, 6, 8, 7],
    "Tazas_Cafe": [2, 1, 1, 1, 5, 0, 4, 3, 1, 6],
    "Red_Social": ["Instagram", "TikTok", "YouTube", "Instagram", "Facebook", "WhatsApp", "Instagram", "TikTok", "YouTube", "Instagram"],
    "Minutos_U": [75, 60, 45, 75, 45, 20, 80, 40, 100, 65]
}

# Convertimos los datos a una tabla con pandas
df = pd.DataFrame(data)

# ------------------------------------------------------------
# Gráfico 1: LÍNEAS
# Muestra cuántas horas durmió cada persona.
# ------------------------------------------------------------
plt.figure(figsize=(8,5))
plt.plot(df["Nombre"], df["Horas_Dormidas"], marker='o', color='blue')
plt.title("Horas que durmieron anoche (10 personas)")
plt.xlabel("Personas")
plt.ylabel("Horas dormidas")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# ------------------------------------------------------------
# Gráfico 2: BARRAS
# Muestra cuántas tazas de café toma cada quien al día.
# ------------------------------------------------------------
plt.figure(figsize=(8,5))
plt.bar(df["Nombre"], df["Tazas_Cafe"], color='orange')
plt.title("Tazas de café que toma cada persona al día")
plt.xlabel("Personas")
plt.ylabel("Cantidad de tazas")
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()

# ------------------------------------------------------------
# Gráfico 3: PASTEL
# Muestra cuál red social es la más usada entre los estudiantes.
# ------------------------------------------------------------
redes = df["Red_Social"].value_counts()
plt.figure(figsize=(6,6))
plt.pie(redes, labels=redes.index, autopct='%1.1f%%', startangle=90)
plt.title("Red social más usada por los estudiantes")
plt.show()

# ------------------------------------------------------------
# Gráfico 4: HISTOGRAMA
# Muestra los minutos que se tardan en llegar a la U.
# Sirve para ver si la mayoría vive cerca o lejos.
# ------------------------------------------------------------
plt.figure(figsize=(8,5))
plt.hist(df["Minutos_U"], bins=5, color='green', edgecolor='black')
plt.title("Minutos que se tardan en llegar a la U")
plt.xlabel("Minutos")
plt.ylabel("Cantidad de personas")
plt.tight_layout()
plt.show()
