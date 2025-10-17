import pandas as pd
import scipy.stats as stats

# Leer el archivo Excel
archivo = "Datos.xlsx"
df = pd.read_excel(archivo)

# Tabla de frecuencias observadas (con totales)
# pd.crosstab construye una tabla de contingencia cruzando las dos variables: filas = grupos de edad, columnas = géneros favoritos.
# margins=True añade una fila y columna "Total" con sumas marginales (totales por fila y por columna).
#  Esto muestra las frecuencias observadas
# cuántos individuos de cada grupo de edad eligieron cada género.
tabla_observada = pd.crosstab(df['Grupo de edad'], df['Género favorito'], margins=True, margins_name="Total")
print("Tabla de Frecuencias Observadas (O):")
print(tabla_observada, "\n")

# Aquí generas la misma tabla pero sin los totales marginales, porque chi2_contingency
# espera una tabla de conteos sin la fila/columna de totales.
tabla_chi = pd.crosstab(df['Grupo de edad'], df['Género favorito'])

# Prueba de Chi Cuadrada de independencia
chi2, p, dof, tabla_esperada = stats.chi2_contingency(tabla_chi)

# Tabla esperada con totales
tabla_esperada_df = pd.DataFrame(tabla_esperada, index=tabla_chi.index, columns=tabla_chi.columns)
tabla_esperada_df["Total"] = tabla_esperada_df.sum(axis=1)
fila_totales = tabla_esperada_df.sum(axis=0).to_frame().T
fila_totales.index = ["Total"]
tabla_esperada_completa = pd.concat([tabla_esperada_df, fila_totales])

print("Tabla de Frecuencias Esperadas (E):")
print(tabla_esperada_completa.round(2), "\n")

# Cálculo de Chi-cuadrada por celda
chi_cuadrada_tabla = (tabla_chi - tabla_esperada_df.loc[tabla_chi.index, tabla_chi.columns])**2 / tabla_esperada_df.loc[tabla_chi.index, tabla_chi.columns]

# Agregar totales a la tabla chi-cuadrada
chi_cuadrada_tabla["Total"] = chi_cuadrada_tabla.sum(axis=1)
fila_chi2_total = chi_cuadrada_tabla.sum(axis=0).to_frame().T
fila_chi2_total.index = ["Total"]
tabla_chi2_completa = pd.concat([chi_cuadrada_tabla, fila_chi2_total])

print("Cálculo de Chi-cuadrada por celda:")
print(tabla_chi2_completa.round(4), "\n")

# Ahora el valor total de Chi-cuadrada es el de la última celda de la tabla
suma_chi2 = tabla_chi2_completa.loc["Total", "Total"]

print(f"Valor Chi-cuadrada total: {suma_chi2:.4f}")
print(f"Grados de libertad: {dof}")
print(f"Valor p: {p:.4f}")

# Conclusión estadística
alpha = 0.05
if p < alpha:
    print("Conclusión: Existe una asociación significativa entre grupo de edad y género favorito (se rechaza H₀).")
else:
    print("Conclusión: No hay evidencia suficiente para afirmar una asociación (no se rechaza H₀).")