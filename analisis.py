# Código exportado del trabajo académico en equipo; ver ORIGEN.md.
# Ejecución documentada: python -X utf8 main.py --demo

# Celda original 4
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# Celda original 5
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# Celda original 7
df = pd.read_csv(CSV_PATH)
df

# Celda original 10
df = df[df["Año"] >= 2016].copy()
df

# Celda original 12
df.info()

# Celda original 14
print("Cantidad de registros con datos nulos:", df.isna().any(axis=1).sum())

# Celda original 16
print("Cantidad de registros duplicados:", df.duplicated().sum())

# Celda original 19
df["Total"] = df["Estudiantes femeninos"] + df["Estudiantes masculinos"]

# Celda original 21
df['Numero de Cuatrimestre'] = df['Cuatrimestre'].map({
    'Enero - Abril': 1,
    'Mayo - Agosto': 2,
    'Septiembre- Diciembre': 3
})

# Celda original 23
df['Nivel de demanda'] = pd.cut(df['Total'], bins=[-1, 50, 150, df["Total"].max() + 1],
                              labels=['Baja', 'Media', 'Alta'])

# Celda original 24
df

# Celda original 26
df.describe()

# Celda original 28
for carrera in sorted(df["Carrera"].unique()):
    print(carrera)

# Celda original 30
df["Carrera"] = df["Carrera"].str.strip()

# Celda original 31
df["Carrera"] = df["Carrera"].replace({
    "Tecnólogo en Redes de la Información": "Tecnólogo en Redes de Información"
})

# Celda original 32
for carrera in sorted(df["Carrera"].unique()):
    print(carrera)

# Celda original 34
carreras = df.groupby("Carrera").agg({
    "Estudiantes masculinos":"sum",
    "Estudiantes femeninos":"sum",
    "Total":"sum"
}).sort_values("Total", ascending=False)

carreras

# Celda original 35
#Numero total de estudiantes
df["Total"].sum()

# Celda original 37
top10 = carreras.nlargest(10, "Total")
top10

# Celda original 39
menos10 = carreras.nsmallest(10, "Total")
menos10

# Celda original 40
top10 = carreras.sort_values("Total", ascending=False).head(10)
menos10 = carreras.sort_values("Total").head(10).sort_values("Total", ascending=False)

fig, ax = plt.subplots(1, 2, figsize=(20,8))

# Top 10 carreras
ax[0].bar(top10.index, top10["Total"], color="green")
ax[0].set_title("Top 10 carreras con más estudiantes")
ax[0].set_ylabel("Total de estudiantes")
ax[0].tick_params(axis="x", rotation=75)

# 10 carreras con menos estudiantes
ax[1].bar(menos10.index, menos10["Total"], color="orange")
ax[1].set_title("10 carreras con menos estudiantes")
ax[1].set_ylabel("Total de estudiantes")
ax[1].tick_params(axis="x", rotation=75)

plt.tight_layout()
plt.show()

# Celda original 42
t2016 = df[df["Año"] == 2016]["Total"].sum()
t2025 = df[df["Año"] == 2025]["Total"].sum()

print(f"Cantidad de estudiantes en el año 2016: {t2016}")
print(f"Cantidad de estudiantes en el año 2025: {t2025}")
print(f"Crecimiento: {t2025 - t2016} estudiantes más.")

# Celda original 43
aumento = t2025 - t2016
crecimiento = aumento / t2016 * 100

print(f"Aumento de estudiantes: {aumento}")
print(f"Crecimiento porcentual: {crecimiento:.1f}%")

# Celda original 45
comienzo = df[df["Año"] == 2016].groupby("Carrera")["Total"].sum()
termino = df[df["Año"] == 2025].groupby("Carrera")["Total"].sum()

tabla = pd.DataFrame({
    "2016": comienzo,
    "2025": termino
})

tabla["Crecimiento %"] = ((tabla["2025"] - tabla["2016"]) / tabla["2016"] * 100).round(1)

tabla = tabla.dropna().sort_values("Crecimiento %", ascending=False)
tabla

# Celda original 47
print("2016:", df[(df["Carrera"] == "Tecnólogo en Redes de Información") & (df["Año"] == 2016)]["Total"].sum())
print("2025:", df[(df["Carrera"] == "Tecnólogo en Redes de Información") & (df["Año"] == 2025)]["Total"].sum())

