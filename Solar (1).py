# Importar librerías necearias
import numpy as np
import streamlit as st
import pandas as pd

# Insertamos título
st.write(''' # ODS 7: Energía Asequible y No Contaminante ''')
# Insertamos texto con formato
st.markdown("""
Esta aplicación utiliza **Machine Learning** para predecir la Energia Producida basada en la intensidad de la radiación solar **ODS 7: Energía Asequible y No Contaminante**.
""")
# Insertamos una imagen
st.image("plantasol.jpg", caption="Eficiencia de una planta fotovoltaica industrial basada en la intensidad de la radiación solar.")


# Usaremos un deslizador
st.sidebar.header("Parámetro de la intensidad de la radiacion solar")
# Definimos los parámetros de nuestro deslizador:

temp_input = st.sidebar.number_input(
    "Intensidad de la Radiación Solar (W/m^2)",
    200.0000,
    1050.0000,
    500.0000,
    step=0.01,
    format="%.4f"
)
# Cargamos el archivo con los datos (.csv)
df =  pd.read_csv('Energia_nuevaODS7.csv', encoding='latin-1')
# Seleccionamos las variables
X = df[['VAR_2']]
y = df['VAR_4']

# Creamos y entrenamos el modelo
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=1614782)
LR = LinearRegression()
LR.fit(X_train,y_train)

# Hacemos la predicción con el modelo y la temperatura seleccionada por el usuario
b1 = LR.coef_
b0 = LR.intercept_
prediccion = b0 + b1[0]*temp_input

# Presentamos los resultados
st.subheader('Energia Producida estimada')
st.write(f'La eficiencia energética de una planta fotovoltaica industrial basada en la intensidad de la radiación solar es: {prediccion:.4f}kWh')
