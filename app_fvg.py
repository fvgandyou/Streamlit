import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import re

st.set_page_config(page_title='EDA Life Expectancy', layout='wide')
st.title('Expectativa de vida, un estudio abordado por la OMS')
st.write('''
        El conjunto de datos sobre la Expectativa de Vida realizado por la Organización Mundial
        de la Salud "Life Expectancy (WHO)" expone la edad de vida que pueden alcanzar los
        habitantes de los paises que formaron parte del estudio entre los años 2000 y 2015, en
        total fueron 193 paises que proporcionaron estadísticas sobre la salud, la educación,
        la economía y sobre factores demográficos por cada país, con el fin de determinar un valor
        proyectado de la expectativa de vida con base a los datos presentados
        ''') # Introducción del Dataset

# Carga de datos
df = pd.read_csv('LifeExpectancyData.csv')
df = pd.DataFrame(df)

# Procesos ETL
df['Year'] = df['Year'].astype('category') # Cambio del tipo de dato a la variable Year
df.columns = [re.sub(r'\s+', ' ', col).strip() for col in df.columns] # Limpia los espacios al inicio/final y reduce espacios dobles o múltiples a uno solo en todas las columnas
df = df.dropna(subset=['Life expectancy']) # Elimina los valores nulos que no tiene valor en la variable expectativa de vida

# Sidebar - Filtros
with st.sidebar:
    st.header('Filtros')
    categ1 = st.multiselect('Selección del país', df['Country'].unique(), default=[])
    categ2 = st.multiselect('Selección del año', df['Year'].unique(), default=[])
    var_num = st.slider('Selecciona el mínimo de Expectativa de Vida', df['Life expectancy'].min(), df['Life expectancy'].max(), df['Life expectancy'].min())
    df_filtrado = df[(df['Country'].isin(categ1)) & (df['Year'].isin(categ2)) & (df['Life expectancy']>=var_num)]

# Exploración de datos
st.caption('Nota: Usa los filtros para ver la información a través del tiempo, los paises y sus expectativas de vida')
st.divider()
st.subheader('Cuadro resumén de las mayores expectativas de vida')
st.dataframe(df_filtrado.sort_values(by=['Life expectancy'], ascending=False).head(), hide_index=True)
st.caption('''
        La tabla presenta los cinco primeros registros de los paises con mayor expectativa de vida, 
        se presentan las variables que conforman los datos de estos registros. Esta información se 
        actualiza de acuerdo a la selección de filtros
        ''')
st.divider()
st.subheader('Cuadro resumén de las menores expectativas de vida')    
st.dataframe(df_filtrado.sort_values(by=['Life expectancy']).head(), hide_index=True)   
st.caption('''
        La tabla presenta los cinco últimos registros de los paises con menor expectativa de vida, 
        se presentan las variables que conforman los datos de estos registros. Esta información se 
        actualiza de acuerdo a la selección de filtros
        ''')
st.divider() 
st.subheader('Valores descriptivos de la expectativa de vida')

# Métricas
col_met1, col_met2, col_met3, col_met4, col_met5 = st.columns(5)
col_met1.metric('Cantidad de Datos', df_filtrado['Life expectancy'].count())
col_met2.metric('Promedio', df_filtrado['Life expectancy'].mean(), format='%.2f')
col_met3.metric('Desviación Estándar', df_filtrado['Life expectancy'].std(), format='%.3f')
col_met4.metric('Valor Mínimo', df_filtrado['Life expectancy'].min(), format='%.1f')
col_met5.metric('Valor Máximo', df_filtrado['Life expectancy'].max(), format='%.1f')
st.caption('''
        Los datos que se presentan en esta sección comprenden el comportamiento estadístico de los
        valores asociados a la "Expectativa de Vida", entre estos se encuentra el valor promedio con 
        su respectiva desviación, el conteo de valores usados para calcular los valores anteriores y, 
        adicionalmente, muestra el valor máximo y mínimo de los datos analizados. Los datos se actualizan 
        de acuerdo con la selección de los filtros
        ''')