# Celda original 48
df[df["Carrera"] == "Tecnólogo en Redes de Información"].groupby("Año")["Total"].sum()

# Celda original 50
print(tabla[tabla["Crecimiento %"] < 0])

# Celda original 52
inscritos_año = df.groupby("Año").agg({
    "Estudiantes masculinos":"sum",
    "Estudiantes femeninos":"sum",
    "Total":"sum"
}).reset_index()

inscritos_año

# Celda original 53
fig, ax = plt.subplots(1, 2, figsize=(12,5))

# Line chart
ax[0].plot(inscritos_año["Año"],
           inscritos_año["Total"],
           marker="o")

ax[0].set_title("Line Chart")
ax[0].set_ylabel("Total de estudiantes")
ax[0].set_xlabel("Año")

# Bar chart
ax[1].bar(inscritos_año["Año"],
          inscritos_año["Total"])

ax[1].set_title("Bar Chart")
ax[1].set_ylabel("Total de estudiantes")
ax[1].set_xlabel("Año")

plt.tight_layout()
plt.show()

# Celda original 55
distribucion = df[["Estudiantes masculinos", "Estudiantes femeninos"]].agg("sum")
print(distribucion)

# Celda original 56
masculinos = df["Estudiantes masculinos"].sum()
femeninos = df["Estudiantes femeninos"].sum()

labels = ["Hombres","Mujeres"]
values = [masculinos, femeninos]

total = sum(values)

plt.bar(labels, values, color=["blue","pink"])

for i, v in enumerate(values):
    porcentaje = (v / total) * 100
    plt.text(i, v + 10, f"{v} ({porcentaje:.1f}%)", ha="center")

plt.title("Distribución por sexo")
plt.ylabel("Cantidad")

plt.show()

# Celda original 58
inscritos_año["% Mujeres"] = (
    inscritos_año["Estudiantes femeninos"] /
    inscritos_año["Total"]
) * 100

inscritos_año["% Mujeres"] = inscritos_año["% Mujeres"].round(2)

inscritos_año

# Celda original 59
plt.figure(figsize=(10,6))

plt.plot(inscritos_año["Año"],
         inscritos_año["% Mujeres"],
         marker="o")

plt.title("Evolución de la inscripcion femenina")
plt.xlabel("Año")
plt.ylabel("Porcentaje de mujeres (%)")

plt.grid(alpha=0.3)

plt.show()

# Celda original 61
print(inscritos_año[inscritos_año["Año"] == 2017])

# Celda original 62
df[df["Año"] == 2017].groupby("Carrera")[["Estudiantes femeninos"]].sum().sort_values("Estudiantes femeninos", ascending=False).head(5)

# Celda original 63
df[df["Carrera"] == "Tecnólogo en Desarrollo de Software"].groupby("Año")["Estudiantes femeninos"].sum()

# Celda original 64
temp_df = df[(df["Carrera"] == "Tecnólogo en Desarrollo de Software") &
   (df["Año"] == 2017)].copy()
temp_df["Total"] = temp_df["Estudiantes femeninos"] + temp_df["Estudiantes masculinos"]
temp_df[["Cuatrimestre", "Estudiantes femeninos", "Estudiantes masculinos", "Total"]]

# Celda original 65
df[(df["Carrera"] == "Tecnólogo en Desarrollo de Software") &
   (df["Cuatrimestre"] == "Septiembre- Diciembre")][["Año", "Estudiantes femeninos", "Estudiantes masculinos", "Total"]]

# Celda original 66
inicio = inscritos_año.iloc[0]["% Mujeres"]
final = inscritos_año.iloc[-1]["% Mujeres"]

cambio = final - inicio

print("Inscripcion femenina en 2016:", inicio, "%")
print("Inscripcion femenina en 2025:", final, "%")
print("Cambio:", round(cambio,2), "%")

# Celda original 68
df.groupby("Carrera")["Estudiantes femeninos"].sum().sort_values(ascending=False)

# Celda original 70
periodo = df.groupby("Cuatrimestre")["Total"].sum().sort_values(ascending=False)
print(periodo)

