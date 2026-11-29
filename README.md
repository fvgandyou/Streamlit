# Análisis Exploratorio de Datos: Expectativa de Vida (OMS)

## Descripción del Proyecto

Este proyecto consiste en una aplicación web interactiva desarrollada con **Streamlit** para presentar los resultados del Análisis Exploratorio de Datos (EDA) sobre los factores socioeconómicos, demográficos y sanitarios que influyen en la expectativa de vida a nivel global. A través de visualizaciones dinámicas y filtros interactivos, el dashboard permite explorar tendencias temporales, comparar indicadores entre países desarrollados y en vías de desarrollo, y evaluar correlaciones clave entre variables de salud pública y calidad de vida.

Para el desarrollo de este análisis se utilizó el conjunto de datos **`LifeExpectancyData.csv`**, proveniente del Observatorio Mundial de la Salud (GHO) de la Organización Mundial de la Salud (OMS), el cual recopila registros de 193 países durante el periodo 2000–2015. Se seleccionó este dataset debido a su riqueza multivariable (22 indicadores que abarcan mortalidad adulta e infantil, gasto en salud, escolaridad, inmunización y PIB) y porque representa un caso ideal para aplicar técnicas de limpieza de datos, detección de valores atípicos (*outliers*) y análisis estadístico aplicado a la toma de decisiones.

---

## Dashboard en Vivo

* **Enlace a la aplicación en Streamlit Community Cloud:** [Haz clic aquí para ver el dashboard interactivo](https://app-lifexpectoms.streamlit.app/)

### Vista Previa del Dashboard

[![Life-Expect1.png](https://i.postimg.cc/L5NzCPgd/Life-Expect1.png)](https://postimg.cc/MffMXvYt)

[![Life-Expect2.png](https://i.postimg.cc/ZRmpJHr5/Life-Expect2.png)](https://postimg.cc/Tykp9r7z)

---

## Hallazgos Principales del EDA

A partir de la exploración estadística y visual de los datos, se destacan los siguientes hallazgos principales:

1. **Correlación fuerte con educación e ingresos:** La escolaridad (`Schooling`) y la composición de ingresos de los recursos (`Income composition of resources`) presentan una correlación positiva altamente significativa con la esperanza de vida, superando incluso el impacto directo de otras variables económicas aisladas.
2. **Brecha estructural por nivel de desarrollo:** Existe una diferencia marcada y sostenida en la esperanza de vida promedio entre países catalogados como *Desarrollados* frente a aquellos *En vías de desarrollo*, impulsada principalmente por menores tasas de mortalidad adulta e infantil.
3. **Impacto crítico de la mortalidad adulta y el VIH/SIDA:** Las variables `Adult Mortality` y `HIV/AIDS` muestran las correlaciones negativas más pronunciadas respecto a la longevidad, evidenciando su peso determinante en la reducción de la esperanza de vida en regiones específicas.
4. **Calidad de datos y valores atípicos:** Se identificaron valores faltantes concentrados en indicadores financieros (`GDP`, `Population`) y registros atípicos en variables como mortalidad infantil y sarampión, los cuales fueron evaluados y documentados manteniendo la trazabilidad de los datos.

---

## Instrucciones de Instalación y Ejecución Local

Para reproducir este proyecto en tu entorno local, sigue estos pasos:

### 1. Clonar el repositorio
Abre tu terminal y descarga el código fuente del proyecto:
```bash
cd Streamlit
git clone [https://github.com/fvgandyou/Streamlit.git](https://github.com/fvgandyou/Streamlit.git)
```
**Nota:** Recuerda ejecutar estos códigos en la carpeta seleccionada para el proyecto
### 2. Crear y activar un entorno virtual (Opcional)
```bash
# En Windows
python -m venv venv
venv\Scripts\activate

# En macOS / Linux
python3 -m venv venv
source venv/bin/activate
```
### 3. Instalar las dependencias necesarias
Asegúrate de tener instalados los paquetes requeridos para ejecutar el script y las gráficas:
```bash
pip install -r requirements.txt
```
### 4. Ejecutar la aplicación de Streamlit
```bash
py -m streamlit run app_fvg.py
```
Una vez ejecutado el comando, la aplicación se abrirá automáticamente en tu navegador predeterminado (generalmente en `http://localhost:8501`)

---

## Información Académica
- Estudiante: Ferney Velasco Garzón
- Curso: Programación para el Análisis de Datos
- Programa: Especialización en Ciencia de Datos y Analítica
- Universidad: Universidad Nacional Abierta y a Distancia (UNAD)
- Fecha: Noviembre de 2026
