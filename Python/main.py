import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

pais = "Argentina"

# agrega el titulo
st.title("Analisis de Energia Renovable en " + pais)

# Botón que redirige al video
# st.link_button("Regresa a la pagina principal", "http://localhost:5500/index.html")
st.markdown("""
<a href="http://localhost:5500/index.html" target="_self">
    <button style="
        background-color: #4CAF50;
        color: white;
        border: none;
        padding: 10px 24px;
        text-align: center;
        text-decoration: none;
        display: inline-block;
        font-size: 16px;
        border-radius: 8px;
        cursor: pointer;">
        🌍 Regresa a la pagina principal
    </button>
</a>
""", unsafe_allow_html=True)
# ***********  Grafico de barras  ******************
# cargar datos
#  Datos: wind-generation, solar-energy-consumption, hydropower-consumption, biofuel-production, installed-geothermal-capacity.

wind = pd.read_csv('Data/' + pais + '/08 wind-generation.csv')
solar = pd.read_csv('Data/' + pais + '/12 solar-energy-consumption.csv')
hydropower = pd.read_csv('Data/' + pais + '/05 hydropower-consumption.csv')
biofuel = pd.read_csv('Data/' + pais + '/16 biofuel-production.csv')
geothermal = pd.read_csv('Data/' + pais + '/17 installed-geothermal-capacity.csv')

windTotalEnergy = wind['Electricity from wind (TWh)'].sum()
solarTotalEnergy = solar['Electricity from solar (TWh)'].sum()
hydropowerTotalEnergy = hydropower['Electricity from hydro (TWh)'].sum()
biofuelTotalEnergy = biofuel['Biofuels Production - TWh - Total'].sum()
geothermalTotalEnergy = geothermal['Geothermal Capacity'].sum() 



# st.write("Energia Renovable por Fuente")
categorias = ["Eólica", "Solar", "Hidroeléctrica", "Combustible", "Geotermica"]
valores = [windTotalEnergy, solarTotalEnergy, hydropowerTotalEnergy, biofuelTotalEnergy, geothermalTotalEnergy]
data = {'Energias':categorias,'Energia producida':valores}
df = pd.DataFrame(data)

st.subheader("★ Producción de Energía Renovable por Fuente")
st.dataframe(df)

fig, ax = plt.subplots()
ax.bar(df['Energias'], df['Energia producida'])
ax.set_xlabel('Fuentes')
ax.set_ylabel('Energia')
st.pyplot(fig)


# # ************ Grafico de torta  ******************
# cargar datos
#  Datos: share-electricity-renewables, share-electricity-wind, share-electricity-solar, share-electricity-hydro.
elctricityRenewables = pd.read_csv('Data/' + pais + '/04 share-electricity-renewables.csv')
elctricityWind = pd.read_csv('Data/' + pais + '/11 share-electricity-wind.csv')
elctricitySolar = pd.read_csv('Data/' + pais + '/15 share-electricity-solar.csv')
elctricityHydro = pd.read_csv('Data/' + pais + '/07 share-electricity-hydro.csv')

elctricityRenewablesTotal = elctricityRenewables['Renewables (% electricity)'].sum()
elctricityWindTotal = elctricityWind['Wind (% electricity)'].sum()
elctricitySolarTotal = elctricitySolar['Solar (% electricity)'].sum()
elctricityHydroTotal = elctricityHydro['Hydro (% electricity)'].sum()

# Titulo para la sección
st.subheader("★ Participación de Energías Renovables")

# categorias = ["Renovables", "Eólica", "Hidroeléctrica", "Solar"]
categorias = ["Eólica", "Hidroeléctrica", "Solar"]

valores = [ elctricityWindTotal,elctricityHydroTotal, elctricitySolarTotal]
print("vlaores: ",valores)
valores = valores/sum(valores)*100

print(valores)
# Crear gráfico
fig, ax = plt.subplots()
ax.pie(valores, labels=categorias, autopct='%1.3f%%', startangle=0)
ax.axis('equal')  # Para que sea circular
st.pyplot(fig)


# ********** Graficos de lineas ******************
#cargar datos
# Datos: cumulative-installed-wind-energy-capacity-gigawatts, installed-solar-PV-capacity, installed-geothermal-capacity.
installedWind = pd.read_csv('Data/' + pais + '/09 cumulative-installed-wind-energy-capacity-gigawatts.csv')
installedSolar = pd.read_csv('Data/' + pais + '/13 installed-solar-PV-capacity.csv')
installedGeothermal = pd.read_csv('Data/' + pais + '/17 installed-geothermal-capacity.csv')

x = installedWind['Year']
y1 = installedWind['Wind Capacity']
y2 = installedSolar['Solar Capacity']
# y3 = installedGeothermal['Geothermal Capacity'] # No hay datos para Argentina
y3 = np.zeros(len(x))
print(y3)

# Titulo para la sección
st.subheader("★ Tendencia en la Capacidad Instalada")

# Crear gráfico
fig, ax = plt.subplots()
ax.plot(x, y1, linewidth=2.0, label='Eólica')
ax.plot(x, y2, linewidth=2.0, label='Solar')
ax.plot(x, y3, linewidth=2.0, label='Geotermica')

ax.legend()
ax.set_xlabel('Año')
ax.set_ylabel('Capacidad Instalada (GW)')
ax.grid(True, alpha=0.3)
st.pyplot(fig)


# ********** Gráfico de Área: ******************
#Cargar datos
# Datos: modern-renewable-energy-consumption, datos de consumo de energía convencional si están disponibles

solar = pd.read_csv('Data/' + pais + '/12 solar-energy-consumption.csv')
hydropower = pd.read_csv('Data/' + pais + '/05 hydropower-consumption.csv')


st.subheader("★ Comparación entre Consumo de Energía Renovable y Convencional")

x = solar['Year']
y1 = solar['Electricity from solar (TWh)']
y1 = y1*10
y2 = hydropower['Electricity from hydro (TWh)']

fig, axs = plt.subplots()

# Subplot 1
axs.fill_between(x, y1, alpha=0.5, color='blue')
axs.plot(x, y1, color='blue', linewidth=2, label='Solar')
axs.fill_between(x, y2, alpha=0.5, color='green')
axs.plot(x, y2, color='green', linewidth=2,label='Hidroeléctrica')
axs.legend()
axs.grid(True, alpha=0.3)
axs.set_xlabel('Año')
axs.set_ylabel('Consumo (TWh)')
st.pyplot(fig)