# Celda original 72
cuatri_año = df.groupby(["Año", "Cuatrimestre"])["Total"].sum().reset_index()
ganadores = cuatri_año.loc[cuatri_año.groupby("Año")["Total"].idxmax()]
ganadores = ganadores.reset_index(drop=True)
ganadores

# Celda original 74
sns.countplot(data=df, x="Nivel de demanda", order=["Baja", "Media", "Alta"])
plt.title("Distribución de nivel de demanda")
plt.show()

# Celda original 76
df

# Celda original 77
inscritos_año["Periodo"] = "Antes"
inscritos_año.loc[inscritos_año["Año"].isin([2020,2021]), "Periodo"] = "Pandemia"
inscritos_año.loc[inscritos_año["Año"] > 2021, "Periodo"] = "Después"

# Celda original 78
inscritos_año

# Celda original 79
plt.figure(figsize=(10,6))

plt.plot(inscritos_año["Año"],
         inscritos_año["Total"],
         marker="o",
         linewidth=2)

# línea inicio pandemia
plt.axvline(x=2020, color="red", linestyle="--", label="Inicio pandemia")


plt.axvspan(2020, 2021, color="red", alpha=0.6, label="Periodo pandemia")

plt.title("Impacto de la pandemia en las inscripciones")
plt.xlabel("Año")
plt.ylabel("Total de estudiantes")

plt.grid(alpha=0.3)
plt.legend()

plt.show()

# Celda original 80
antes = inscritos_año[inscritos_año["Año"] < 2020]["Total"].mean()

pandemia = inscritos_año[(inscritos_año["Año"] >= 2020) & (inscritos_año["Año"] <= 2021)]["Total"].mean()

despues = inscritos_año[inscritos_año["Año"] > 2021]["Total"].mean()

print("Promedio antes pandemia:", round(antes))
print("Promedio durante pandemia:", round(pandemia))
print("Promedio después pandemia:", round(despues))

# Celda original 81
antes = inscritos_año[inscritos_año["Año"] < 2020]["Total"].mean()
pandemia_mean = inscritos_año[(inscritos_año["Año"] >= 2020) & (inscritos_año["Año"] <= 2021)]["Total"].mean()
despues = inscritos_año[inscritos_año["Año"] > 2021]["Total"].mean()

crecimiento_pandemia = ((pandemia_mean - antes) / antes) * 100
crecimiento_despues = ((despues - pandemia_mean) / pandemia_mean) * 100
crecimiento_total = ((despues - antes) / antes) * 100

print("Cambio antes → pandemia:", round(crecimiento_pandemia,1), "%")
print("Cambio pandemia → después:", round(crecimiento_despues,1), "%")
print("Cambio antes → después:", round(crecimiento_total,1), "%")

# Celda original 82
periodos = ["Antes", "Pandemia", "Después"]
valores = [antes, pandemia_mean, despues]

plt.bar(periodos, valores, color=["blue","red","green"])

for i,v in enumerate(valores):
    plt.text(i, v+300, str(round(v)), ha="center")

plt.title("Promedio de inscripciones antes, durante y después de la pandemia")
plt.ylabel("Promedio de estudiantes")

plt.show()

# Celda original 83
pandemia = df[df["Año"].isin([2020, 2021])]

crecimiento_pandemia = pandemia.groupby("Carrera")["Total"].sum().sort_values(ascending=False)

print(crecimiento_pandemia.head(10))

# Celda original 84
top_pandemia = crecimiento_pandemia.head(10)

plt.barh(top_pandemia.index, top_pandemia.values, color="purple")

plt.title("Tecnologos con más inscripciones durante la pandemia")
plt.xlabel("Total de estudiantes")

plt.gca().invert_yaxis()

plt.show()

# Celda original 86
tradicionales = [
"Tecnólogo en Desarrollo de Software",
"Tecnólogo en Redes de Información",
"Tecnólogo en Multimedia"
]

emergentes = [
"Tecnólogo en Inteligencia Artificial",
"Tecnólogo en Seguridad Informática",
"Tecnólogo en Analítica y Ciencia de los Datos",
"Tecnólogo en Desarrollo de Simulaciones Interactivas y Videojuegos"
]

# Celda original 87
tradicional = df[df["Carrera"].isin(tradicionales)]
emergente = df[df["Carrera"].isin(emergentes)]

