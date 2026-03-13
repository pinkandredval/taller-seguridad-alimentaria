# Análisis de Correlación: Infraestructura de Vivienda e Inseguridad Alimentaria en Colombia 🇨🇴

**Autor:** Valentina Muñoz Palma

---

## ¿De qué trata esto?

Este proyecto analiza la relación entre las condiciones físicas de la vivienda y la seguridad alimentaria a nivel departamental en Colombia. La idea principal es ver si variables como el material del techo, el acceso a agua potable o la ubicación geográfica tienen alguna asociación con los niveles de hambre reportados.

Para eso se combinaron dos fuentes de datos:

- **Microdatos del DANE – Encuesta de Calidad de Vida (ECV):** se usaron variables de ubicación geográfica (`CLASE`: Urbano/Rural), material de techos (`P4567`) y acceso a servicios básicos.
- **Reporte de Inseguridad Alimentaria – WFP 2024:** datos procesados para clasificar cada departamento en uno de tres niveles de hambre: **Bajo**, **Medio** o **Alto**.

---

## Estructura del proyecto

```
📂 taller-seguridad-alimentaria
 ┣ 📂 datos_dane                   # Microdatos del DANE (Vivienda y Características)
 ┣ 📂 informe                      # Documentación técnica y PDF de referencia
 ┣ 📂 notebooks                    # Análisis en Jupyter (.ipynb)
 ┃ ┣ 📜 analisis_estadistico.ipynb
 ┃ ┗ 📜 analisis_pyspark.ipynb
 ┣ 📂 resultados                   # Gráficos (PNG) y datos procesados (CSV)
 ┃ ┣ 📜 datos_con_grupos.csv
 ┃ ┗ 📜 dispersion_hacinamiento.png
 ┣ 📜 Dockerfile
 ┣ 📜 docker-compose.yml
 ┣ 📜 analisis_docker.py
 ┣ 📜 requirements.txt
 ┗ 📜 README.md
```

---

## Cómo correr el proyecto

El análisis está preparado para correr dentro de un contenedor Docker, así que no hay que preocuparse por instalar dependencias manualmente.

**1. Clonar el repositorio**
```bash
git clone https://github.com/usuario/taller-seguridad-alimentaria.git
cd taller-seguridad-alimentaria
```

**2. Descargar los datos**

Antes de ejecutar, hay que tener los datos en la carpeta correspondiente:
- [Microdatos de Vivienda – DANE](https://www.dane.gov.co/index.php/estadisticas-por-tema/salud/calidad-de-vida-ecv)
- [Reporte de Seguridad Alimentaria – WFP 2024](https://www.wfp.org/publications)

**3. Levantar el entorno con Docker**
```bash
docker-compose up
```

Luego abrir el navegador en: [http://localhost:8888](http://localhost:8888) para acceder a Jupyter Notebook.

---

## Principales hallazgos

### 1. Distribución urbano-rural según nivel de inseguridad

Se encontró un patrón bastante claro: los departamentos con inseguridad alimentaria **baja** tienen una composición mayoritariamente urbana, mientras que los de inseguridad **alta** son predominantemente rurales. Esto ya da una primera señal de que la zona de residencia está relacionada con los niveles de hambre.

---

### 2. Acceso a agua por tubería (`P8520S5`)

Esta fue la variable con la brecha más pronunciada del análisis.

| Grupo de Inseguridad | Acceso Urbano (%) | Acceso Rural (%) |
|---|---|---|
| Bajo | 95.9% | 74.7% |
| Medio | 97.4% | 65.6% |
| Alto | 90.6% | 43.6% |

Algunos puntos a destacar:

- En departamentos con **hambre alta**, menos de la mitad de la población rural (43.6%) tiene acceso a agua por tubería.
- Las zonas urbanas mantienen coberturas muy altas independientemente del grupo, lo que muestra que el problema se concentra fuertemente en lo rural.
- La caída en cobertura rural entre el grupo de hambre media y alta es bastante drástica, no gradual.

---

### 3. Material del techo (concreto vs. zinc)

Independientemente del nivel de inseguridad alimentaria del departamento, se mantiene un patrón consistente:

- El **techo de concreto/cemento** es predominante en zonas urbanas.
- El **techo de zinc** es el material más común en zonas rurales.

Esto confirma que la calidad de la vivienda sigue siendo un marcador de diferencia urbano-rural bastante estable.

---

### 4. Fuerza de asociación – V de Cramer (Zona vs. Material del techo)

Para medir qué tan relacionadas están la zona (urbano/rural) y el tipo de techo dentro de cada grupo, se calculó la V de Cramer:

| Grupo de Inseguridad | V de Cramer | Interpretación |
|---|---|---|
| Bajo | 0.46 | Asociación alta |
| Medio | 0.42 | Asociación intermedia |
| Alto | 0.38 | Asociación baja |

El resultado más interesante acá: en el grupo de **hambre alta**, la asociación *baja*. Eso sugiere que en los departamentos más afectados, la precariedad en los materiales de construcción ya no distingue tanto entre lo urbano y lo rural, es decir, se vuelve un problema más generalizado.

---

### 5. Hacinamiento y correlación lineal

Se evaluó si el número de hogares por vivienda tenía algún efecto sobre la seguridad alimentaria. El análisis mostró que **no existe una correlación alta** entre estas dos variables.

Esto apunta a que el hambre responde más a factores estructurales (acceso a agua, tipo de materiales, ubicación geográfica) que a la cantidad de personas que comparten una vivienda.

---

## Tecnologías usadas

- Python 3
- Pandas / PySpark
- Jupyter Notebook
- Docker / Docker Compose
- Matplotlib / Seaborn

---

> *Proyecto académico desarrollado como parte del curso de estadística aplicada.*