st.divider()

# Visualización
st.subheader('Gráficas asociadas al análisis de la información que determinan la expectativa de vida según la OMS')
col1, col2 = st.columns(2)
with col1:
    st.text('Relación entre el producto interno bruto y el porcentaje de gastos en salud')
    fig1, ax1 = plt.subplots()
    if not df_filtrado.empty:
        sns.scatterplot(data=df_filtrado, x='GDP', y='percentage expenditure', hue='Status', ax=ax1)
        plt.xlabel('Producto Interno Bruto (GDP)')
        plt.ylabel('Porcentaje Gastos en Salud (%)')
    else:
        ax1.text(0.5, 0.5, 'Sin datos para los filtros seleccionados', ha='center', va='center')
        ax1.axis('off')
    st.pyplot(fig1)
    st.caption('''
            Nota: En el análisis de la expectativa de vida las variables "Producto Interno Bruto" y 
            "Porcentaje Gastos en Salud" se determina que son fuertemente relacionables y, por lo tanto, 
            el aumento de los indicadores de estas variables se traducen en un mejoramiento de la 
            expectativa de vida
            ''')

with col2:
    st.text('Cobertura de inmunización contra el polio a niños y niñas menores de un año')
    fig2, ax2 = plt.subplots()
    if not df_filtrado.empty:
        sns.kdeplot(data=df_filtrado, x='Polio', hue='Status', ax=ax2)
        plt.xlabel('Cobertura contra el Polio')
        plt.ylabel('Densidad')
    else:
        ax2.text(0.5, 0.5, 'Sin datos para los filtros seleccionados', ha='center', va='center')
        ax2.axis('off')
    st.pyplot(fig2)
    st.caption('''
            Nota: El gráfico muestra el comportamiento de la capacidad de los paises para la vacunación 
            de los niños y niñas menores de un año, siendo los paises en desarrollo los de mejor desempeño 
            en la cobertura de vacunación contra el Polio
            ''')

col3, col4 = st.columns(2)
with col3:
    st.text('División porcentual entre paises desarrollados y en desarrollo')
    pc_status = df_filtrado['Status'].value_counts(normalize=True) * 100 # Conteo porcentual
    fig3, ax3 = plt.subplots()
    if not pc_status.empty:
        ax3.pie(pc_status.values, labels=pc_status.index, autopct='%1.2f%%', colors=['plum','khaki'])
    else:
        ax3.text(0.5, 0.5, 'Sin datos para los filtros seleccionados', ha='center', va='center')
        ax3.axis('off')
    st.pyplot(fig3)
    st.caption('''
            Nota: Se presenta la distribución porcentual de los paises según su status de desarrollado o
            en desarrollo. A nivel global, el porcentaje de paises en desarrollo comprende el 82.57% de 
            la cantidad total de paises relacionados en la información
            ''')

with col4:
    st.text('Relación entre el nivel de escolaridad y la expectativa de vida')
    fig4, ax4 = plt.subplots()
    df_filt_col4 = df_filtrado[df_filtrado['Schooling']!=0]
    if not df_filt_col4.empty:     
        sns.scatterplot(data=df_filt_col4, x='Schooling', y='Life expectancy', hue='Status', ax=ax4)
        plt.xlabel('Años Promedio de Escolaridad')
        plt.ylabel('Expectativa de Vida')
    else:
        ax4.text(0.5, 0.5, 'Sin datos para los filtros seleccionados', ha='center', va='center')
        ax4.axis('off')
    st.pyplot(fig4)
    st.caption('''
            Nota: El gráfico representa la relación entre el nivel de años de escolaridad y la expectativa 
            de vida de los paises a través del tiempo. Su interpretación se desarrolla diferenciando los datos 
            entre paises desarrollados y en desarrollo
            ''')