# Celda original 88
tradicional_año = tradicional.groupby("Año")["Total"].sum().reset_index()
emergente_año = emergente.groupby("Año")["Total"].sum().reset_index()

# Celda original 89
plt.figure(figsize=(10,6))

plt.plot(tradicional_año["Año"],
         tradicional_año["Total"],
         marker="o",
         label="Carreras tradicionales")

plt.plot(emergente_año["Año"],
         emergente_año["Total"],
         marker="o",
         label="Carreras emergentes")

plt.title("Evolución de matrícula: tecnologos tradicionales vs emergentes")
plt.xlabel("Año")
plt.ylabel("Total de estudiantes")

plt.legend()
plt.grid(alpha=0.3)

plt.show()

# Celda original 90
rd = ("-_-")
rd

# Celda original 94
matricula_anual = df.groupby("Año")["Total"].sum().reset_index()

train = matricula_anual[matricula_anual["Año"] <= 2023]
test  = matricula_anual[matricula_anual["Año"] > 2023]

X_train = train[["Año"]]
y_train = train["Total"]

X_test = test[["Año"]]
y_test = test["Total"]

modelo = LinearRegression()
modelo.fit(X_train, y_train)

print("R² test:", round(r2_score(y_test, modelo.predict(X_test)),4))
print("MAE test:", round(mean_absolute_error(y_test, modelo.predict(X_test)),2))

pred_2026 = modelo.predict(pd.DataFrame({"Año":[2026]}))[0]
print(f"Predicción 2026: {int(pred_2026)}")

# Registrar la evaluación temporal antes del reajuste exploratorio final.
METRICAS_PRUEBA_TEMPORAL = {"r2_test": float(r2_score(y_test, modelo.predict(X_test))), "mae_test": float(mean_absolute_error(y_test, modelo.predict(X_test)))}

# Celda original 95
X = matricula_anual[["Año"]]
y = matricula_anual["Total"]

# Celda original 96
plt.figure(figsize=(10,6))

plt.scatter(matricula_anual["Año"], matricula_anual["Total"], label="Datos reales")

plt.plot(matricula_anual["Año"],
         modelo.predict(X),
         color="red",
         label="Regresión")

plt.scatter(2026, pred_2026,
            color="green",
            s=100,
            label="Predicción 2026")

plt.title("Predicción de matrícula del ITLA")
plt.xlabel("Año")
plt.ylabel("Total de estudiantes")

plt.legend()
plt.grid(alpha=0.3)

plt.show()

# Celda original 97
print("Crecimiento anual estimado:", round(modelo.coef_[0]))

# Celda original 99
modelo.fit(X, y)
pred_2026 = modelo.predict(pd.DataFrame({"Año":[2026]}))[0]

# Celda original 100
print(f"Predicción de matrícula para 2026: {int(pred_2026)} estudiantes")

# Celda original 101
plt.figure(figsize=(10,6))

plt.scatter(X["Año"], y, label="Datos reales")

plt.plot(X["Año"],
         modelo.predict(X),
         color="red",
         label="Regresion")

plt.scatter(2026, pred_2026,
            color="green",
            s=120,
            label="Predicción 2026")

plt.title("Predicción de matrícula anual en el ITLA")
plt.xlabel("Año")
plt.ylabel("Total de estudiantes")

plt.legend()
plt.grid(alpha=0.3)

plt.show()

# Celda original 103
predicciones_carreras = []

for carrera in df["Carrera"].unique():
    df_c = df[df["Carrera"] == carrera].groupby("Año")["Total"].sum().reset_index()
    if len(df_c) < 5:
        continue
    modelo_c = LinearRegression()
    modelo_c.fit(df_c[["Año"]], df_c["Total"])
    pred = modelo_c.predict(pd.DataFrame({"Año": [2026]}))[0]
    r2 = r2_score(df_c["Total"], modelo_c.predict(df_c[["Año"]]))
    predicciones_carreras.append({"Carrera": carrera, "Predicción 2026": int(pred), "R²": round(r2, 4)})

ranking = pd.DataFrame(predicciones_carreras).sort_values("Predicción 2026", ascending=False).reset_index(drop=True)
print(ranking.head(10))