st.caption('Nota General: Las gráficas se actualizan de acuerdo con la selección de los filtros')

# Validación Estadística
st.divider()
st.subheader('Resultados de la prueba estadística entre el status de los paises y la cantidad de personas que contraen Hepatitis B para el análisis de la expectativa de vida')
from scipy import stats

df_mean_dev = df[df['Status']=='Developed'] # Diseño de grupo de media paises desarrollados
df_mean_dev = df_mean_dev['Hepatitis B']

df_mean_dving = df[df['Status']=='Developing'] # Diseño de grupo de media paises en desarrollo
df_mean_dving = df_mean_dving['Hepatitis B']

stat, p_value = stats.ttest_ind(df_mean_dev.values, df_mean_dving.values, equal_var=False, nan_policy='omit') # Ejecución prueba T independiente

def result(value):
    text = ''
    if value >= 0.05: # Verificación de hipotesis con un alpha de 0.05
        text = 'No hay diferencia significativa'
        # 'No hay diferencia significativa para la expectativa de vida entre paises desarrollados y en desarrollo con respecto a la cantidad de personas que contraen Hepatitis B'
    else:
        text = 'Si hay diferencia significativa'
        #'Si hay diferencia significativa para la expectativa de vida entre paises desarrollados y en desarrollo con respecto a la cantidad de personas que contraen Hepatitis B'
    return text

col_stat1, col_stat2, col_stat3, col_stat4, col_stat5 = st.columns(5)
with col_stat1:
    st.caption('Promedio de personas que contraen Hepatitis B en paises desarrollados')
    st.metric('', df_mean_dev.mean(), format='%.2f')
with col_stat2:
    st.caption('Promedio de personas que contraen Hepatitis B en paises en desarrollo')
    st.metric('', df_mean_dving.mean(), format='%.2f')
with col_stat3:
    st.caption('Valor estadístico de la prueba T')
    st.metric('', stat, format='%.3f')
with col_stat4:
    st.caption('Valor de probabilidad calculada')
    st.metric('', p_value, format='%.3f')
with col_stat5:
    st.caption('Resultado de la prueba estadística - Probabilidad mínima esperada de 0.05')
    st.subheader(result(p_value))

st.caption('''
        Análisis: Basados en los datos obtenidos de la prueba, se determina que si hay diferencias represantativa 
        entre las variables analizadas, esto implica que comparar el mayor número de casos de Hepatitis B en paises 
        desarrollados contra el menor número de casos relativos en paises en desarrollo, no determina que se hayan 
        manejado los casos de Hepatitis B del mismo modo entre los paises y, que de cierto modo, esto puede influir 
        en el cambio del valor de la expectativa de vida
        ''')

# Análisis de Resultados
st.divider()
st.subheader('Interpretación de resultados')
st.write('''
        El análisis anterior de la base de datos de la Expectativa de Vida de la OMS se basó en interpretar el comportamiento 
        de distintos factores económicos, de salubridad, educación y sociales, con el fin de proyectar la expectativa de vida 
        de los países que aportaron información a las estadísticas de la Organización Mundial de la Salud.\n
        Se evidenció que existen factores determinantes que influyen en la expectativa de vida entre los países. La 
        principal diferencia radica en el estatus de cada nación: los países desarrollados ofrecen mejores condiciones de 
        vida a sus habitantes, lo que impulsa un aumento en este indicador. Adicionalmente, se observó que los aspectos 
        económicos y de salubridad son los que mejor explican los cambios en la expectativa de vida.\n
        A nivel general, se recomienda buscar opciones para complementar la información faltante en los registros incompletos 
        mediante datos verificables. Finalmente, se sugiere que los métodos estadísticos para complementar datos vacíos se 
        utilicen solo como último recurso, ya que la complejidad de la información de cada país responde a múltiples causas 
        ligadas a su entorno, cultura y desarrollo socioeconómico.
        ''')