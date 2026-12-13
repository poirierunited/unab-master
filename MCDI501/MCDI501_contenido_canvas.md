# MCDI501 · Estadística computacional para la toma de decisiones

> **Guía de estudio completa del curso.** Está hecha a partir del contenido de Canvas (exportado el 2026-12-08), los apuntes, los tutoriales y las plantillas del profesor, **y del trabajo real de tu grupo** (Formativa 1, Sumativa 1, Sumativa 2 y Sumativa 3 del repositorio `mcdi501-desercion-estudiantil/`). La Sumativa 3 se agregó el 13 de diciembre en la sección [IV.5](#iv5-sumativa-3-modelamiento-predictivo-integrado-lo-que-hicimos); su versión para imprimir es `MCDI501_guia_estudio_S3.tex`. Está pensada para leerse **una sola vez, de principio a fin**, sin saber estadística previa: primero la teoría (Partes I–III) y luego cómo se aplicó en tu proyecto (Parte IV).
>
> - Los gráficos están en la carpeta [`img/`](img/). Los diagramas usan **Mermaid** y las fórmulas usan LaTeX (`$...$`). Ambos se ven bien en GitHub, en VS Code (con la vista previa de Markdown y la extensión *Markdown Preview Mermaid Support*) y en Obsidian.
> - Cuando veas **🎯 En tu proyecto**, es la conexión del concepto con el proyecto de deserción estudiantil de tu grupo.

---

## Índice

0. [Qué hacer AHORA (estado al 8 de diciembre)](#0-qué-hacer-ahora-estado-al-8-de-diciembre)
1. [El curso en una página](#1-el-curso-en-una-página)
2. [Glosario esencial (consúltalo cuando te pierdas)](#2-glosario-esencial)
3. [PARTE I · Unidad 1: Fundamentos — descriptiva e inferencia (Semana 1)](#parte-i--unidad-1-fundamentos-semana-1-fases-0-1-y-2)
4. [PARTE II · Unidad 2: Simulación y remuestreo (Semana 2)](#parte-ii--unidad-2-simulación-y-remuestreo-semana-2-fase-3)
5. [PARTE III · Unidad 3: Modelamiento predictivo (Semana 3)](#parte-iii--unidad-3-modelamiento-predictivo-semana-3-fases-3-y-4)
6. [PARTE IV · Tu proyecto, paso a paso: F1 → S1 → S2 → S3](#parte-iv--tu-proyecto-paso-a-paso-grupo-6)
7. [PARTE V · Las evaluaciones explicadas, con su rúbrica](#parte-v--las-evaluaciones-explicadas)
8. [PARTE VI · Información administrativa, recursos y anuncios](#parte-vi--información-del-curso-recursos-y-anuncios)
9. [Apéndice A · Chuleta de Python](#apéndice-a--chuleta-de-python)
10. [Apéndice B · Autoevaluación rápida](#apéndice-b--autoevaluación-rápida)

---

## 0. Qué hacer AHORA (estado al 8 de diciembre)

> Las horas están en hora de Chile. Canvas guarda las fechas en UTC: `2026-12-14T02:59Z` corresponde al **domingo 13 de diciembre a las 23:59** en Chile.

| Evaluación | Peso | Vence (Chile) | Estado |
|---|---|---|---|
| Formativa 1 · Informe 1 (ficha del dataset + EDA) | 0 % | dom 13 dic, 23:59 | Recomendaban entregarla en la semana 1 |
| Sumativa 1 · Informe técnico de avance (EDA + inferencia) | **20 %** | mié 2 dic, 23:59 | ✅ Entregada. La retroalimentación está en Canvas |
| Sumativa 2 · Informe 3 (validación, simulación y remuestreo) | **20 %** | mié 9 dic, 23:59 | ✅ Entregada (informe, notebook y `resultados_validados.md`) |
| Formativa 2 · Informe 4 (práctica de regresión logística) | 0 % | dom 13 dic, 23:59 | Es un ensayo de la S3 |
| **Sumativa 3 · Cierre y comunicación del proyecto** | **60 %** | **dom 13 dic, 23:59** | 🔴 Vale más que todo lo demás junto |
| Sesión sincrónica 3 (Zoom) | — | **mié 9 dic, 21:00** | Movida desde el martes por el festivo |

```mermaid
gantt
    title Calendario MCDI501 (diciembre 2026)
    dateFormat  YYYY-MM-DD
    axisFormat  %d-%b
    section Semana 1
    Unidad 1 (descriptiva e inferencia) :done, u1, 2026-11-24, 7d
    Sumativa 1 (20%)                    :milestone, done, s1, 2026-12-02, 0d
    section Semana 2
    Unidad 2 (simulación y remuestreo)  :done, u2, 2026-11-30, 7d
    Sumativa 2 (20%)                    :milestone, done, s2, 2026-12-09, 0d
    section Semana 3
    Unidad 3 (modelos predictivos)      :active, u3, 2026-12-07, 7d
    Formativa 2 + Sumativa 3 (60%)      :crit, milestone, s3, 2026-12-13, 0d
```

**Ruta de lectura recomendada:**

1. **Lectura completa (la ideal):** de arriba abajo. Cada concepto de las Partes I–III tiene un recuadro 🎯 que conecta con tu proyecto, y la Parte IV cuenta el proyecto completo con sus números y figuras.
2. **Si tienes poco tiempo, para la S3:**
   - el glosario ([sección 2](#2-glosario-esencial));
   - la [Parte IV](#parte-iv--tu-proyecto-paso-a-paso-grupo-6), para entender qué hizo tu grupo y qué queda pendiente;
   - la [Parte III](#parte-iii--unidad-3-modelamiento-predictivo-semana-3-fases-3-y-4), sobre todo la regresión logística, las métricas y la [III.8](#iii8-temas-extra-que-vas-a-necesitar-en-la-s3);
   - el checklist de la [Sumativa 3](#v5-sumativa-3--cierre-y-comunicación-del-proyecto-60--108-pts-).

---

## 1. El curso en una página

**Nombre:** MCDI501 — Estadística computacional para la toma de decisiones
**Programa:** Magíster en Ciencia de Datos e Inteligencia Artificial (UNAB), periodo 2026
**Docente que dicta las sesiones:** Jean Paul Maidana González (Canvas muestra a "Ariel Pérez" en una plantilla sin completar)
**Duración:** 3 semanas intensivas (24 de noviembre a 13 de diciembre)
**Metodología:** ABP (*Aprendizaje Basado en Proyectos*). Todo el curso gira en torno a **un solo proyecto grupal sobre un dataset real**. Cada evaluación construye sobre la anterior.

### ¿De qué trata, en palabras simples?

Usar estadística y programación (Python) para **tomar decisiones cuando hay incertidumbre**, es decir, cuando no sabes con certeza qué va a pasar. El curso avanza en tres pasos:

```mermaid
flowchart LR
    A["<b>Unidad 1</b><br/>DESCRIBIR e INFERIR<br/>¿Cómo son mis datos?<br/>¿Qué puedo decir de la población?"] --> B["<b>Unidad 2</b><br/>SIMULAR y VALIDAR<br/>¿Qué tan confiables son<br/>mis conclusiones?"]
    B --> C["<b>Unidad 3</b><br/>PREDECIR<br/>¿Puedo anticipar quién<br/>va a desertar?"]
    A -.-> S1["Sumativa 1 · 20%"]
    B -.-> S2["Sumativa 2 · 20%"]
    C -.-> S3["Sumativa 3 · 60%"]
```

### Resultados de Aprendizaje (RA) e Indicadores de Desempeño (ID)

Los **RA** dicen *qué debes saber hacer al terminar*. Los **ID** son las conductas concretas con las que te evalúan, y la rúbrica de cada evaluación los menciona por número.

| RA | Qué significa en simple | ID asociados |
|---|---|---|
| **RA1.** Aplicar conceptos fundamentales de probabilidad e inferencia estadística en problemas de decisión bajo incertidumbre | Describir datos y sacar conclusiones sobre una población a partir de una muestra | **1.1** Elegir un dataset (salud, educación o industria) e identificar variables, tipos y relaciones · **1.2** Estadística descriptiva con medidas y gráficos · **1.3** Estimación puntual e intervalos de confianza · **1.4** Pruebas de hipótesis |
| **RA2.** Implementar métodos computacionales de simulación y remuestreo para decidir en escenarios complejos | Usar el computador para "repetir el experimento" miles de veces y medir la incertidumbre | **2.1** Monte Carlo, bootstrap o jackknife en Python · **2.2** Generar datos sintéticos para estudiar estimadores y modelos · **2.3** Análisis de sensibilidad |
| **RA3.** Evaluar modelos de regresión para predicción y clasificación | Construir y evaluar modelos que predicen | **3.1** Ajustar regresión lineal múltiple y logística · **3.2** Evaluar con métricas (precisión, error, sensibilidad) · **3.3** Comunicar resultados con visualizaciones y reportes |

### Las fases del proyecto (ABP)

```mermaid
flowchart TD
    F0["<b>Fase 0</b> · Diagnóstico<br/>Prueba sin nota de conocimientos previos"] --> F1
    F1["<b>Fase 1</b> · Definir el problema<br/>Elegir dataset, identificar variables<br/>→ Formativa 1 (ficha + foro)"] --> F2
    F2["<b>Fase 2</b> · Recopilar y analizar información<br/>Descriptiva, IC, pruebas de hipótesis<br/>→ Sumativa 1"] --> F3
    F3["<b>Fase 3</b> · Desarrollar la solución<br/>Sem 2: simulación y remuestreo → Sumativa 2<br/>Sem 3: modelos predictivos → Formativa 2"] --> F4
    F4["<b>Fase 4</b> · Comunicar<br/>Informe final + video de 10 min<br/>→ Sumativa 3"]
```

> 💡 La página de bienvenida de Canvas habla de "flujos de caja, rentabilidad privada y social, proyecto de inversión". Es **texto copiado de una plantilla de otro curso** y no aplica aquí. Lo que se evalúa realmente es lo de las rúbricas.

### Ponderaciones

| Evaluación | Peso | Qué evalúa |
|---|---|---|
| Formativas 1 y 2 | 0 % | Práctica con retroalimentación |
| Sumativa 1 | 20 % | RA1: descriptiva, IC y pruebas de hipótesis |
| Sumativa 2 | 20 % | RA2: bootstrap, permutación, Monte Carlo y robustez |
| Sumativa 3 | **60 %** | RA1 + RA2 + RA3: imputación, regresión logística, bootstrap del modelo, informe y video |

> 🎯 **En tu proyecto.** Tu grupo (Valentina Carvajal, José Fredes, Angelo Morales y Alejandro Poirier) trabaja con el dataset ***Predict Students' Dropout and Academic Success*** (UCI id 697). Tiene 4.424 estudiantes de una institución portuguesa y 36 variables. La pregunta es **¿quién deserta?** El objetivo binario es **Dropout = 1** frente a **Graduate = 0**. Se excluyen los 794 estudiantes *Enrolled*, porque todavía no tienen desenlace. La muestra de análisis queda en **3.630 estudiantes: 1.421 desertores (39,1 %) y 2.209 titulados (60,9 %)**. Repositorio: `mcdi501-desercion-estudiantil/`.

---

## 2. Glosario esencial

Vuelve aquí cada vez que aparezca una palabra que no conoces.

| Término | Qué es, en simple | Ejemplo |
|---|---|---|
| **Población** | Todo el grupo sobre el que quieres concluir | Todos los estudiantes de esa institución, pasados y futuros |
| **Muestra** | La parte de la población que realmente observaste | Tus 3.630 estudiantes |
| **n** | Tamaño de la muestra | n = 3.630 |
| **Variable** | Una característica que cambia entre individuos | Edad, nota, ¿desertó? |
| **Observación** | Una fila del dataset, es decir, un individuo | Un estudiante |
| **Parámetro** | Un número **verdadero** de la población. Casi nunca se conoce. Se escribe con letras griegas | μ (media real), p (proporción real), σ (desviación real) |
| **Estadístico / estimador** | Un número calculado **con la muestra** para aproximar un parámetro. Se escribe con letras latinas o con "gorro" | x̄ (media muestral), p̂ = 0,391, s |
| **Estimación puntual** | Un solo número como respuesta | "La tasa de deserción es 39,1 %" |
| **Media (x̄, μ)** | El promedio: sumar todo y dividir por n | — |
| **Mediana** | El valor del medio al ordenar los datos | — |
| **Desviación estándar (s, σ)** | Cuánto se alejan los datos, en promedio, de la media | — |
| **Varianza (s², σ²)** | La desviación estándar al cuadrado | — |
| **Distribución** | La "forma" que tienen los valores: cuáles son frecuentes y cuáles raros | Campana normal, sesgada, etc. |
| **Error estándar (EE o SE)** | Cuánto variaría tu **estimador** si repitieras el muestreo. No es lo mismo que la desviación estándar de los datos | EE de la media = s/√n |
| **IC (intervalo de confianza)** | Un rango de valores plausibles para el parámetro | "Entre 37,5 % y 40,7 %, con 95 % de confianza" |
| **Nivel de confianza** | Qué tan seguido acierta el método del IC a largo plazo | 95 % |
| **Hipótesis nula (H₀)** | La afirmación "no pasa nada": no hay diferencia ni efecto | "La nota media es igual en desertores y titulados" |
| **Hipótesis alternativa (H₁)** | Lo que sospechas que ocurre | "Las notas son distintas" |
| **α (alfa), nivel de significancia** | El riesgo que aceptas de equivocarte al rechazar H₀ | 0,05 = 5 % |
| **Valor p** | Si H₀ fuera cierta, la probabilidad de ver un resultado tan extremo como el tuyo o más | p = 0,003 → muy raro → se rechaza H₀ |
| **Estadísticamente significativo** | p < α. La diferencia probablemente no es azar | — |
| **Outlier (valor atípico)** | Un valor muy alejado del resto | Un estudiante de 70 años |
| **Correlación (r)** | Qué tan fuerte es la relación **lineal** entre dos variables numéricas, de −1 a +1 | r = 0,7 entre notas de 1.er y 2.º semestre |
| **Simulación** | Imitar un proceso aleatorio en el computador muchas veces | Lanzar un dado virtual 10.000 veces |
| **Semilla (seed)** | Número que fija la secuencia "aleatoria" para que el resultado sea reproducible | `np.random.default_rng(42)` |
| **Monte Carlo** | Estimar algo simulando muchas veces con números aleatorios y promediando | — |
| **Remuestreo** | Sacar nuevas muestras **de tu propia muestra** | Bootstrap, jackknife, permutación |
| **Bootstrap** | Remuestrear **con reemplazo** para medir la incertidumbre de un estimador | 10.000 remuestras → IC |
| **Jackknife** | Recalcular el estimador quitando una observación a la vez | Detecta observaciones influyentes |
| **Test de permutación** | Mezclar las etiquetas de grupo al azar para ver si la diferencia real podría ser casualidad | — |
| **Datos sintéticos** | Datos artificiales generados para imitar a los reales | — |
| **Análisis de sensibilidad** | Cambiar los supuestos o las entradas y ver cuánto cambia el resultado | — |
| **Robusto** | Un resultado que no cambia mucho cuando cambias supuestos o quitas outliers | — |
| **Variable dependiente / objetivo (y)** | Lo que quieres predecir | `desercion` (0 o 1) |
| **Variable independiente / predictora (x)** | Lo que usas para predecir | Nota de admisión, edad, etc. |
| **Modelo** | Una fórmula que relaciona las x con la y | Regresión logística |
| **Coeficiente (β)** | El "peso" de cada variable en el modelo | — |
| **Odds ratio (OR)** | Cuánto se multiplican las "chances" de que ocurra algo cuando la variable aumenta en 1 | OR = 2 → el doble de chances |
| **Overfitting** | El modelo memoriza los datos de entrenamiento y falla con datos nuevos | — |
| **Train / test** | Datos para entrenar el modelo y datos reservados para evaluarlo | 70 % / 30 % |
| **Imputar** | Rellenar valores faltantes con una estimación razonable | — |
| **Tamaño del efecto** | Cuán **grande** es una diferencia o asociación, más allá de si es significativa | d de Cohen = −0,26 (pequeño) |
| **Potencia** | Probabilidad de detectar un efecto que sí existe (1 − P(error tipo II)) | Con 50 por grupo, solo un 25 % para d = 0,26 |
| **Cobertura** | % real de IC que contienen el valor verdadero (debería ser ≈ 95 %) | IC t de la edad con n = 20: 90 % |
| **Riesgo relativo (RR)** | Cociente entre dos proporciones | 94,0 % / 30,7 % = 3,07 |
| **Intervalo de predicción** | Rango donde caerá un **caso o grupo nuevo**. Es más ancho que el IC del promedio | Cohorte de 400: entre 34 % y 44 % |
| **Media recortada** | Promedio después de quitar el x % más alto y más bajo. Es robusta a outliers | Edad: 23,46 → 21,74 (al 10 %) |
| **Regularización** | Multa al tamaño de los coeficientes para estabilizar modelos con variables redundantes | Ridge, Lasso |
| **AIC / BIC** | Criterios para comparar modelos: premian el ajuste y castigan cada variable. Menor es mejor; el BIC castiga más | M2 (AIC) tiene 13 variables, M3 (BIC) tiene 7 |
| **VIF** | Cuánto se infla la varianza de un coeficiente por su correlación con las otras variables. Sobre 5 es problema | Aprobadas de ambos semestres: hasta 8,7 |
| **AUC** | Probabilidad de que el modelo dé más riesgo a un desertor que a un titulado elegidos al azar | Modelo final: 0,940 |
| **Recall** | De los que realmente abandonan, qué % detecta el modelo | Modelo final: 86,6 % |
| **Ponderación de clases** | Dar más peso a la clase menos frecuente al ajustar el modelo | 1,28 para el abandono |
| **Fuga de información** | Usar datos del test al entrenar; infla el desempeño | Los imputadores se ajustan solo con el train |

**Notación que verás en todos lados:**

| Símbolo | Se lee | Significa |
|---|---|---|
| μ | "mu" | Media de la **población** |
| x̄ | "x barra" | Media de la **muestra** |
| σ | "sigma" | Desviación estándar de la población |
| s | — | Desviación estándar de la muestra |
| p, p̂ | "p", "p gorro" | Proporción poblacional y proporción muestral |
| Σ | "sumatoria" | Sumar todos los términos |
| β₀, β₁… | "beta cero", "beta uno" | Coeficientes de un modelo |
| H₀, H₁ | "hache cero", "hache uno" | Hipótesis nula y alternativa |
| α | "alfa" | Nivel de significancia |
| ρ, r | "rho", "r" | Correlación (poblacional y muestral) |

---
# PARTE I · Unidad 1: Fundamentos (Semana 1, Fases 0, 1 y 2)

## I.0 Qué pedía Canvas esta semana

- **Fase 0, Diagnóstico.** Una prueba sin nota para medir conocimientos previos de estadística, probabilidad y Python.
- **Fase 1, Definición y orientación.** Elegir en grupo un **dataset real** (salud, educación, medioambiente o industria). Después se identifican sus variables, su **tipo** y las **posibles relaciones** entre ellas. El producto es una **ficha descriptiva** que se publica en el foro, donde además hay que comentar al menos 2 publicaciones de otros grupos (Formativa 1). La idea de esta fase es *entender el problema antes de modelarlo*.
- **Fase 2, Recopilación y análisis.** Se aplica **estadística descriptiva** (tendencia central, dispersión, gráficos), luego **estimación puntual e intervalos de confianza** y finalmente **pruebas de hipótesis**. El producto es un informe técnico de avance (Sumativa 1).

**Recursos de la semana**, en el orden de Canvas. Los archivos locales están en `Semana 1 - Fases 0-2/` y los notebooks del profesor en `Repo profesor - MCDI501-202683/01-apuntes/Semana01/`.

| # | Recurso | De qué trata | Archivo local |
|---|---|---|---|
| — | Video de bienvenida a la Unidad 1 y al proyecto ABP | Enfoque de la unidad y rol del proyecto | [f0_s00_video_bienvenida.pdf](<Semana 1 - Fases 0-2/f0_s00_video_bienvenida.pdf>) |
| — | Apunte: variables estadísticas y tipos de datos | Cualitativas y cuantitativas, niveles de medición | [f1_s01_apunte_tipos de variables.pdf](<Semana 1 - Fases 0-2/f1_s01_apunte_tipos de variables.pdf>) |
| — | Cápsula: análisis de relaciones entre variables | Matriz de correlación, dispersión, crosstabs | (video en Canvas) |
| 1 | Apunte: medidas de tendencia central | Media, mediana, moda | [f2_s01_apunte_Tendencia.pdf](<Semana 1 - Fases 0-2/f2_s01_apunte_Tendencia.pdf>) · [Media](<Semana 1 - Fases 0-2/f2_s01_apunte_Media.pdf>) |
| 2 | Apunte: medidas de dispersión y forma | Varianza, DE, CV, asimetría, curtosis | [f2_s01_apunte_Dispersión.pdf](<Semana 1 - Fases 0-2/f2_s01_apunte_Dispersión.pdf>) |
| 3 | Apunte: visualización de datos | Qué gráfico usar según el tipo de variable | [f1_s01_apunte_visualización.pdf](<Semana 1 - Fases 0-2/f1_s01_apunte_visualización.pdf>) |
| 4 | Tutorial: workflow de análisis de datos | Flujo completo: preparar, describir, estimar, inferir | [f2_s01_tutorial_workflow.ipynb](<Semana 1 - Fases 0-2/f2_s01_tutorial_workflow.ipynb>) |
| 5 | Apunte: fundamentos de inferencia | De la muestra a la población | [f2_s01_apunte_Inferencia.pdf](<Semana 1 - Fases 0-2/f2_s01_apunte_Inferencia.pdf>) |
| 6 | Apunte: intervalos de confianza | Z frente a t, interpretación, Python | (incluido en Inferencia) |
| 7 | Video: fundamentos de pruebas de hipótesis | H₀/H₁, α, valor p, errores tipo I y II | (video en Canvas) |
| 8 | Apunte: pruebas t y Z para una muestra | Procedimiento paso a paso | [f2_s01_apunte_PruebaT.pdf](<Semana 1 - Fases 0-2/f2_s01_apunte_PruebaT.pdf>) |
| 9 | Tutorial: estadística en Python | Descriptivos e IC con librerías | [f2_s01_tutorial_python.ipynb](<Semana 1 - Fases 0-2/f2_s01_tutorial_python.ipynb>) |
| 10 | Tutorial: suite completa de pruebas | Proporciones, t de 2 muestras, normalidad, chi-cuadrado | [f2_s01_tutorial_suite.ipynb](<Semana 1 - Fases 0-2/f2_s01_tutorial_suite.ipynb>) |
| 11 | Tutorial: notebook de análisis estadístico | Integra todo lo de la semana | [f2_s01_tutorial_notebook.ipynb](<Semana 1 - Fases 0-2/f2_s01_tutorial_notebook.ipynb>) |
| 12 | Infografía: cheatsheet pandas, numpy y scipy | Referencia rápida | [f2_s01_infografia_cheatsheet.pdf](<Semana 1 - Fases 0-2/f2_s01_infografia_cheatsheet.pdf>) |
| 13 | Apunte: datasets para las evaluaciones | Datasets disponibles y diccionarios | [f2_s01_apuntes_Dataset.pdf](<Semana 1 - Fases 0-2/f2_s01_apuntes_Dataset.pdf>) |
| — | Diapositivas de la sesión 1 | Clase sincrónica del 24 de noviembre | [Diapositiva-Semana01.pdf](<Semana 1 - Fases 0-2/Diapositiva-Semana01.pdf>) |

---

## I.1 Datos y tipos de variables

Antes de calcular cualquier cosa hay que saber **qué tipo de variable tienes**, porque el tipo decide qué cálculos, gráficos y pruebas tienen sentido.

```mermaid
flowchart TD
    V["Variable"] --> CUAL["<b>Cualitativa / categórica</b><br/>describe una cualidad o grupo"]
    V --> CUAN["<b>Cuantitativa / numérica</b><br/>es una cantidad medible"]
    CUAL --> NOM["<b>Nominal</b><br/>categorías sin orden<br/>ej: estado civil, carrera, sexo"]
    CUAL --> ORD["<b>Ordinal</b><br/>categorías con orden<br/>ej: nivel educativo de los padres"]
    CUAL --> BIN["<b>Binaria / dicotómica</b><br/>solo 2 valores<br/>ej: deserta sí/no, becado sí/no"]
    CUAN --> DIS["<b>Discreta</b><br/>se cuenta, valores enteros<br/>ej: asignaturas aprobadas, edad en años"]
    CUAN --> CON["<b>Continua</b><br/>se mide, admite decimales<br/>ej: nota de admisión, promedio"]
```

**Por qué importa:**

| Tipo | Resumen numérico | Gráfico adecuado | Pruebas típicas |
|---|---|---|---|
| Nominal o binaria | Frecuencias y porcentajes, moda | Barras, torta | Chi-cuadrado, prueba de proporciones |
| Ordinal | Mediana, percentiles, frecuencias | Barras ordenadas | Mann-Whitney, Spearman |
| Cuantitativa | Media, mediana, DE, rango, cuartiles | Histograma, boxplot, dispersión | t de Student, Pearson, regresión |

> ⚠️ **Trampa común.** Muchas variables categóricas vienen **codificadas con números**: en tu dataset, `Marital status` = 1, 2, 3… o `Course` = 33, 171… Que sea un número **no** la convierte en cuantitativa, y no tiene sentido sacar "el promedio del estado civil".

> 🎯 **En tu proyecto.** `Admission grade` (0–200) y la nota del 1.er semestre (0–20) son **continuas**. `Curricular units 1st sem (approved)` es **discreta**, porque es un conteo. `Age at enrollment` se registra en años enteros. `Tuition fees up to date` es **binaria** (al día o atrasado). `Target` es **nominal** con 3 categorías y la convertiste en **binaria** (`desercion`). El diccionario completo está en `mcdi501-desercion-estudiantil/docs/diccionario_variables.md`.

---

## I.2 Estadística descriptiva: resumir los datos

La **estadística descriptiva** solo *describe* lo que hay en la muestra, sin generalizar. Responde tres preguntas:

```mermaid
flowchart LR
    D["Estadística descriptiva"] --> T["¿Dónde está el CENTRO?<br/><i>tendencia central</i><br/>media · mediana · moda"]
    D --> DI["¿Qué tan DISPERSOS están?<br/><i>dispersión</i><br/>rango · varianza · DE · RIC · CV"]
    D --> F["¿Qué FORMA tienen?<br/><i>forma</i><br/>asimetría · curtosis"]
```

### I.2.1 Tendencia central: ¿cuál es el valor "típico"?

| Medida | Cómo se calcula | Ventaja | Desventaja |
|---|---|---|---|
| **Media** (x̄) | $\bar{x} = \frac{1}{n}\sum x_i$ (sumar todo y dividir por n) | Usa todos los datos y es la base de casi todo | **Los outliers la arrastran** |
| **Mediana** | El valor central al ordenar los datos. Si n es par, el promedio de los dos centrales | **Robusta**: no le afectan los outliers | Ignora la magnitud de los extremos |
| **Moda** | El valor más frecuente | Sirve para variables categóricas | Puede haber varias modas o ninguna |

**Ejemplo.** Edades de 5 estudiantes: 18, 19, 19, 20, **55**.

- Media = (18+19+19+20+55)/5 = **26,2**. No representa a nadie.
- Mediana = **19**. Representa mejor al grupo.
- Moda = **19**.

### I.2.2 Dispersión: ¿qué tan distintos son los datos entre sí?

Dos cursos pueden tener la misma nota promedio (5,0). Si en uno todos sacaron entre 4,8 y 5,2 y en el otro entre 2,0 y 7,0, son situaciones muy diferentes. La dispersión mide esa diferencia.

| Medida | Fórmula / idea | Cómo se interpreta |
|---|---|---|
| **Rango** | máximo − mínimo | Simple, pero depende solo de 2 valores (los extremos) |
| **Varianza** (s²) | $s^2 = \frac{1}{n-1}\sum (x_i - \bar{x})^2$ | Promedio de las distancias al cuadrado. Queda en "unidades²", así que se interpreta poco |
| **Desviación estándar** (s, DE) | $s = \sqrt{s^2}$ | **Distancia típica a la media**, en las mismas unidades que los datos. Es la medida más usada |
| **Coeficiente de variación** (CV) | $CV = s / \bar{x}$ × 100 % | Dispersión **relativa**. Permite comparar variables con escalas distintas |
| **Cuartiles** Q1, Q2, Q3 | Valores que dejan bajo ellos el 25 %, 50 % y 75 % de los datos | Q2 es la mediana |
| **RIC** (rango intercuartílico, IQR) | Q3 − Q1 | Dispersión del 50 % central. **Robusto** a los outliers |

> ❓ **¿Por qué se divide por n − 1 y no por n?** Al usar x̄ (que sale de los mismos datos) en vez del verdadero μ, los datos quedan un poco "más cerca" de su propia media de lo que están de μ. Dividir por n − 1 corrige esa subestimación. A esto se le llama **corrección de Bessel**, y en pandas `df.std()` ya usa n − 1.

### I.2.3 Forma: ¿la distribución es simétrica?

![Media, mediana y moda en distribuciones simétricas y asimétricas](img/asimetria.svg)

- **Asimetría (skewness).** Vale 0 si la distribución es simétrica. Es **positiva** si hay una cola larga a la derecha (pocos valores muy altos, como la edad o los ingresos): ahí **media > mediana**. Es **negativa** si la cola está a la izquierda.
- **Curtosis.** Indica qué tan "puntiaguda" es la distribución y qué tan pesadas son sus colas. Una curtosis alta significa más valores extremos de lo que se esperaría en una normal.

> 🎯 **En tu proyecto.** La **edad al ingreso** es claramente **asimétrica a la derecha**: la mayoría tiene entre 18 y 20 años y hay una cola de adultos mayores. Su media es **23,46**, pero la mediana es **20** y la asimetría es **1,99** (fuerte). La **nota del 1.er semestre** es al revés, asimétrica a la **izquierda** (−1,49), porque tiene **554 ceros** que en realidad significan "sin nota". Por eso conviene reportar la **mediana** además de la media. → [IV.2.1](#iv21-descripción-eda)

### I.2.4 Visualización: qué gráfico usar

| Quiero ver… | Tipo de variable | Gráfico | En Python |
|---|---|---|---|
| Distribución de una variable | Numérica | **Histograma**, densidad (KDE) | `sns.histplot(df, x="edad", kde=True)` |
| Resumen y outliers | Numérica | **Boxplot** | `sns.boxplot(df, x="desercion", y="nota")` |
| Frecuencias | Categórica | **Barras** | `sns.countplot(df, x="Target")` |
| Relación entre 2 numéricas | Num. × num. | **Dispersión** (scatter) | `sns.scatterplot(df, x="nota1", y="nota2")` |
| Muchas correlaciones a la vez | Varias numéricas | **Heatmap** de correlación | `sns.heatmap(df.corr(numeric_only=True), annot=True)` |
| Relación entre 2 categóricas | Cat. × cat. | **Tabla de contingencia** + barras apiladas | `pd.crosstab(df.a, df.b, normalize="index")` |
| ¿Es normal? | Numérica | **Gráfico Q-Q** | `stats.probplot(x, plot=plt)` |

**Cómo leer un boxplot**, el gráfico que más se usa en el curso:

![Anatomía de un boxplot](img/boxplot.svg)

**Regla para detectar outliers (regla de Tukey):** un valor es atípico si está bajo $Q1 - 1{,}5 \cdot RIC$ o sobre $Q3 + 1{,}5 \cdot RIC$.

> ⚠️ **Un outlier no se borra porque sí.** Primero hay que preguntarse si es un **error** (una edad de 200, por ejemplo) o un **caso real pero raro** (un estudiante de 60 años). Los errores se corrigen o se eliminan. Los casos reales se **conservan** y se analiza cuánto influyen en los resultados, que es justamente el análisis de robustez de la Sumativa 2.

---

## I.3 Relaciones entre variables

### I.3.1 Correlación (dos variables numéricas)

El **coeficiente de correlación de Pearson (r)** mide la fuerza y la dirección de una relación **lineal**.

![Ejemplos de correlación](img/correlacion.svg)

| Valor de \|r\| | Interpretación habitual |
|---|---|
| 0 – 0,1 | Nula |
| 0,1 – 0,3 | Débil |
| 0,3 – 0,5 | Moderada |
| 0,5 – 0,7 | Fuerte |
| > 0,7 | Muy fuerte |

- **Pearson** supone una relación lineal y es sensible a los outliers.
- **Spearman (ρ)** usa *rangos* (posiciones) en vez de valores. Sirve para relaciones **monótonas** no lineales, para variables ordinales y cuando hay outliers.
- **Punto-biserial.** Es Pearson cuando una de las variables es binaria (0/1). Sirve para correlacionar una variable con `desercion`.

> ⚠️ **Correlación no es causalidad.** Que desertar se asocie con menos asignaturas aprobadas no prueba que reprobar *cause* la deserción: ambas cosas pueden deberse a un tercer factor, como problemas económicos. El README de tu proyecto lo deja claro: *"hablamos de asociación, no de causas"*.

> ⚠️ **Multicolinealidad.** Si dos predictores están muy correlacionados entre sí (por ejemplo `approved 1st sem` y `approved 2nd sem`, con r ≈ 0,9), no conviene meter ambos en un mismo modelo. Se retoma en la Parte III, con el VIF.

### I.3.2 Tablas de contingencia (dos variables categóricas)

Una **crosstab** cuenta cuántos individuos hay en cada combinación de categorías.

| | Desertó | Se tituló | Total |
|---|---|---|---|
| Aranceles al día | … | … | … |
| Aranceles atrasados | … | … | … |

Si los porcentajes de deserción son muy distintos entre las filas, hay **asociación**. La **prueba chi-cuadrado** (ver I.6) dice si esa diferencia es estadísticamente significativa.

> 🎯 **En tu proyecto, ya encontrado en la S1.** El abandono baja mucho a medida que aumentan las asignaturas aprobadas en el 1.er semestre: **88,3 %** entre quienes aprobaron 0–3, **37,0 %** entre quienes aprobaron 4–5 y **11,5 %** entre quienes aprobaron 6 o más. Es una asociación muy fuerte y será clave en los modelos de la S3.

---

## I.4 Probabilidad y distribuciones (lo mínimo necesario)

**Probabilidad** es un número entre 0 y 1 que mide qué tan posible es un evento. Si en tu muestra el 39,1 % desertó, la probabilidad estimada de que un estudiante elegido al azar haya desertado es 0,391.

Una **distribución de probabilidad** describe todos los valores posibles de una variable aleatoria y qué tan probable es cada uno. Las que aparecen en el curso:

| Distribución | Para qué sirve | Parámetros | En numpy |
|---|---|---|---|
| **Normal** (gaussiana, "campana") | Variables continuas simétricas; promedios de muestras grandes | μ (centro), σ (ancho) | `rng.normal(mu, sigma, size)` |
| **t de Student** | Como la normal, pero con colas más pesadas. Se usa cuando σ se estima desde la muestra | gl = n − 1 | `rng.standard_t(df, size)` |
| **Binomial** | Número de "éxitos" en n intentos independientes | n, p | `rng.binomial(n, p, size)` |
| **Bernoulli** | Un solo intento de sí/no (por ejemplo, si **un** estudiante deserta) | p | `rng.binomial(1, p, size)` |
| **Uniforme** | Todos los valores de un rango son igual de probables | a, b | `rng.uniform(a, b, size)` |
| **Poisson** | Conteo de eventos en un intervalo | λ | `rng.poisson(lam, size)` |
| **Exponencial / lognormal / gamma** | Datos positivos y asimétricos (tiempos, ingresos) | varios | `rng.lognormal(...)` |
| **Chi-cuadrado (χ²)** | Pruebas de independencia entre categóricas | gl | — |

### La distribución normal y la regla 68-95-99,7

![Distribución normal y regla empírica](img/normal_68_95.svg)

En una normal:

- ~**68 %** de los datos está a menos de 1 DE de la media.
- ~**95 %** está a menos de 2 DE (exactamente 1,96).
- ~**99,7 %** está a menos de 3 DE.

De aquí sale el famoso **1,96** de los intervalos de confianza al 95 %.

**Puntaje z (estandarizar):** $z = \frac{x - \mu}{\sigma}$. Indica a cuántas desviaciones estándar de la media está un valor. Con z = 2, el valor está 2 DE sobre la media, lo que es bastante inusual.

---

## I.5 Inferencia estadística: de la muestra a la población

La **inferencia** es usar la muestra para concluir algo sobre la población, **cuantificando cuánto te puedes equivocar**.

```mermaid
flowchart LR
    P["<b>POBLACIÓN</b><br/>parámetro desconocido<br/>μ, p, σ"] -- "muestreo aleatorio" --> M["<b>MUESTRA</b><br/>n observaciones"]
    M -- "calcular" --> E["<b>ESTIMADOR</b><br/>x̄, p̂, s"]
    E -- "inferencia<br/>(IC, pruebas de hipótesis)" --> P
```

### I.5.1 Variabilidad muestral y error estándar

Si tomaras **otra** muestra de 3.630 estudiantes, la tasa de deserción no daría exactamente 39,1 %: quizá 38,6 % o 39,8 %. Esa variación natural de un estimador de una muestra a otra se llama **variabilidad muestral**, y la mide el **error estándar (EE)**:

| Estimador | Error estándar |
|---|---|
| Media | $EE(\bar{x}) = \dfrac{s}{\sqrt{n}}$ |
| Proporción | $EE(\hat{p}) = \sqrt{\dfrac{\hat{p}(1-\hat{p})}{n}}$ |

**Lo clave:** el EE **disminuye con √n**. Más datos dan una estimación más precisa, pero para reducir el error a la mitad hay que tener **4 veces** más datos.

> ⚠️ **Desviación estándar ≠ error estándar.** La **DE** mide cuánto varían los **datos** (los estudiantes entre sí) y no disminuye al tener más datos. El **EE** mide cuánto varía el **estimador** (el promedio) y sí disminuye con n.

### I.5.2 El Teorema Central del Límite (TCL)

Es la razón por la que la distribución normal aparece en todas partes:

> **Si tomas muchas muestras de tamaño n y calculas el promedio de cada una, esos promedios siguen aproximadamente una distribución normal, AUNQUE los datos originales no sean normales**, siempre que n sea suficientemente grande (la regla práctica es n ≥ 30).

![Teorema Central del Límite](img/tcl.svg)

Gracias al TCL se pueden usar fórmulas basadas en la normal (IC y pruebas z/t) para medias y proporciones, incluso con datos asimétricos. Esto funciona **siempre que n sea grande**. Con n pequeño y datos muy asimétricos, el TCL no alcanza a actuar, y ahí ayuda el **bootstrap** (Parte II).

---

## I.6 Intervalos de confianza (IC)

### I.6.1 La idea

Una estimación puntual ("39,1 %") **casi seguro no es exactamente** el valor verdadero. Un **IC** entrega un **rango de valores plausibles**:

$$\text{IC} = \text{estimación} \;\pm\; \underbrace{\text{valor crítico} \times \text{error estándar}}_{\text{margen de error}}$$

### I.6.2 Fórmulas

| Caso | Fórmula del IC | Cuándo |
|---|---|---|
| Media, σ **conocida** (raro) | $\bar{x} \pm z_{\alpha/2} \cdot \dfrac{\sigma}{\sqrt{n}}$ | Casi nunca en la práctica |
| **Media, σ desconocida** (lo habitual) | $\bar{x} \pm t_{\alpha/2,\,n-1} \cdot \dfrac{s}{\sqrt{n}}$ | **Siempre que estimes σ con s** |
| **Proporción** | $\hat{p} \pm z_{\alpha/2} \sqrt{\dfrac{\hat{p}(1-\hat{p})}{n}}$ | Si n·p̂ ≥ 10 y n·(1−p̂) ≥ 10 |

**Valores críticos z más usados:** 90 % → 1,645 · **95 % → 1,96** · 99 % → 2,576.

**¿Z o t?** La **t de Student** se parece a la normal pero tiene colas más anchas, lo que agrega un margen extra por la incertidumbre de haber *estimado* σ con s. Con n grande (> 100) t y z son prácticamente iguales. Con n pequeño, t da intervalos más anchos y es lo correcto.

### I.6.3 Ejemplo resuelto con tu proyecto

Tasa de deserción: p̂ = 1.421 / 3.630 = 0,391.

1. $EE = \sqrt{0{,}391 \times 0{,}609 / 3.630} = \sqrt{0{,}0000656} \approx 0{,}0081$
2. Margen al 95 %: $1{,}96 \times 0{,}0081 \approx 0{,}016$
3. **IC 95 % ≈ [0,375 ; 0,407]**, es decir, entre 37,5 % y 40,7 %.

**Cómo redactarlo en el informe:** *"Con un 95 % de confianza, la proporción de abandono entre los estudiantes con desenlace conocido se encuentra entre 37,5 % y 40,7 %."*

> 🎯 **En tu proyecto.** Es exactamente lo que obtuvo tu grupo en la S1: **0,3915 [0,3756; 0,4073]** (método de Wald). En la S2 el bootstrap dio el mismo intervalo. → [IV.2.2](#iv22-estimación-ic-95-)

### I.6.4 Qué significa realmente el "95 %"

![Cobertura de intervalos de confianza](img/ic_cobertura.svg)

- ❌ **Incorrecto:** "Hay 95 % de probabilidad de que μ esté en *este* intervalo". Una vez calculado, el intervalo contiene a μ o no lo contiene.
- ✅ **Correcto:** "Si repitiera el muestreo muchas veces, **el 95 % de los intervalos construidos así contendría el valor verdadero**". La confianza está en el **método**.

### I.6.5 ¿Qué hace más ancho o más angosto un IC?

| Si… | El IC… | Por qué |
|---|---|---|
| ↑ n (más datos) | se **angosta** | El EE baja con √n |
| ↑ variabilidad de los datos (s) | se **ensancha** | Más ruido, menos precisión |
| ↑ nivel de confianza (95 % → 99 %) | se **ensancha** | Para acertar más seguido hay que abarcar más valores |

### I.6.6 Supuestos del IC clásico, que la S2 te pide verificar con bootstrap

1. La muestra es **aleatoria** y las observaciones son **independientes**.
2. La distribución **del estimador** es aproximadamente normal. Esto se cumple si los datos son normales **o** si n es grande (TCL).
3. Para proporciones: n·p̂ ≥ 10 y n·(1−p̂) ≥ 10.

Si los datos son muy asimétricos o tienen outliers, el IC clásico puede ser engañoso. Eso es lo que la Sumativa 2 pide comprobar comparándolo con el **IC bootstrap**.

```python
import numpy as np
from scipy import stats

x = df["Admission grade"].dropna()
n, media, s = len(x), x.mean(), x.std(ddof=1)
ee = s / np.sqrt(n)
ic = stats.t.interval(0.95, df=n-1, loc=media, scale=ee)
print(f"Media = {media:.2f}  IC95% = [{ic[0]:.2f}; {ic[1]:.2f}]")

# Proporción
p_hat, n = 1421/3630, 3630
ee = np.sqrt(p_hat*(1-p_hat)/n)
print(p_hat - 1.96*ee, p_hat + 1.96*ee)
```

---

## I.7 Pruebas de hipótesis

### I.7.1 La lógica, con una analogía judicial

Una prueba de hipótesis funciona como un **juicio**:

| Juicio | Prueba de hipótesis |
|---|---|
| El acusado es **inocente hasta que se pruebe lo contrario** | Se asume que **H₀ es cierta** ("no hay efecto ni diferencia") |
| La fiscalía presenta evidencia | Calculas un **estadístico de prueba** con tus datos |
| ¿La evidencia es tan fuerte que sería muy raro verla si fuera inocente? | ¿El **valor p** es muy pequeño? |
| Culpable "más allá de toda duda razonable" | **Rechazas H₀** si p < α |
| "No culpable" **no significa** "inocente probado" | **No rechazar H₀ no prueba que H₀ sea cierta**: solo faltó evidencia |

### I.7.2 Los pasos

```mermaid
flowchart TD
    A["1 · Plantear hipótesis<br/>H₀: no hay diferencia (μ₁ = μ₂)<br/>H₁: sí hay (μ₁ ≠ μ₂)"] --> B["2 · Elegir α<br/>(habitualmente 0,05)"]
    B --> C["3 · Verificar supuestos<br/>normalidad, independencia,<br/>varianzas iguales…"]
    C --> D["4 · Calcular el estadístico<br/>(t, z, χ²…) y el valor p"]
    D --> E{"5 · ¿p < α?"}
    E -- Sí --> F["Rechazar H₀<br/>'diferencia estadísticamente significativa'"]
    E -- No --> G["No rechazar H₀<br/>'no hay evidencia suficiente'"]
    F --> H["6 · Interpretar en el contexto<br/>y evaluar si la diferencia importa en la práctica"]
    G --> H
```

### I.7.3 El valor p, explicado

![Valor p](img/valor_p.svg)

> **Valor p = la probabilidad de observar un resultado tan extremo como el tuyo, o más, SI H₀ fuera verdadera.**

- p = 0,30 → bajo H₀ tu resultado es bastante común → no hay evidencia contra H₀.
- p = 0,001 → bajo H₀ tu resultado sería rarísimo → probablemente H₀ es falsa.

❌ El valor p **no** es "la probabilidad de que H₀ sea cierta".
❌ Un p pequeño **no** dice que el efecto sea *grande* o *importante*. Con n = 3.630, diferencias minúsculas salen significativas. Por eso conviene reportar también el **tamaño del efecto**, por ejemplo la diferencia de medias con su IC o la *d* de Cohen.

**Unilateral o bilateral.**

- **Bilateral** (H₁: μ ≠ μ₀) se usa cuando no sabes la dirección; el valor p suma las dos colas.
- **Unilateral** (H₁: μ > μ₀) se usa solo si **antes** de ver los datos tenías una razón para esperar una dirección.

### I.7.4 Los dos tipos de error

| | H₀ es verdadera en realidad | H₀ es falsa en realidad |
|---|---|---|
| **Rechazo H₀** | ❌ **Error tipo I** (falso positivo). Probabilidad = α | ✅ Decisión correcta. Probabilidad = **potencia** (1 − β) |
| **No rechazo H₀** | ✅ Decisión correcta | ❌ **Error tipo II** (falso negativo). Probabilidad = β |

Ejemplo: un error tipo I sería concluir que la nota de admisión difiere entre desertores y titulados cuando en realidad no difiere. Un error tipo II sería no detectar una diferencia que sí existe. Bajar α reduce el error tipo I pero aumenta el tipo II. Tener más datos aumenta la potencia.

### I.7.5 ¿Qué prueba uso?

```mermaid
flowchart TD
    Q{"¿Qué quiero comparar?"} --> M1["Una media contra<br/>un valor de referencia"]
    Q --> M2["Medias de<br/>2 grupos independientes"]
    Q --> PR["Proporciones"]
    Q --> CC["2 variables categóricas<br/>¿están asociadas?"]
    Q --> NN["¿Mis datos son normales?"]
    M1 --> T1["<b>t para una muestra</b><br/>stats.ttest_1samp"]
    M2 --> N2{"¿Normalidad o n grande?"}
    N2 -- "Sí" --> TW["<b>t de Welch</b> (no supone varianzas iguales)<br/>stats.ttest_ind(a, b, equal_var=False)"]
    N2 -- "No, n chico y muy asimétrico" --> MW["<b>Mann-Whitney U</b> (no paramétrica)<br/>stats.mannwhitneyu"]
    PR --> PZ["<b>z para proporciones</b><br/>statsmodels proportions_ztest"]
    CC --> CH["<b>Chi-cuadrado de independencia</b><br/>stats.chi2_contingency"]
    NN --> SH["<b>Shapiro-Wilk</b> (n &lt; 5000) · Kolmogorov-Smirnov<br/>· gráfico Q-Q"]
```

| Prueba | H₀ | Supuestos | Python |
|---|---|---|---|
| **t una muestra** | μ = μ₀ | Normalidad o n grande | `stats.ttest_1samp(x, popmean=μ0)` |
| **t dos muestras (Student)** | μ₁ = μ₂ | Normalidad, varianzas iguales | `stats.ttest_ind(a, b)` |
| **t de Welch** ✅ recomendada | μ₁ = μ₂ | Normalidad o n grande (no exige varianzas iguales) | `stats.ttest_ind(a, b, equal_var=False)` |
| **Levene** | σ₁² = σ₂² | — | `stats.levene(a, b)` |
| **Mann-Whitney U** | Las distribuciones son iguales | Ninguna distribución específica | `stats.mannwhitneyu(a, b)` |
| **z de proporciones** | p₁ = p₂ | n·p ≥ 10 | `proportions_ztest([x1,x2],[n1,n2])` |
| **Chi-cuadrado** | Las variables son independientes | Frecuencias esperadas ≥ 5 | `stats.chi2_contingency(pd.crosstab(a,b))` |
| **Shapiro-Wilk** | Los datos son normales | n < 5000 | `stats.shapiro(x)` |

> ⚠️ **Con n grande, Shapiro-Wilk casi siempre rechaza la normalidad**, incluso por desviaciones mínimas. Hay que mirar también el **histograma** y el **Q-Q plot**, y recordar que, por el TCL, con n grande la t funciona bien aunque los datos no sean perfectamente normales.

**Ejemplo de redacción completa:**

> *Se compararon las notas de admisión de desertores (n = …) y titulados (n = …) mediante una prueba t de Welch (α = 0,05), porque las varianzas difieren según la prueba de Levene. H₀: las medias poblacionales son iguales. Se obtuvo t = …, p < 0,001, por lo que se rechaza H₀: los titulados ingresaron con un puntaje promedio significativamente mayor. La diferencia fue de … puntos (IC 95 %: …), lo que en la práctica equivale a ….*

### I.7.6 Tamaño del efecto: ¿cuánto importa la diferencia?

El valor p responde **"¿hay diferencia?"**, pero no **"¿qué tan grande es?"**. Con n grande, diferencias minúsculas salen significativas. Por eso, cada prueba se acompaña de una **medida del tamaño del efecto**:

| Medida | Para qué | Fórmula / idea | Escala de referencia (Cohen, 1988) |
|---|---|---|---|
| **d de Cohen** | Diferencia de 2 medias | (media₁ − media₂) / DE combinada: la diferencia **expresada en desviaciones estándar** | 0,2 pequeño · 0,5 mediano · 0,8 grande |
| **Riesgo relativo (RR)** | Comparar 2 proporciones | p₁ / p₂. Con RR = 3, la proporción del grupo 1 es el triple | 1 = sin diferencia |
| **Odds ratio (OR)** | Comparar 2 proporciones (y en logística) | odds₁ / odds₂ | 1 = sin diferencia |
| **V de Cramér** | Fuerza de la asociación en una tabla de contingencia (χ²) | √(χ² / (n · (k − 1))), entre 0 y 1 | 0,1 débil · 0,3 moderada · 0,5 fuerte (para tablas 2×2) |
| **r / ρ** | Correlación | Ya es una medida de efecto | 0,1 · 0,3 · 0,5 |
| **Probabilidad de superioridad** | 2 grupos, de forma intuitiva | P(un valor al azar del grupo A > uno al azar del grupo B) | 0,5 = ninguna diferencia |

> **RR y OR no son lo mismo.** Con 94,0 % de abandono en un grupo y 30,7 % en el otro: RR = 0,940 / 0,307 = **3,07**, pero OR = (0,94/0,06) / (0,307/0,693) ≈ **35**. Cuando el evento es frecuente, el OR exagera mucho la diferencia respecto del RR. La regresión logística entrega OR, así que hay que redactarlos como "**odds**", no como "probabilidad".

> 🎯 **En tu proyecto.** La diferencia de admisión fue muy significativa (p < 0,001), pero **d = −0,26 (pequeña)**: los puntajes de desertores y titulados se superponen mucho. En cambio, los aranceles tienen RR = 3,07 y V de Cramér = 0,44 (moderada). → [IV.2.3](#iv23-pruebas-de-hipótesis)

---

## I.8 Datos faltantes (base para la Sumativa 3)

| Tipo | Significado | Ejemplo | Consecuencia |
|---|---|---|---|
| **MCAR** (*Missing Completely At Random*) | La falta de un dato no tiene relación con nada | Un formulario se perdió al azar | Eliminar filas reduce n, pero **no sesga** |
| **MAR** (*Missing At Random*) | La falta depende de **otras** variables observadas | Los mayores responden menos la nota; se puede predecir con la edad | Conviene **imputar usando otras variables** (regresión) |
| **MNAR** (*Missing Not At Random*) | La falta depende **del propio valor faltante** | Quien tiene notas bajas no las informa | Es el caso más difícil: **cualquier método puede sesgar** |

**Estrategias de tratamiento:**

| Estrategia | Cómo funciona | Pros | Contras |
|---|---|---|---|
| **Eliminación** (*listwise*) | Se borran las filas incompletas | Simple | Se pierde n; si no es MCAR, sesga |
| **Imputación simple** | Se rellena con la media o la mediana | Fácil, mantiene n | **Reduce artificialmente la varianza** y debilita las correlaciones |
| **Imputación por regresión** | Se predice el faltante con un modelo que usa otras variables | Preserva las relaciones entre variables | Más trabajo; puede subestimar un poco la variabilidad |

> 🎯 **En tu proyecto.** El dataset original **no tiene faltantes**. Siguiendo la regla del apunte, el grupo **eliminó al azar el 12 % de `Admission grade` y de `Curricular units 1st sem (grade)`** con semilla 42. Es un mecanismo **MCAR** a propósito, y quedaron 3.194 valores observados. **Los valores borrados se guardaron**, así que en la S3 se podrá medir el error real de cada método de imputación comparándolo con la verdad.
>
> En la **S2** se verificó con una prueba de permutación que tener el dato faltante **no se asocia** con el abandono (p = 0,64 y 0,46), lo que es coherente con MCAR. También se simuló qué pasaría con otros mecanismos: con **MNAR** (faltan más los puntajes bajos), analizar solo los casos completos **sesga la media de admisión en +1,39 puntos**. → [IV.3.5](#iv35-robustez-qué-conclusiones-resisten)

---

## I.9 El flujo de trabajo completo de un análisis (Unidad 1)

```mermaid
flowchart LR
    A["1 · Cargar datos<br/>pd.read_csv"] --> B["2 · Calidad<br/>tipos, faltantes,<br/>duplicados"]
    B --> C["3 · Limpieza<br/>justificada"]
    C --> D["4 · EDA univariado<br/>medidas + gráficos"]
    D --> E["5 · EDA bivariado<br/>correlaciones,<br/>crosstabs"]
    E --> F["6 · Estimación<br/>puntual + IC 95%"]
    F --> G["7 · Pruebas de<br/>hipótesis"]
    G --> H["8 · Interpretar en<br/>contexto + próximos pasos"]
```

**Errores que más castigan las rúbricas:**

1. Mostrar números **sin interpretarlos en el contexto** del problema.
2. No justificar por qué se eligió cada prueba ni verificar sus supuestos.
3. Que el notebook **no corra de principio a fin** sin errores.
4. No fijar semillas, lo que vuelve el trabajo no reproducible.
5. Confundir significancia estadística con importancia práctica.

---
# PARTE II · Unidad 2: Simulación y remuestreo (Semana 2, Fase 3)

## II.0 Qué pedía Canvas esta semana

La Fase 3 es la etapa central del ABP. Ya no basta con describir y aplicar inferencia básica: ahora hay que **demostrar con evidencia computacional qué tan estables son tus estimaciones y qué tan sensibles son tus conclusiones** cuando cambian los datos o los supuestos.

**La gran idea de la unidad:** las fórmulas clásicas (IC con t, pruebas t) dependen de **supuestos** como normalidad o n grande. El computador permite **"repetir el experimento" miles de veces** y obtener la incertidumbre directamente, **con menos supuestos**.

```mermaid
flowchart TD
    A["<b>Bloque 1 · Aleatoriedad</b><br/>generadores pseudoaleatorios, semillas, distribuciones"] --> B["<b>Bloque 2 · Por qué funciona</b><br/>Ley de los Grandes Números · parámetros vs estimadores"]
    B --> C["<b>Bloque 3 · Monte Carlo</b><br/>concepto → estimación → convergencia e iteraciones"]
    C --> D["<b>Bloque 4 · Remuestreo</b><br/>bootstrap (percentil, BCa) · permutación · jackknife"]
    D --> E["<b>Bloque 5 · Avanzado</b><br/>datos sintéticos · análisis de sensibilidad"]
    E --> S2["<b>Sumativa 2</b>"]
```

**Recursos de la semana.** Los archivos están en `Semana 2 - Fase 3/`, las versiones notebook en `Repo profesor - MCDI501-202683/01-apuntes/Semana02/` y las diapositivas de la sesión 2 en [Semana02_MCDI501.pdf](<Repo profesor - MCDI501-202683/02-diapositivas/Semana02_MCDI501.pdf>).

| # | Recurso | Para qué te sirve | Archivo |
|---|---|---|---|
| 1 | Video: bienvenida a la Unidad 2 | Pasar de la inferencia clásica a los métodos computacionales | (Canvas) |
| 2 | Apunte: generadores de números aleatorios (NumPy Random, semillas, distribuciones) | Reproducibilidad, PRNG, muestrear distribuciones | [f3_s02_apunte_aleatorio.pdf](<Semana 2 - Fase 3/f3_s02_apunte_aleatorio.pdf>) |
| 3 | Tutorial: primera simulación (lanzamiento de dados) | Qué significa "simular" | [f3_s2_Tutorial_01_Primera_Simulacion.ipynb](<Semana 2 - Fase 3/f3_s2_Tutorial_01_Primera_Simulacion.ipynb>) |
| 4 | Apunte: Ley de los Grandes Números (convergencia, estimadores y parámetros) | Por qué la simulación funciona | [f3_s02_apunte_parámetros.pdf](<Semana 2 - Fase 3/f3_s02_apunte_parámetros.pdf>) |
| 5 | Apunte: introducción a Monte Carlo (definición, origen, aplicaciones) | La lógica muestrear → transformar → agregar | [f3_s02_apunte_simulacion.pdf](<Semana 2 - Fase 3/f3_s02_apunte_simulacion.pdf>) |
| 6 | Apunte: Monte Carlo para estimar parámetros (integración, propagación de incertidumbre, IC) | Monte Carlo como herramienta de estimación | [f3_s02_apunte_Montecarlo.pdf](<Semana 2 - Fase 3/f3_s02_apunte_Montecarlo.pdf>) |
| 7 | Apunte: convergencia y precisión (iteraciones, errores, visualización) | Cuántas simulaciones bastan | [f3_s02_apunte_convergencia.pdf](<Semana 2 - Fase 3/f3_s02_apunte_convergencia.pdf>) |
| 8 | Apunte: bootstrap para IC (percentil, BCa) | IC sin supuestos fuertes | [f3_s02_apunte_bootstrap.pdf](<Semana 2 - Fase 3/f3_s02_apunte_bootstrap.pdf>) |
| 9 | Tutorial: fundamentos del bootstrap | Implementarlo paso a paso | [f3_s2_Tutorial_03_Fundamentos_Bootstrap.ipynb](<Semana 2 - Fase 3/f3_s2_Tutorial_03_Fundamentos_Bootstrap.ipynb>) |
| 10 | Tutorial: Monte Carlo aplicado a tu proyecto | Plantilla aplicada (EDA → bootstrap → Monte Carlo) | [f3_s2_Tutorial_02_MonteCarlo_Proyecto.ipynb](<Semana 2 - Fase 3/f3_s2_Tutorial_02_MonteCarlo_Proyecto.ipynb>) |
| 11 | Apunte: datos sintéticos (métodos, validación, implementación) | Generar datos artificiales con criterio | [f3_s02_apunte_Sinteticos.pdf](<Semana 2 - Fase 3/f3_s02_apunte_Sinteticos.pdf>) |
| 12 | Tutorial: análisis de sensibilidad | Qué entradas mueven más el resultado | [f3_s2_Tutorial_04_Analisis_Sensibilidad.ipynb](<Semana 2 - Fase 3/f3_s2_Tutorial_04_Analisis_Sensibilidad.ipynb>) |
| ⭐ | **Ejemplo resuelto de la Sumativa 2 del profesor** (dataset *Give Me Some Credit*) | **Modelo a seguir para tu entrega** | [Sumativa02-ejemplo (PDF)](<Repo profesor - MCDI501-202683/03-evaluaciones/Sumativa-2-validacion-simulacion-remuestreo/Sumativa02-ejemplo_MCDI501_Give-me-some-credit.pdf>) · [notebook](<Repo profesor - MCDI501-202683/03-evaluaciones/Sumativa-2-validacion-simulacion-remuestreo/Sumativa2_GiveMeSomeCredit_Codigo.ipynb>) |

---

## II.1 Aleatoriedad en el computador: generadores y semillas

Un computador es determinista y no puede generar azar "real". Lo que usa es un **generador de números pseudoaleatorios (PRNG)**: un algoritmo que, a partir de un número inicial llamado **semilla (seed)**, produce una secuencia que *parece* aleatoria.

- **La misma semilla produce siempre la misma secuencia**, y por lo tanto resultados **reproducibles**. La rúbrica lo exige: *"todo el código debe ser reproducible"*.
- Sin fijar la semilla, cada ejecución da resultados distintos, lo que hace imposible auditar el trabajo.

```python
import numpy as np

rng = np.random.default_rng(42)       # ✅ forma moderna recomendada
rng.normal(loc=0, scale=1, size=5)    # 5 valores de una normal estándar
rng.integers(1, 7, size=10)           # 10 lanzamientos de dado (1 a 6)
rng.binomial(n=1, p=0.391, size=10)   # 10 estudiantes: ¿desertan? (0/1)
rng.choice(datos, size=len(datos), replace=True)  # remuestra bootstrap

# ❌ Forma antigua (aún se ve en tutoriales): np.random.seed(42); np.random.normal(...)
```

> 💡 **Buenas prácticas.** Crea **un solo** `rng` al inicio del notebook y documenta la semilla en el informe (por ejemplo, "todas las simulaciones usan semilla 42").

---

## II.2 ¿Qué es "simular"?

**Simular** es imitar un proceso aleatorio en el computador muchas veces para observar su comportamiento.

**El ejemplo del dado** (Tutorial 01):

```python
rng = np.random.default_rng(42)
lanzamientos = rng.integers(1, 7, size=10_000)
frecuencias = np.bincount(lanzamientos)[1:] / len(lanzamientos)
print(frecuencias)          # ≈ [0.167 0.167 0.167 0.167 0.167 0.167]
print(lanzamientos.mean())  # ≈ 3.5
```

Con pocos lanzamientos las frecuencias varían mucho. Con muchos, **se estabilizan** cerca de 1/6 ≈ 0,167. Ese fenómeno tiene nombre: es la Ley de los Grandes Números.

---

## II.3 La Ley de los Grandes Números (LGN)

> **Si repites un experimento aleatorio muchas veces, de forma independiente, el promedio de los resultados se acerca cada vez más al valor esperado verdadero.**

$$\bar{X}_n = \frac{1}{n}\sum_{i=1}^{n} X_i \;\xrightarrow{\;n \to \infty\;}\; \mu$$

![Ley de los Grandes Números con un dado](img/lgn_dado.svg)

**Cómo leer el gráfico:** con 10 lanzamientos el promedio puede ser 4,1 o 2,6. Con 10.000 lanzamientos, las tres simulaciones quedan pegadas a 3,5 (el valor esperado de un dado es (1+2+3+4+5+6)/6 = 3,5).

**Por qué es importante en el curso:**

1. **Justifica el muestreo.** Una muestra grande da estimadores cercanos a los parámetros.
2. **Justifica Monte Carlo.** El promedio de 10.000 simulaciones se acerca al valor verdadero de lo que estás simulando.
3. **Justifica el bootstrap.** Con muchas remuestras, la distribución bootstrap se estabiliza.

**La LGN dice que el promedio converge, pero no a qué velocidad.** La velocidad la da el error estándar, que baja como $1/\sqrt{n}$.

> 🎯 **"Evaluar convergencia" (rúbrica de la S2) es mostrar la LGN en tu simulación.** Se grafica el estimador acumulado (el promedio de las primeras k iteraciones) contra k y se muestra que se estabiliza.

**Parámetros y estimadores** (repaso del apunte 4):

| | Parámetro | Estimador |
|---|---|---|
| ¿De dónde sale? | Población | Muestra |
| ¿Es fijo? | Sí, es un valor único, pero desconocido | No, cambia con cada muestra (es una variable aleatoria) |
| Ejemplos | μ, p, σ, ρ | x̄, p̂, s, r |
| Propiedades deseables | — | **Insesgado** (en promedio acierta), **consistente** (converge al parámetro cuando n crece, que es la LGN), **eficiente** (poca varianza) |

---

## II.4 Método Monte Carlo

### II.4.1 Qué es

> **Monte Carlo = estimar una cantidad difícil o imposible de calcular con fórmulas, simulando muchas veces con números aleatorios y resumiendo los resultados.**

El nombre viene del casino de Monte Carlo, en Mónaco. Lo desarrollaron Stanislaw Ulam y John von Neumann en la década de 1940, en el Proyecto Manhattan, para resolver problemas de física nuclear demasiado complejos de resolver a mano.

### II.4.2 La receta en 3 pasos

```mermaid
flowchart LR
    A["<b>1 · MUESTREAR</b><br/>Generar valores aleatorios<br/>de distribuciones con<br/>parámetros conocidos<br/>o estimados"] --> B["<b>2 · TRANSFORMAR</b><br/>Pasar cada valor por<br/>el modelo / regla de negocio<br/>→ un resultado por iteración"]
    B --> C["<b>3 · AGREGAR</b><br/>Resumir los N resultados:<br/>media, percentiles,<br/>P(evento), histograma"]
    C -. "repetir N = 10.000 veces" .-> A
```

**El ejemplo clásico es estimar π.** Se lanzan puntos al azar en un cuadrado de lado 1. La fracción que cae dentro del cuarto de círculo se aproxima a π/4, porque es la razón entre el área del cuarto de círculo y el área del cuadrado.

![Estimar π con Monte Carlo](img/montecarlo_pi.svg)

```python
rng = np.random.default_rng(42)
N = 100_000
x, y = rng.random(N), rng.random(N)
pi_est = 4 * np.mean(x**2 + y**2 <= 1)   # ≈ 3.14
```

### II.4.3 Para qué se usa

| Uso | Ejemplo |
|---|---|
| **Explorar escenarios** ("¿qué pasaría si…?") | ¿Cuántos estudiantes desertarán en una cohorte de 500 si la tasa es 39,1 %? |
| **Estimar probabilidades** | P(más de 220 desertores en la cohorte) |
| **Propagar incertidumbre** | La tasa misma es incierta (tiene un IC). ¿Cómo afecta eso al resultado final? |
| **Integración numérica** | Calcular un área o un valor esperado sin resolver una integral |
| **Estudiar estimadores (datos sintéticos)** | ¿El IC t cubre realmente el 95 % de las veces cuando los datos son asimétricos? |

### II.4.4 Ventajas y limitaciones

| ✅ Ventajas | ⚠️ Limitaciones |
|---|---|
| Resuelve problemas sin fórmula cerrada | **"Basura entra, basura sale"**: el resultado es tan bueno como los supuestos (distribuciones y parámetros) |
| Es intuitivo y fácil de programar | Converge lento (error ∝ 1/√N) |
| Entrega toda la distribución del resultado, no solo un número | Puede costar mucho cómputo |
| Permite propagar varias fuentes de incertidumbre | Ignora dependencias entre variables si no se modelan explícitamente |

### II.4.5 ¿Cuántas iteraciones? Convergencia y error de Monte Carlo

El resultado de Monte Carlo también tiene **error**, porque viene de una simulación finita:

$$\text{Error estándar Monte Carlo} \approx \frac{\sigma_{\text{resultado}}}{\sqrt{N}}$$

![Error de Monte Carlo según N](img/error_montecarlo.svg)

| N | Error para una proporción ≈ 0,39 | Comentario |
|---|---|---|
| 100 | ±4,9 puntos porcentuales | Muy impreciso |
| 1.000 | ±1,5 pp | Aceptable para explorar |
| **10.000** | **±0,5 pp** | **Mínimo exigido en la S2** |
| 100.000 | ±0,15 pp | Muy preciso |

**Cómo justificar N en el informe** (lo pide el apunte 7):

1. Fija una **precisión deseada** ε, por ejemplo ±0,5 pp.
2. Despeja $N \geq \left(\dfrac{z \cdot \sigma}{\varepsilon}\right)^2$.
3. Muestra el **gráfico de convergencia** (estimador acumulado vs. iteración), que debe quedar plano al final.
4. Reporta el **error estándar de Monte Carlo** junto con el resultado.

```python
# Gráfico de convergencia
acumulado = np.cumsum(resultados) / np.arange(1, N + 1)
plt.plot(acumulado); plt.axhline(resultados.mean(), ls="--", c="r")
plt.xscale("log"); plt.xlabel("Iteración"); plt.ylabel("Estimación acumulada")

ee_mc = resultados.std(ddof=1) / np.sqrt(N)   # error estándar de Monte Carlo
```

### II.4.6 Ejemplo completo aplicado a tu proyecto

**Pregunta de decisión:** *Si ingresa una cohorte de 500 estudiantes, ¿cuántos desertarán? ¿Cuántos cupos de tutoría hay que planificar para cubrir el escenario pesimista?*

Se usan **solo parámetros de la S1**, como exige la rúbrica: p̂ = 0,391 con su IC 95 % [0,375 ; 0,407].

```python
rng = np.random.default_rng(42)
N, cohorte = 10_000, 500
p_hat, ee_p = 0.391, 0.0081               # de la Sumativa 1

# Versión 1: tasa fija
desertores = rng.binomial(cohorte, p_hat, size=N)

# Versión 2 (mejor): también se propaga la incertidumbre de la tasa
p_sim = rng.normal(p_hat, ee_p, size=N)   # la tasa varía dentro de su IC
desertores2 = rng.binomial(cohorte, np.clip(p_sim, 0, 1))

print("Media:", desertores2.mean())                         # ≈ 196
print("P5–P95:", np.percentile(desertores2, [5, 95]))        # rango de escenarios
print("P(>210 desertores):", (desertores2 > 210).mean())     # riesgo
```

**Cómo interpretarlo:** *"En promedio desertarían unos 196 de 500 estudiantes. En el 95 % de los escenarios simulados el número no supera X, por lo que planificar X cupos de tutoría cubre el escenario pesimista."*

> 🎯 **Lo que hizo tu grupo en la S2:** una cohorte de **400** estudiantes, **20.000** iteraciones y **dos modelos** (uno por aranceles y otro por tramos de aprobadas). El resultado: 95 % de las cohortes entre **34 % y 44 %** y P(≥ 45 %) ≈ 1,5 %. → [IV.3.4](#iv34-monte-carlo-qué-tasas-de-abandono-puede-tener-una-cohorte)

**Otra idea más rica para tu proyecto:** simular la deserción **por tramo de asignaturas aprobadas** (88,3 %, 37,0 % y 11,5 %), con la composición de la cohorte como entrada. Después se pregunta: *"Si una intervención lograra mover a un 10 % de los estudiantes del tramo 0–3 al tramo 4–5, ¿cuánto bajaría la deserción total?"*. Esto conecta la simulación con una **decisión** y además sirve como **análisis de sensibilidad**.

---

## II.5 Bootstrap

### II.5.1 El problema que resuelve

Tienes **una sola muestra**. Para saber cuánto variaría tu estimador (la media, una correlación, una mediana…), lo ideal sería tomar muchas muestras nuevas de la población, pero eso es imposible.

> 💡 **La idea genial de Bradley Efron (1979):** usar **tu muestra como si fuera la población** y sacar muestras de ella **con reemplazo**. A eso se le llama "levantarse tirando de los cordones de las botas" (*pull oneself up by one's bootstraps*).

### II.5.2 El algoritmo

```mermaid
flowchart TD
    A["Muestra original<br/>n datos · estadístico θ̂"] --> B["Remuestra 1<br/>n datos CON reemplazo"]
    A --> C["Remuestra 2"]
    A --> D["…"]
    A --> E["Remuestra B = 10.000"]
    B --> B1["θ̂*₁"]
    C --> C1["θ̂*₂"]
    D --> D1["…"]
    E --> E1["θ̂*_B"]
    B1 & C1 & D1 & E1 --> F["<b>Distribución bootstrap</b><br/>10.000 valores de θ̂*"]
    F --> G["Error estándar = DE de los θ̂*"]
    F --> H["IC 95% = percentiles 2,5 y 97,5"]
```

**"Con reemplazo"** quiere decir que, después de elegir un dato, se vuelve a dejar disponible. Por eso un estudiante puede salir 2 o 3 veces en una remuestra y otro no salir. En promedio, cada remuestra contiene un ~63 % de los datos originales distintos.

**Ejemplo pequeño.** Datos: [4, 7, 5, 9, 6], con media 6,2.

| Remuestra | Media |
|---|---|
| [7, 7, 4, 6, 9] | 6,6 |
| [5, 4, 4, 9, 6] | 5,6 |
| [9, 6, 5, 9, 7] | 7,2 |
| … (10.000 veces) | … |

![Distribución bootstrap](img/bootstrap.svg)

### II.5.3 Los tipos de IC bootstrap

| Método | Cómo se calcula | Cuándo usarlo |
|---|---|---|
| **Normal** | θ̂ ± 1,96 × (DE de la distribución bootstrap) | Si la distribución bootstrap es simétrica y con forma de campana |
| **Percentil** | [percentil 2,5 ; percentil 97,5] de los θ̂* | Es el más intuitivo. Funciona bien si la distribución bootstrap es aproximadamente simétrica y sin sesgo |
| **BCa** (*Bias-Corrected and accelerated*) | Ajusta los percentiles por **sesgo** (la mediana de θ̂* no coincide con θ̂) y por **aceleración** (el EE cambia según el valor del parámetro, lo que se calcula con jackknife) | ✅ **El más preciso en general**, sobre todo con **asimetría** (edad), correlaciones y muestras pequeñas |

```python
from scipy import stats
rng = np.random.default_rng(42)
x = df["Age at enrollment"].to_numpy()

# --- A mano (percentil), para entender ---
boot = np.array([rng.choice(x, size=len(x), replace=True).mean() for _ in range(10_000)])
ic_perc = np.percentile(boot, [2.5, 97.5])

# --- Con scipy (percentil y BCa) ---
for metodo in ["percentile", "BCa"]:
    r = stats.bootstrap((x,), np.mean, n_resamples=10_000, confidence_level=0.95,
                        method=metodo, random_state=42)   # en scipy ≥1.15 el argumento es rng=
    print(metodo, r.confidence_interval)

plt.hist(boot, bins=50); plt.axvline(x.mean(), c="g")
for v in ic_perc: plt.axvline(v, c="r", ls="--")
```

### II.5.4 Cómo comparar el IC clásico con el bootstrap (lo que pide la S2)

| Lo que observas | Cómo interpretarlo |
|---|---|
| Clásico ≈ percentil ≈ BCa | El IC clásico de la S1 es **confiable**: sus supuestos se cumplen razonablemente, o n es tan grande que el TCL lo compensa |
| BCa desplazado o asimétrico respecto al clásico | La distribución del estimador es **asimétrica** o tiene sesgo. El clásico (simétrico) se equivoca en una cola. **Conviene preferir BCa** |
| Bootstrap mucho más ancho | Hay **más incertidumbre** de la que suponía la fórmula, por ejemplo por outliers |

> 🎯 **En tu proyecto (resultado real de la S2).** Para los 6 parámetros validados, el IC clásico, el percentil y el BCa **coincidieron** (desplazamiento máximo de 0,08 EE), **incluso para la edad**, que es muy asimétrica. La razón es el TCL: la asimetría de la **media** es γ/√n = 1,99/√3.630 ≈ 0,03. Las diferencias aparecieron en otros lugares: la **mediana** de la edad tuvo un IC "degenerado" [20; 20], y en la correlación 0,91 el IC de Fisher fue un 37 % más angosto que el bootstrap. → [IV.3.1](#iv31-bootstrap-eran-correctos-los-ic-de-la-s1)

### II.5.5 Bootstrap para correlaciones

Se remuestrean **pares** (filas completas), no cada variable por separado, para no romper la relación entre ellas:

```python
def corr(x, y):
    return np.corrcoef(x, y)[0, 1]

r = stats.bootstrap((df.x.values, df.y.values), corr, paired=True, vectorized=False,
                    n_resamples=10_000, method="BCa", random_state=42)
print(r.confidence_interval)
```

| Resultado | Interpretación |
|---|---|
| El IC 95 % **no incluye 0** y es angosto | Correlación **robusta / estable** |
| El IC 95 % **incluye 0** | Correlación **inestable**: no se puede afirmar que exista |
| El IC es muy ancho | Alta variabilidad: depende mucho de qué datos entren en la muestra |

### II.5.6 Errores comunes con bootstrap

- ❌ Creer que el bootstrap "crea datos nuevos" o que aumenta n. Solo **reutiliza** los datos que ya tienes.
- ❌ Usarlo con muestras muy pequeñas (n < 15–20) esperando milagros: no hay información que rescatar.
- ❌ Usarlo para estadísticos extremos, como el máximo o el mínimo, donde falla.
- ❌ Remuestrear variables por separado cuando importa la relación entre ellas.

---

## II.6 Test de permutación

### II.6.1 La idea

Sirve para responder: **¿la diferencia entre dos grupos es real o podría ser pura casualidad?**

> Si H₀ fuera cierta (no hay diferencia entre desertores y titulados), entonces **la etiqueta "desertó/tituló" sería irrelevante**. Mezclarla al azar no debería cambiar nada.

```mermaid
flowchart TD
    A["Datos reales<br/>diferencia observada D_obs<br/>(ej: media titulados − media desertores)"] --> B["Mezclar las etiquetas<br/>de grupo al azar"]
    B --> C["Calcular la diferencia<br/>con etiquetas mezcladas D*"]
    C --> D{"¿10.000<br/>permutaciones?"}
    D -- No --> B
    D -- Sí --> E["Distribución nula<br/>de D* (qué diferencias da el puro azar)"]
    E --> F["<b>valor p</b> = proporción de D* tan o más<br/>extremos que D_obs"]
```

![Test de permutación](img/permutacion.svg)

### II.6.2 Código

```python
a = df.loc[df.desercion == 1, "Admission grade"].dropna().to_numpy()
b = df.loc[df.desercion == 0, "Admission grade"].dropna().to_numpy()

def dif_medias(x, y):
    return np.mean(x) - np.mean(y)

res = stats.permutation_test((a, b), dif_medias, permutation_type="independent",
                             n_resamples=10_000, alternative="two-sided", random_state=42)
print("D_obs =", res.statistic, " p_perm =", res.pvalue)
print("p paramétrico (Welch) =", stats.ttest_ind(a, b, equal_var=False).pvalue)
```

> ⚠️ Con 10.000 permutaciones, el valor p más pequeño que se puede obtener es ≈ 1/10.001 ≈ 0,0001. Si ninguna permutación iguala a D_obs, se reporta **"p < 0,0001"**, no "p = 0".

### II.6.3 Comparación con la prueba paramétrica

| | Prueba t (paramétrica) | Test de permutación |
|---|---|---|
| Supuestos | Normalidad o n grande; independencia | Solo **intercambiabilidad** bajo H₀ |
| Valor p | Sale de una fórmula (distribución t) | Sale de la **distribución empírica** |
| Con n grande y datos razonables | Ambas coinciden | Ambas coinciden |
| Con n chico o datos raros | Puede equivocarse | **Más confiable** |

> 🎯 **En la S2:** si ambos valores p llevan a la **misma decisión**, la conclusión de la S1 es **robusta** respecto al supuesto de normalidad. Si discrepan, hay que preferir la permutación y explicar por qué. **Tu grupo:** en 10.000 permutaciones el |t| máximo fue 4,51 (el real es 7,10) y el χ² máximo fue 15,4 (el real es 707), así que las dos pruebas de la S1 se confirmaron con p < 0,0001. → [IV.3.2](#iv32-permutación-eran-correctas-las-pruebas-de-la-s1)

---

## II.7 Jackknife

**Idea:** recalcular el estimador **n veces, quitando una observación cada vez** (*leave-one-out*).

```python
n = len(x)
jack = np.array([np.mean(np.delete(x, i)) for i in range(n)])
ee_jack = np.sqrt((n - 1) / n * np.sum((jack - jack.mean())**2))
influencia = (n - 1) * (jack.mean() - jack)     # cuánto mueve cada punto al estimador
top = np.argsort(np.abs(influencia))[-10:]      # las 10 observaciones más influyentes
```

| Para qué sirve | Detalle |
|---|---|
| Estimar el **error estándar** y el **sesgo** | Es una alternativa al bootstrap, determinista (no usa azar) |
| **Detectar observaciones influyentes** ✅ | Si al quitar un solo estudiante el resultado cambia mucho, ese estudiante es influyente. **Lo pide la S2 en el análisis de robustez y en el reporte para la S3** |
| Calcular la "aceleración" del BCa | scipy lo hace internamente |

| Bootstrap | Jackknife |
|---|---|
| Remuestras aleatorias con reemplazo (B = 10.000) | n recálculos sistemáticos (sin azar) |
| Da IC completos (percentil, BCa) | Sobre todo EE, sesgo e influencia |
| Funciona para casi cualquier estadístico | Falla con estadísticos "no suaves", como la mediana |

---

## II.8 Datos sintéticos

**Datos sintéticos** son datos artificiales generados por computador para **imitar** las propiedades estadísticas de los datos reales.

| ¿Para qué? | Ejemplo |
|---|---|
| **Estudiar estimadores o métodos** (ID 2.2) | Generar 1.000 datasets desde una distribución conocida y comprobar si el IC t cubre μ el 95 % de las veces |
| Probar código y pipelines | Datos falsos con la misma estructura |
| **Privacidad** | Compartir datos "parecidos" sin exponer a personas reales |
| **Balancear clases** | Generar más ejemplos de la clase minoritaria (como hace SMOTE) |
| Escenarios hipotéticos | "¿Qué pasaría si la distribución de edades fuera otra?" |

**Métodos, de menor a mayor complejidad:**

1. **Paramétrico:** ajustar una distribución (normal, lognormal…) con los parámetros de la S1 y generar valores desde ella.
2. **Multivariado:** normal multivariada con la **matriz de covarianzas** real, para preservar las correlaciones.
3. **Basado en modelos:** generar `y` a partir de `X` usando un modelo ajustado.
4. Métodos avanzados como cópulas, SMOTE o GANs, que no son foco del curso.

**Validación:** un buen dataset sintético es **fiel** (mismas medias, varianzas, correlaciones y forma) y **útil** (un modelo entrenado con él se comporta parecido a uno entrenado con los datos reales). Para comprobarlo se comparan histogramas, descriptivos y matrices de correlación, y se puede usar la prueba de Kolmogorov-Smirnov (`stats.ks_2samp`).

> ⚠️ **Datos sintéticos ≠ bootstrap.** El bootstrap **remuestrea** los datos reales. Los sintéticos **generan valores nuevos** desde un modelo, por lo que heredan todos los supuestos de ese modelo.

**Ejemplo de ID 2.2 para tu proyecto:**

```python
# ¿El IC t de la S1 cubre realmente el 95% si la edad es tan asimétrica?
rng = np.random.default_rng(42)
edad = df["Age at enrollment"].to_numpy()
mu_real = edad.mean()                       # se trata la muestra como "población"
cubre = 0
for _ in range(5_000):
    m = rng.choice(edad, size=50, replace=True)   # muestras chicas, n = 50
    lo, hi = stats.t.interval(0.95, 49, m.mean(), stats.sem(m))
    cubre += lo <= mu_real <= hi
print("Cobertura real del IC t:", cubre / 5_000)   # si da << 0,95 → el IC t falla con n chico
```

---

## II.9 Análisis de sensibilidad y robustez

### II.9.1 Sensibilidad

> **¿Cuánto cambia mi resultado si cambio una entrada o un supuesto?**

```mermaid
flowchart LR
    I1["Entrada 1: tasa de deserción"] --> M["Modelo /<br/>simulación"]
    I2["Entrada 2: tamaño de cohorte"] --> M
    I3["Entrada 3: distribución supuesta"] --> M
    M --> R["Resultado<br/>(ej: n.º de desertores)"]
    R --> Q{"¿Qué entrada<br/>lo mueve más?"}
```

| Tipo | Cómo se hace | Visualización |
|---|---|---|
| **Local / OAT** (*one-at-a-time*) | Variar **una** entrada (por ejemplo ±10 % o entre los extremos de su IC) dejando las demás fijas | **Gráfico tornado** (barras horizontales ordenadas por impacto) |
| **Por escenarios** | Comparar un escenario optimista, uno base y uno pesimista | Tabla o barras |
| **Global** | Variar **todas** las entradas a la vez, aleatoriamente (Monte Carlo) | Correlación entrada-salida, índices de Sobol |

### II.9.2 Robustez (lo que pide la S2)

Consiste en evaluar si las **conclusiones de la S1 se mantienen** cuando:

1. **Se quitan outliers** o se recortan los extremos (por ejemplo winsorizando al 1 %–99 %).
2. **Se cambia el supuesto de distribución**: normal frente a lognormal, o t frente a Mann-Whitney.
3. **Se quita cada observación** (jackknife) o se remuestrea (bootstrap).
4. **Se usa un estimador robusto**: mediana o media recortada (`stats.trim_mean(x, 0.1)`) en vez de la media.

| Resultado | Clasificación |
|---|---|
| La conclusión se mantiene en todas las variantes | ✅ **Robusto**: se puede afirmar con confianza |
| La magnitud cambia pero la dirección no | ⚠️ **Moderadamente robusto**: hay que reportarlo con matices |
| La conclusión cambia (significativo ↔ no significativo) | ❌ **Sensible**: requiere cautela y no debe ser base de decisiones fuertes |

> 🎯 **En tu proyecto.** Tu grupo usó exactamente estos tres veredictos ("Robusto", "Con matices" y "Cautela") en la tabla de síntesis de la S2. Por ejemplo, la proporción de abandono resultó **robusta**, la edad media quedó **con matices** (sin los 389 estudiantes de 35+ baja a 21,21) y la nota media del 1.er semestre quedó en **cautela** (los ceros cambian la media de 10,61 a 12,83). → [IV.3.6](#iv36-síntesis-qué-es-confiable)

---

## II.10 Resumen de la Unidad 2: ¿qué método uso?

| Método | ¿De dónde salen los datos? | ¿Supone una distribución? | Pregunta que responde | En la S2 |
|---|---|---|---|---|
| **Monte Carlo** | Distribuciones **teóricas** con parámetros estimados | Sí | "¿Qué escenarios pueden ocurrir?" | Simulación con parámetros de la S1 (24 pts) |
| **Bootstrap** | **Tus datos**, remuestreados **con** reemplazo | No | "¿Cuánta incertidumbre tiene mi estimador?" | Validar IC (18 pts) + correlaciones (6 pts) |
| **Permutación** | **Tus datos**, con las **etiquetas mezcladas** | No | "¿Esta diferencia podría ser azar?" | Validar pruebas de hipótesis (15 pts) |
| **Jackknife** | **Tus datos**, quitando **1 a la vez** | No | "¿Qué observaciones influyen más?" | Robustez (15 pts) |
| **Datos sintéticos** | **Generados** desde un modelo | Sí | "¿Cómo se comporta mi método o modelo?" | ID 2.2 |
| **Sensibilidad** | Variar las entradas del modelo | — | "¿Qué supuesto pesa más?" | ID 2.3 |

```mermaid
flowchart TD
    Q{"¿Qué necesito?"} --> A["Escenarios futuros /<br/>propagar incertidumbre"] --> MC["Monte Carlo"]
    Q --> B["IC de un estimador<br/>sin supuesto de normalidad"] --> BS["Bootstrap (BCa)"]
    Q --> C["¿Diferencia real entre grupos?"] --> PT["Test de permutación"]
    Q --> D["¿Algún dato manda demasiado?"] --> JK["Jackknife"]
    Q --> E["¿Mi conclusión depende<br/>de un supuesto?"] --> SA["Sensibilidad / robustez"]
```

**Las cuatro técnicas comparten la misma base: la Ley de los Grandes Números.** Con suficientes repeticiones (10.000), los resultados simulados se estabilizan y se acercan a lo que se quiere medir.

---
# PARTE III · Unidad 3: Modelamiento predictivo (Semana 3, Fases 3 y 4)

## III.0 Qué pide Canvas esta semana

Construir y evaluar **modelos predictivos**: **regresión lineal múltiple** (para predecir números) y **regresión logística** (para clasificar en sí/no). Se prueban configuraciones, se interpretan coeficientes y se evalúa el desempeño con métricas. El cierre son la Formativa 2 (ensayo) y la **Sumativa 3 (60 %)**.

**Recursos.** Los archivos están en `Semana 3 - Fase 3-4/`.

| # | Recurso | Para qué te sirve | Archivo |
|---|---|---|---|
| 1 | Video: bienvenida a la Unidad 3 y cierre del proyecto | Productos finales: notebook, informe y video | (Canvas) |
| 2 | Apunte: aprendizaje supervisado | Predicción frente a clasificación, overfitting, flujo de ML | [f3_s03_apunte_Supervisado.pdf](<Semana 3 - Fase 3-4/f3_s03_apunte_Supervisado.pdf>) |
| 3 | Apunte: preparación de datos | Limpieza, faltantes, codificación, escalado, train/test | [f3_s03_apunte_datos-preparacion.pdf](<Semana 3 - Fase 3-4/f3_s03_apunte_datos-preparacion.pdf>) |
| 4 | Apunte: regresión lineal múltiple | Modelo, supuestos, coeficientes, R², multicolinealidad | [f3_s03_apunte_regresión.pdf](<Semana 3 - Fase 3-4/f3_s03_apunte_regresión.pdf>) |
| 5 | Tutorial: statsmodels y sklearn | Dos formas de ajustar modelos | [f3_s3Tutorial_Implementacion_Python.ipynb](<Semana 3 - Fase 3-4/f3_s3Tutorial_Implementacion_Python.ipynb>) |
| 6 | Apunte: diagnóstico de supuestos | Q-Q, homocedasticidad, leverage, distancia de Cook | [f3_s03_apunte_diagnostico.pdf](<Semana 3 - Fase 3-4/f3_s03_apunte_diagnostico.pdf>) |
| 7 | Tutorial: regresión lineal aplicada a tu proyecto | Aplicación guiada | [f3_s03_Tutorial_Regresion_Lineal_Proyecto (1).ipynb](<Semana 3 - Fase 3-4/f3_s03_Tutorial_Regresion_Lineal_Proyecto (1).ipynb>) |
| 8 | Apunte: regresión logística | Sigmoide, odds ratio, supuestos | [f3_s03_apunte_logistica.pdf](<Semana 3 - Fase 3-4/f3_s03_apunte_logistica.pdf>) |
| 9 | Tutorial: regresión logística en Python | `LogisticRegression` y `statsmodels.Logit`, umbral | [f3_s03_tutorial_Implementacion_Regresion_Logistica.ipynb](<Semana 3 - Fase 3-4/f3_s03_tutorial_Implementacion_Regresion_Logistica.ipynb>) |
| 10 | Tutorial: clasificación aplicada a tu dataset | Variable binaria, predicciones, validación | [f3_s3_Tutorial_Clasificacion_Aplicada.ipynb](<Semana 3 - Fase 3-4/f3_s3_Tutorial_Clasificacion_Aplicada.ipynb>) |
| 11 | Tutorial: métricas de evaluación | MAE, RMSE, R², matriz de confusión, F1, ROC/AUC | [f3_s3_Tutorial_Evaluacion_Modelos.ipynb](<Semana 3 - Fase 3-4/f3_s3_Tutorial_Evaluacion_Modelos.ipynb>) |
| 12 | Apunte: selección de variables y comparación de modelos | Forward, backward, stepwise, AIC/BIC, validación cruzada | [f3_s03_apunte_seleccion.pdf](<Semana 3 - Fase 3-4/f3_s03_apunte_seleccion.pdf>) |
| 13 | Template: notebook para la Formativa 2 | Estructura obligatoria del notebook | [f3_s03_template_formativa2.ipynb](<Semana 3 - Fase 3-4/f3_s03_template_formativa2.ipynb>) |
| ⭐ | Plantillas LaTeX y Word de la S3 y la F2 | Estructura del informe final | `Repo profesor - MCDI501-202683/04-plantillas/` |

---

## III.1 Aprendizaje supervisado: la idea general

**Aprendizaje supervisado** significa que el modelo aprende a partir de ejemplos donde **ya se conoce la respuesta** (la "supervisión"): estudiantes de los que ya se sabe si desertaron.

| | **Regresión** | **Clasificación** |
|---|---|---|
| La y es… | Un **número** continuo | Una **categoría** |
| Ejemplo | Predecir la nota del 2.º semestre | Predecir si deserta (sí/no) |
| Modelo del curso | **Regresión lineal múltiple** | **Regresión logística** |
| Métricas | MAE, RMSE, R² | Accuracy, precision, recall, F1, AUC |

```mermaid
flowchart LR
    A["Datos<br/>(X, y)"] --> B["Preparar<br/>faltantes, outliers,<br/>codificar, escalar"]
    B --> C["Dividir<br/>train 70% / test 30%"]
    C --> D["Entrenar el modelo<br/>con TRAIN"]
    D --> E["Predecir sobre TEST<br/>(datos que el modelo<br/>nunca vio)"]
    E --> F["Evaluar con métricas"]
    F --> G{"¿Suficientemente<br/>bueno?"}
    G -- No --> H["Ajustar: variables,<br/>umbral, modelo"] --> D
    G -- Sí --> I["Interpretar y<br/>comunicar"]
```

### Overfitting y underfitting

![Underfitting, buen ajuste y overfitting](img/ajuste.svg)

- **Underfitting** (subajuste): el modelo es **demasiado simple** y falla tanto en train como en test.
- **Overfitting** (sobreajuste): el modelo es **demasiado complejo** y "memoriza" el ruido. Le va **muy bien en train y mal en test**.
- **Por eso se separa train y test.** El desempeño en **test** es el que importa, porque simula datos nuevos. Si train y test tienen métricas muy distintas, hay overfitting.

---

## III.2 Preparación de datos para modelar

| Paso | Qué hacer | Por qué | Código |
|---|---|---|---|
| 1. **Faltantes** | Eliminar, imputar con media/mediana o imputar por regresión (ver [I.8](#i8-datos-faltantes-base-para-la-sumativa-3)) | La mayoría de los modelos no acepta NaN | `SimpleImputer`, `LinearRegression` |
| 2. **Outliers** | Decidir de forma justificada: mantener, recortar (winsorizar) o transformar (log) | Pueden distorsionar los coeficientes | `np.clip`, `np.log1p` |
| 3. **Codificar categóricas** | **One-hot encoding**: una columna 0/1 por categoría, eliminando una para evitar redundancia | Los modelos necesitan números, y "Course = 171" no es una cantidad | `pd.get_dummies(df, drop_first=True)` |
| 4. **Dividir train/test** | 70/30, **estratificado** por y | Evaluar honestamente. Estratificar mantiene el 39 % de desertores en ambos conjuntos | `train_test_split(X, y, test_size=0.3, stratify=y, random_state=42)` |
| 5. **Escalar** | Estandarizar: (x − media)/DE | Pone las variables en escalas comparables, ayuda a los algoritmos y permite comparar coeficientes | `StandardScaler` |

> ⚠️ **Fuga de datos (*data leakage*).** El escalador y el imputador se **ajustan solo con TRAIN** (`fit`) y después se **aplican** a test (`transform`). Si se ajustan con todos los datos, información de test se "filtra" al entrenamiento y las métricas quedan infladas.

```python
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, stratify=y, random_state=42)
sc = StandardScaler().fit(X_train)          # fit SOLO con train
X_train_s, X_test_s = sc.transform(X_train), sc.transform(X_test)
```

### Imputación por regresión (Parte 1 de la S3)

```python
from sklearn.linear_model import LinearRegression

objetivo = "Admission grade"
predictores = ["Previous qualification (grade)", "Curricular units 1st sem (approved)", ...]  # elegir según S1/S2
completos = df.dropna(subset=[objetivo] + predictores)
faltan    = df[df[objetivo].isna()].dropna(subset=predictores)

modelo = LinearRegression().fit(completos[predictores], completos[objetivo])
df.loc[faltan.index, objetivo] = modelo.predict(faltan[predictores])
print("Valores imputados:", len(faltan))
```

> 🎯 **Ventaja de tu proyecto.** Como guardaron los valores reales borrados (MCAR artificial), pueden calcular el **error de imputación real** (MAE o RMSE entre el valor imputado y el verdadero) de cada estrategia. Es una comparación muy sólida para la Parte 1 de la S3.

---

## III.3 Regresión lineal múltiple

### III.3.1 El modelo

$$y = \beta_0 + \beta_1 x_1 + \beta_2 x_2 + \dots + \beta_k x_k + \varepsilon$$

| Símbolo | Significado |
|---|---|
| y | Lo que se predice (numérico) |
| x₁…x_k | Variables predictoras |
| β₀ | **Intercepto**: el valor de y cuando todas las x valen 0 |
| β₁…β_k | **Coeficientes**: cuánto cambia y cuando x_j aumenta en 1, **manteniendo las demás constantes** |
| ε | Error: lo que el modelo no explica |

El modelo busca los β que minimizan la suma de los errores al cuadrado. Este método se llama **mínimos cuadrados ordinarios** (MCO, en inglés OLS).

**Ejemplo de interpretación:** si β(admisión) = 0,02 al predecir la nota del 1.er semestre, *"por cada punto adicional de admisión, la nota del 1.er semestre aumenta en promedio 0,02 puntos, manteniendo constantes las demás variables"*.

### III.3.2 Lectura del resumen de statsmodels

```python
import statsmodels.api as sm
modelo = sm.OLS(y_train, sm.add_constant(X_train)).fit()
print(modelo.summary())
```

| Qué mirar | Qué significa |
|---|---|
| `coef` | El β de cada variable |
| `std err` | Error estándar del β |
| `P>|t|` | Valor p de H₀: β = 0. Si es < 0,05, la variable aporta significativamente |
| `[0.025 0.975]` | IC 95 % del β. Si **no incluye 0**, la variable es significativa |
| `R-squared` (R²) | Proporción de la variabilidad de y explicada por el modelo (0 a 1) |
| `Adj. R-squared` | R² penalizado por cantidad de variables. **Es el que se usa para comparar modelos** |
| `AIC`, `BIC` | Criterios de información: **menor es mejor** (ver III.6) |
| `F-statistic`, `Prob (F)` | ¿El modelo en conjunto explica algo? |

### III.3.3 Supuestos y diagnóstico

| Supuesto | Qué significa | Cómo verificarlo | Si falla |
|---|---|---|---|
| **Linealidad** | La relación entre x e y es recta | Residuos vs. valores ajustados: no debe verse ningún patrón (curva) | Transformar (log, x²) |
| **Independencia** | Los errores no se relacionan entre sí | Durbin-Watson ≈ 2 | Modelos para datos dependientes |
| **Homocedasticidad** | La varianza del error es constante | Residuos vs. ajustados: no debe verse un "embudo". Prueba de Breusch-Pagan | Transformar, usar errores robustos |
| **Normalidad de los residuos** | Los errores son aproximadamente normales | **Gráfico Q-Q** (los puntos sobre la diagonal), Shapiro | Con n grande es poco grave; se puede usar bootstrap |
| **Sin multicolinealidad** | Los predictores no están muy correlacionados entre sí | **VIF** | Eliminar o combinar variables |

**Observaciones influyentes:**

- **Leverage (palanca):** observaciones con valores de x muy inusuales.
- **Distancia de Cook:** cuánto cambiaría el modelo completo si se quitara esa observación. La regla práctica es que es influyente si **D > 4/n**.

```python
infl = modelo.get_influence()
cook = infl.cooks_distance[0]
influyentes = np.where(cook > 4 / len(cook))[0]
```

### III.3.4 Multicolinealidad y VIF

Si dos predictores dicen "casi lo mismo" (por ejemplo, aprobadas en el 1.er y en el 2.º semestre), el modelo no puede separar sus efectos. Los coeficientes se vuelven inestables, pueden cambiar de signo y sus errores estándar se inflan.

El **VIF** (*Variance Inflation Factor*) indica cuánto se infla la varianza de un coeficiente por su correlación con los demás predictores:

| VIF | Interpretación |
|---|---|
| 1 | Sin multicolinealidad |
| 1 – 5 | Aceptable |
| 5 – 10 | Moderada a preocupante |
| > 10 | **Grave**: eliminar o combinar variables |

> 🎯 **En tu proyecto.** Las asignaturas aprobadas del 1.er y del 2.º semestre tienen ρ = **0,91**, validado como robusto en la S2. Si entran las dos al modelo logístico, el VIF va a ser alto. La S2 recomienda usar una sola o aplicar regularización ([III.8.1](#iii81-regularización-qué-hacer-con-predictores-colineales)).

```python
from statsmodels.stats.outliers_influence import variance_inflation_factor
Xc = sm.add_constant(X_train)
vif = pd.Series([variance_inflation_factor(Xc.values, i) for i in range(Xc.shape[1])], index=Xc.columns)
```

---

## III.4 Regresión logística (el modelo central de la S3)

### III.4.1 Por qué no sirve la regresión lineal para sí/no

Si y vale 0 o 1, una recta puede predecir valores como −0,3 o 1,4, que no son probabilidades válidas. La regresión logística resuelve esto pasando la combinación lineal por la **función sigmoide**, que siempre devuelve un valor entre 0 y 1.

![Función sigmoide](img/sigmoide.svg)

$$P(y=1 \mid x) = \frac{1}{1 + e^{-(\beta_0 + \beta_1 x_1 + \dots + \beta_k x_k)}}$$

Para clasificar se usa un **umbral**: si P ≥ 0,5 se predice "deserta". El umbral **se puede ajustar**. Bajarlo a 0,3 detecta más desertores (sube el recall) a costa de más falsas alarmas.

### III.4.2 Odds y odds ratio: cómo interpretar los coeficientes

- **Probabilidad** p = 0,8 → 80 % de que ocurra.
- **Odds ("chances")** = p / (1 − p) = 0,8 / 0,2 = **4**, es decir, "4 a 1".
- La regresión logística es lineal en el **log-odds**: $\ln\left(\frac{p}{1-p}\right) = \beta_0 + \beta_1 x_1 + \dots$
- **Odds ratio (OR) = $e^{\beta}$**: indica **por cuánto se multiplican las odds** cuando x aumenta en 1 unidad, manteniendo constantes las demás variables.

| OR | Interpretación |
|---|---|
| OR = 1 (β = 0) | La variable no cambia las odds |
| OR > 1 (β > 0) | **Aumenta** las chances. Con OR = 1,5, las odds suben un 50 % por unidad |
| OR < 1 (β < 0) | **Disminuye** las chances. Con OR = 0,7, las odds bajan un 30 % por unidad |

**Ejemplo para tu proyecto:** si β(aprobadas 1.er sem.) = −0,45, entonces OR = e^(−0,45) ≈ 0,64. Se redacta así: *"Por cada asignatura adicional aprobada en el primer semestre, las odds de desertar disminuyen en un 36 % (OR = 0,64; IC 95 %: …), manteniendo constantes las demás variables."*

> ⚠️ Si las variables están **estandarizadas**, el OR se refiere a un aumento de **1 desviación estándar**, no de 1 unidad. Hay que indicarlo en la redacción.

> ⚠️ El OR **no es** "probabilidad multiplicada por". Un OR = 2 no significa "el doble de probabilidad" sino "el doble de **odds**".

### III.4.3 Código

```python
import statsmodels.api as sm
from sklearn.linear_model import LogisticRegression

# statsmodels: para INTERPRETAR (p-values, IC)
logit = sm.Logit(y_train, sm.add_constant(X_train_s)).fit()
print(logit.summary())
OR = np.exp(logit.params)
OR_ic = np.exp(logit.conf_int())      # IC 95% de los OR

# sklearn: para PREDECIR
clf = LogisticRegression(max_iter=1000).fit(X_train_s, y_train)
prob = clf.predict_proba(X_test_s)[:, 1]   # P(deserta)
pred = (prob >= 0.5).astype(int)           # clase con umbral 0,5
```

**Supuestos de la regresión logística:** observaciones independientes, **ausencia de multicolinealidad** (VIF), **linealidad entre cada x numérica y el log-odds** (se revisa con la prueba de Box-Tidwell o graficando el log-odds por tramos), ausencia de observaciones extremadamente influyentes y suficientes casos por variable (regla práctica: ≥ 10 eventos por predictor).

---

## III.5 Métricas de evaluación

### III.5.1 Para regresión (y numérica)

| Métrica | Fórmula / idea | Interpretación |
|---|---|---|
| **MAE** | Promedio de \|error\| | Error típico, en las unidades de y. Fácil de explicar |
| **MSE** | Promedio de error² | Castiga mucho los errores grandes |
| **RMSE** | √MSE | Como el MAE pero sensible a errores grandes. En unidades de y |
| **R²** | 1 − (error del modelo / error de predecir siempre la media) | % de la variabilidad explicada (0 a 1) |
| **MAPE** | Promedio de \|error\|/\|y\| × 100 | Error en %. Falla si y ≈ 0 |

### III.5.2 Para clasificación (y binaria)

**Matriz de confusión** (cruza la realidad con la predicción):

![Matriz de confusión](img/matriz_confusion.svg)

| Métrica | Fórmula | Responde a… | Cuándo priorizarla |
|---|---|---|---|
| **Accuracy** (exactitud) | (VP + VN) / total | ¿Qué % acerté en total? | Solo con clases balanceadas. ⚠️ Con un 39 % de desertores, un modelo que dice siempre "no deserta" ya tiene un 61 % de accuracy |
| **Precision** | VP / (VP + FP) | De los que el modelo marcó como desertores, ¿cuántos lo eran? | Cuando las falsas alarmas son caras |
| **Recall / sensibilidad** | VP / (VP + FN) | De los desertores reales, ¿cuántos detecté? | ✅ **Cuando perder un caso es caro**, como no dar tutoría a quien la necesitaba. **Clave en deserción** |
| **Especificidad** | VN / (VN + FP) | De los no desertores, ¿cuántos identifiqué bien? | — |
| **F1-score** | 2 · P · R / (P + R) | Balance entre precision y recall | Cuando ambas importan y las clases están desbalanceadas |

### III.5.3 Curva ROC y AUC

La **curva ROC** muestra el balance entre detectar positivos (recall) y generar falsas alarmas (1 − especificidad) **para todos los umbrales posibles**. El **AUC** (área bajo la curva) resume la curva en un número: es la probabilidad de que el modelo asigne una probabilidad mayor a un desertor elegido al azar que a un no desertor elegido al azar.

![Curva ROC](img/roc.svg)

| AUC | Interpretación habitual |
|---|---|
| 0,5 | Igual que lanzar una moneda |
| 0,6 – 0,7 | Pobre |
| 0,7 – 0,8 | Aceptable |
| 0,8 – 0,9 | Bueno / excelente |
| > 0,9 | Sobresaliente (si es demasiado alto, conviene revisar si hay fuga de datos) |

```python
from sklearn.metrics import confusion_matrix, classification_report, roc_auc_score, RocCurveDisplay, ConfusionMatrixDisplay

print(classification_report(y_test, pred, target_names=["Titulado", "Desertor"]))
ConfusionMatrixDisplay.from_predictions(y_test, pred)
print("AUC:", roc_auc_score(y_test, prob))
RocCurveDisplay.from_predictions(y_test, prob)
```

---

## III.6 Selección de variables y comparación de modelos

| Método | Cómo funciona |
|---|---|
| **Forward** (hacia adelante) | Empieza sin variables y agrega una a la vez la que más mejora el modelo |
| **Backward** (hacia atrás) | Empieza con todas y quita una a la vez la menos útil (la de mayor p, o la que más reduce el AIC al salir) |
| **Stepwise** | Combina ambos: en cada paso puede agregar o quitar |
| **Basado en conocimiento + S1/S2** ✅ | Elegir las variables que la S1 mostró correlacionadas con y **y** que la S2 validó como estables |

**Criterios de información (AIC y BIC):** equilibran **ajuste** con **simplicidad** (parsimonia). **Menor es mejor.** El **BIC** castiga más las variables extra, así que tiende a preferir modelos más simples.

$$AIC = 2k - 2\ln(L) \qquad BIC = k\ln(n) - 2\ln(L)$$

(k = número de parámetros, L = verosimilitud, que mide qué tan bien el modelo explica los datos)

**Validación cruzada (k-fold CV):** se divide train en k partes (por ejemplo 5). Se entrena con 4 y se evalúa con la restante, rotando 5 veces, y se promedia la métrica. Da una estimación del desempeño **más estable** que una sola división.

```python
from sklearn.model_selection import cross_val_score
auc_cv = cross_val_score(LogisticRegression(max_iter=1000), X_train_s, y_train, cv=5, scoring="roc_auc")
print(auc_cv.mean(), auc_cv.std())
```

---

## III.7 Bootstrap del modelo (Parte 2 de la S3, 30 pts)

Es lo mismo que en la S2, pero el estadístico ahora son **los coeficientes del modelo**:

```python
rng = np.random.default_rng(42)
B, coefs = 2_000, []          # la rúbrica no fija un mínimo aquí; 1.000–10.000 es razonable
Xy = pd.concat([X_train_s_df, y_train.reset_index(drop=True)], axis=1)
for _ in range(B):
    idx = rng.integers(0, len(Xy), len(Xy))       # remuestra de filas con reemplazo
    m = sm.Logit(Xy.iloc[idx]["desercion"], sm.add_constant(Xy.iloc[idx].drop(columns="desercion"))).fit(disp=0)
    coefs.append(m.params)
coefs = pd.DataFrame(coefs)
ic_beta = coefs.quantile([0.025, 0.975]).T
ic_OR = np.exp(ic_beta)
```

**Cómo interpretarlo:**

- **Parámetro estable:** el IC bootstrap es angosto, **no cruza 0** (o 1 en el caso del OR) y se parece al IC tradicional de statsmodels.
- **Parámetro inestable:** el IC bootstrap es mucho más ancho que el tradicional, **cruza 0** o el **signo del coeficiente cambia** entre remuestras. Esas variables requieren cautela.

---
## III.8 Temas extra que vas a necesitar en la S3

Estos temas no están desarrollados en los apuntes de Canvas, pero aparecen en las recomendaciones de tu propia S2.

### III.8.1 Regularización: qué hacer con predictores colineales

La **regularización** agrega una "multa" al tamaño de los coeficientes. El modelo prefiere coeficientes pequeños, y eso estabiliza las estimaciones cuando hay variables redundantes.

| Tipo | Multa | Efecto | Cuándo |
|---|---|---|---|
| **Ridge (L2)** | Suma de β² | Encoge todos los coeficientes, sin llevarlos a 0 | Hay colinealidad y se quieren conservar todas las variables |
| **Lasso (L1)** | Suma de \|β\| | Lleva algunos coeficientes **exactamente a 0**, así que **selecciona variables** | Se quiere un modelo simple |
| **Elastic Net** | Mezcla de ambas | Un punto intermedio | — |

```python
from sklearn.linear_model import LogisticRegressionCV
# C = 1/fuerza de la multa; CV elige el mejor C. Requiere variables ESTANDARIZADAS.
lasso = LogisticRegressionCV(penalty="l1", solver="saga", Cs=20, cv=5, scoring="roc_auc", max_iter=5000).fit(X_train_s, y_train)
```

> ⚠️ Los coeficientes regularizados están **sesgados a propósito** y no tienen valores p clásicos. Para interpretar OR con IC, es más simple **quitar una de las variables colineales** y usar `statsmodels.Logit`.

### III.8.2 Desbalance de clases y elección del umbral

Con un 39 % de desertores las clases están **moderadamente desbalanceadas**. El umbral de 0,5 no es obligatorio:

- Si **no detectar a un desertor** (FN) es más grave que dar una tutoría de más (FP), conviene **bajar el umbral** (por ejemplo a 0,35) para subir el recall.
- El umbral se elige **con los datos de train o de validación** (por ejemplo, el que maximiza F1, o el que logra un recall ≥ 80 %), **nunca mirando test**.
- Otra opción es `LogisticRegression(class_weight="balanced")`, que da más peso a la clase minoritaria.

```python
from sklearn.metrics import precision_recall_curve
prec, rec, umbrales = precision_recall_curve(y_train, clf.predict_proba(X_train_s)[:, 1])
f1 = 2 * prec * rec / (prec + rec + 1e-12)
umbral_optimo = umbrales[np.argmax(f1[:-1])]
```

### III.8.3 Incertidumbre de las métricas: IC bootstrap y CV estratificada

Un AUC de 0,87 en test es **una estimación** y también tiene incertidumbre. Las dos herramientas son:

```python
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.metrics import roc_auc_score

# 1) Validación cruzada ESTRATIFICADA (cada fold mantiene el 39 % de desertores)
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
auc_cv = cross_val_score(LogisticRegression(max_iter=1000), X_train_s, y_train, cv=cv, scoring="roc_auc")
print(f"AUC CV = {auc_cv.mean():.3f} ± {auc_cv.std():.3f}")

# 2) IC bootstrap del AUC en test
rng = np.random.default_rng(42)
y_t, p_t = np.asarray(y_test), np.asarray(prob)
aucs = []
for _ in range(2_000):
    i = rng.integers(0, len(y_t), len(y_t))
    if len(np.unique(y_t[i])) == 2:
        aucs.append(roc_auc_score(y_t[i], p_t[i]))
print("IC 95% AUC:", np.percentile(aucs, [2.5, 97.5]))
```

### III.8.4 Variables con "valores especiales" (la nota = 0)

Cuando un valor numérico en realidad significa otra cosa (0 = "no fue evaluado"):

```python
df["sin_nota_1sem"] = (df["Curricular units 1st sem (grade)"] == 0).astype(int)   # indicador
df.loc[df["sin_nota_1sem"] == 1, "Curricular units 1st sem (grade)"] = np.nan       # ya no es una nota
```

Así el modelo aprende por separado el efecto de "no tener nota" (que probablemente se asocia con mucho abandono) y el efecto de la nota real.

### III.8.5 Fuga de datos temporal (pensar como la institución)

Un modelo de **alerta temprana** solo puede usar información **disponible en el momento de decidir**. Las aprobadas del **2.º** semestre predicen muy bien, pero se conocen tarde. El atraso de aranceles podría registrarse **después** del abandono. Conviene declarar en qué momento se aplicaría el modelo (por ejemplo, "al cierre del 1.er semestre") y elegir las variables de forma coherente con ese momento.

---

# PARTE IV · Tu proyecto, paso a paso (Grupo 6)

> Esta parte cuenta **qué hizo tu grupo en cada entrega, qué salió y por qué**, conectando cada resultado con la teoría de las Partes I–III. Todos los números vienen del repositorio [`mcdi501-desercion-estudiantil/`](mcdi501-desercion-estudiantil/): el informe de la S1 (`report/informe.md`), el informe de la S2 (`sumativa-2/informe/informe_s2.pdf`), los CSV de `sumativa-2/resultados/` y [`sumativa-2/resultados_validados.md`](mcdi501-desercion-estudiantil/sumativa-2/resultados_validados.md). Las figuras son las que generan los notebooks del grupo.

## IV.0 Ficha del proyecto

| Ítem | Detalle |
|---|---|
| **Título** | ¿Quién deserta? Factores asociados a la deserción en educación superior |
| **Integrantes** | Valentina Carvajal · José Fredes · Angelo Morales · Alejandro Poirier (Grupo 6) |
| **Docente** | Jean Paul Maidana González |
| **Repositorio** | `github.com/angelo-morales-serrano/mcdi501-desercion-estudiantil` (los cambios entran a `main` por *pull request*, una rama por tema y commits con formato `type(scope): …`) |
| **Dataset** | *Predict Students' Dropout and Academic Success* (Realinho et al., 2021; UCI id 697; licencia CC BY 4.0). Son **4.424 estudiantes** del Instituto Politécnico de Portalegre (Portugal), con **36 variables** más `Target` |
| **Archivo** | `data/raw/students_dropout_academic_success.csv` (separador `;`, sin modificar, con su huella **SHA-256** en `CHECKSUMS.txt` para demostrar que no se alteró) |
| **Pregunta** | ¿Qué características distinguen a quienes **abandonan** de quienes **se titulan**? Es un estudio **observacional**, así que se habla de **asociación, no de causa** |
| **Variable objetivo** | `desercion` = 1 (Dropout) / 0 (Graduate). Se excluyen los 794 *Enrolled* porque aún no tienen desenlace, y quedan **n = 3.630** (1.421 abandonos = **39,1 %** y 2.209 titulados) |
| **Faltantes simulados** | El dataset viene completo. Para practicar la imputación, se borró al azar (**MCAR**, semilla 42) el **12 %** de `Admission grade` y de `Curricular units 1st sem (grade)`, y quedaron 3.194 valores observados. Los valores borrados se guardaron en `data/processed/valores_originales_mcar.csv` |
| **Software** | Python ≥ 3.10 con versiones fijadas en `requirements.txt` (numpy 2.5.5, pandas 3.1.1, scipy 1.18.1, matplotlib 3.11.2, jupyterlab 4.6.6) |

> 💡 **¿Por qué la tasa pasa de 32,1 % a 39,1 %?** Sobre los 4.424 estudiantes, 1.421 abandonaron (32,1 %). Al excluir a los 794 que siguen matriculados, los mismos 1.421 se dividen por un total menor (3.630). **Ninguna de las dos es "la tasa de abandono de la institución"**: la segunda solo describe a quienes ya tienen desenlace. Este es un ejemplo de **sesgo de selección**.

**Cómo reproducir todo:**

```bash
cd mcdi501-desercion-estudiantil
python -m venv .venv && source .venv/bin/activate      # macOS
pip install -r requirements.txt
jupyter lab                                            # abrir el notebook → Restart Kernel and Run All
# o, sin abrir Jupyter (≈1 min):
jupyter nbconvert --to notebook --execute --inplace sumativa-2/Sumativa2_Validacion_Remuestreo.ipynb
```

### El hilo conductor del proyecto

```mermaid
flowchart TD
    F1["<b>Formativa 1</b><br/>Ficha del dataset · tipos de variables<br/>primer hallazgo: el abandono cae<br/>al aprobar más asignaturas"] --> S1
    S1["<b>Sumativa 1</b> · describir e inferir<br/>39,1 % de abandono · IC 95 % de 4 parámetros<br/>Welch: admisión −3,79 pts (d = −0,26)<br/>χ²: aranceles atrasados → 94 % de abandono (RR 3,07)"] --> S2
    S2["<b>Sumativa 2</b> · validar<br/>bootstrap: los IC de la S1 se confirman<br/>permutación: las pruebas se confirman<br/>Monte Carlo: cohortes de 400 entre 34 % y 44 %<br/>robustez: edad, nota 0 e imputación requieren cautela"] --> S3
    S3["<b>Sumativa 3</b> · predecir y comunicar<br/>imputación · 3 modelos logísticos<br/>bootstrap de coeficientes · informe + video"]
```

---

## IV.1 Formativa 1: entender el problema

Se eligió el dataset, se clasificaron sus variables (`docs/diccionario_variables.md` tiene el tipo estadístico de cada una) y se hizo un primer EDA (`formativa-1/Formativa1_Desercion_Codigo.ipynb`).

![Abandono según asignaturas aprobadas en el 1.er semestre](mcdi501-desercion-estudiantil/formativa-1/fig_desercion_aprobadas.png)

**Cómo leer este gráfico:** cada barra es el % de abandono para un número de asignaturas aprobadas (0 a 8) en el primer semestre, y la línea discontinua es el promedio general (39,1 %). Quien aprueba pocas asignaturas abandona casi siempre, y quien aprueba 6 o más casi nunca. Este fue **el hallazgo que guió todo el proyecto**.

---

## IV.2 Sumativa 1: describir e inferir (entregada el 2 de diciembre)

### IV.2.1 Descripción (EDA)

| Resultado | Valor | Concepto del curso ([Parte I](#parte-i--unidad-1-fundamentos-semana-1-fases-0-1-y-2)) |
|---|---|---|
| Abandono por tramo de aprobadas (1.er sem.) | 0–3: **88,3 %** (914 de 1.035) · 4–5: **37,0 %** · 6+: **11,5 %**. Con 4 aprobadas abandona el 55 % y con 5, el 27 % | Tabla de contingencia |
| Edad al ingreso | media **23,46**, mediana **20**, DE 7,83 | Asimetría a la derecha: la media > la mediana |
| Puntaje de admisión (0–200) | media **127,18**, mediana 126,50, DE 14,59 | Casi simétrica: la media ≈ la mediana |
| Nota del 1.er semestre (0–20) | media **10,61**, mediana **12,40**, DE 5,01, con **554 ceros** | Asimetría a la **izquierda**: los ceros tiran la media hacia abajo |
| Aranceles | al día: 30,7 % de abandono · atrasados: **94,0 %** | Variable binaria × desenlace |
| Becados | 13,8 % de abandono frente a 48,4 % de los no becados | — |
| Deudores | 75,5 % frente a 34,5 % | — |
| Sexo | hombres 56,1 % frente a mujeres 30,2 % | — |
| Edad por tramos | 17–19 años: 25,2 % · 25–34: **67,1 %** · 35+: 60,9 % | — |
| Admisión por cuartiles | Q1 (puntaje bajo): 48,8 % · Q4 (puntaje alto): 34,4 % | — |
| Spearman con el abandono | aprobadas 2.º sem. **−0,67** · aprobadas 1.er sem. **−0,62** · edad **+0,32** · admisión **−0,13** | Correlación (Spearman porque hay variables discretas, asimétricas y binarias) |
| Spearman entre predictores | aprobadas 1.º–2.º sem. **0,91** · notas 1.º–2.º sem. 0,79 | ⚠️ Anticipa la **multicolinealidad** en la S3 |

![Distribuciones de admisión, edad y nota del 1.er semestre](mcdi501-desercion-estudiantil/sumativa-1/fig_distribuciones.png)

*Puntos para observar:* la cola derecha de la edad, la campana casi simétrica de la admisión y la "torre" de ceros a la izquierda de la nota del primer semestre.

![Abandono por edad y por cuartil de admisión](mcdi501-desercion-estudiantil/sumativa-1/fig_bivariado.png)

![Matriz de correlaciones de Spearman](mcdi501-desercion-estudiantil/sumativa-1/fig_correlacion.png)

*Cómo leer un heatmap:* cada celda es la correlación entre dos variables. Los colores intensos indican correlaciones fuertes (positivas o negativas). Los bloques muy intensos fuera de la diagonal (aprobadas 1.º y 2.º semestre) son señal de variables redundantes.

### IV.2.2 Estimación (IC 95 %)

| Parámetro | n | Estimación | IC 95 % | Método y por qué |
|---|---|---|---|---|
| Edad media | 3.630 | 23,46 | 23,21 – 23,72 | **t de Student**: σ es desconocida y el TCL compensa la asimetría con n grande |
| Admisión media | 3.194 | 127,18 | 126,67 – 127,68 | t de Student |
| Nota media del 1.er sem. | 3.194 | 10,61 | 10,43 – 10,78 | t de Student (sin los ceros: 12,83 [12,78; 12,88], n = 2.640) |
| Proporción de abandono | 3.630 | 0,3915 | 0,3756 – 0,4073 | **Wald** (normal), válido porque n·p̂ y n·(1−p̂) son > 10 |

**Limitaciones que el grupo declaró, y que vale la pena imitar:**

1. La media de la edad no representa al estudiante típico; la mediana sí.
2. La nota media mezcla notas reales con ceros que significan "sin nota".
3. **Los IC solo cubren el error de muestreo, no el sesgo de selección**: los datos son de una institución y excluyen a los matriculados.

### IV.2.3 Pruebas de hipótesis

**Prueba 1: ¿difiere el puntaje de admisión entre los que abandonan y los que se titulan?**

| Paso | Lo que hizo el grupo |
|---|---|
| Hipótesis | H₀: μ_abandono = μ_titulado · H₁: son distintas (**bilateral**, porque interesaba cualquier dirección) |
| α | **0,05**, justificado: el estudio es exploratorio y un falso positivo tiene un costo bajo |
| Supuestos | Independencia (cada estudiante está en un solo grupo), n > 1.000 por grupo (TCL) y asimetría moderada. **Levene p = 0,0009**: las varianzas son distintas, así que se usa **Welch** |
| Resultado | 124,88 (n = 1.255) frente a 128,66 (n = 1.939). Diferencia **−3,79** [−4,84; −2,74]. **t = −7,10, p < 0,001** → se rechaza H₀ |
| Tamaño del efecto | **d de Cohen = −0,26 → pequeño** (ver [I.7.6](#i76-tamaño-del-efecto-cuánto-importa-la-diferencia)). Es significativo, pero el puntaje de admisión **por sí solo discrimina poco** |
| Sensibilidad | Con los datos completos (sin faltantes) la diferencia fue −3,83: cambió solo 0,04 puntos |

**Prueba 2: ¿se asocian los aranceles con el abandono?** Chi-cuadrado de independencia.

| | Abandonaron | Se titularon | Total | % abandono |
|---|---|---|---|---|
| Aranceles atrasados | 457 | **29** | 486 | **94,0 %** |
| Aranceles al día | 964 | 2.180 | 3.144 | 30,7 % |

- La frecuencia esperada mínima (≈ 190) es mayor que 5, así que la prueba es válida. Resultado: **χ² = 707,0 (gl = 1), p < 0,001**.
- **Riesgo relativo (RR) = 94,0 / 30,7 = 3,07**: con aranceles atrasados, la proporción de abandono es 3 veces mayor.
- ⚠️ **Causalidad inversa:** el atraso podría ser **consecuencia** del abandono (quien ya dejó de asistir deja de pagar). Antes de usarlo como alerta temprana hay que saber **cuándo** se registró el atraso.

![Admisión por desenlace y abandono según aranceles](mcdi501-desercion-estudiantil/sumativa-1/fig_hipotesis.png)

---

## IV.3 Sumativa 2: validar con simulación y remuestreo (entregada)

**Configuración global:** semilla 42, **B = 10.000** remuestras o permutaciones y **R = 20.000** iteraciones de Monte Carlo. El notebook (`sumativa-2/Sumativa2_Validacion_Remuestreo.ipynb`) **primero recalcula los resultados de la S1** y comprueba que coinciden con lo publicado, lo que asegura la trazabilidad. Esto lo exige la rúbrica.

| Sección del notebook | Método | Rúbrica |
|---|---|---|
| 0 | Carga y trazabilidad (recalcular la S1) | Documentación |
| 1 | Bootstrap percentil y BCa de **6 parámetros** | 18 pts |
| 2 | Permutación (Welch, χ² y verificaciones MCAR) | 15 pts |
| 3 | Estabilidad de **5 correlaciones** de Spearman | 6 pts |
| 4 | Monte Carlo de una cohorte + sensibilidad | 24 pts |
| 5 | Robustez: jackknife, outliers, datos sintéticos, mecanismos de faltantes | 15 pts |
| 6 | Exportación de resultados validados para la S3 | 9 pts |

> 📖 En esta sección aparecen muchos métodos con nombre propio (Yates, Fisher, Katz, Dirichlet, Yuen, BCa…). Las tablas los resumen en una línea. **La explicación completa, desde cero y con ejemplos, está en [IV.3.7](#iv37-los-términos-técnicos-de-tu-s2-explicados-desde-cero)**: si un término no te queda claro, salta allá.

### IV.3.1 Bootstrap: ¿eran correctos los IC de la S1?

| Parámetro | Estimación | IC clásico (S1) | IC percentil | IC BCa |
|---|---|---|---|---|
| Edad media | 23,46 | [23,21; 23,72] | [23,21; 23,72] | [23,21; 23,72] |
| Admisión media | 127,17 | [126,67; 127,68] | [126,66; 127,67] | [126,66; 127,66] |
| Nota media del 1.er sem. | 10,61 | [10,43; 10,78] | [10,43; 10,78] | [10,43; 10,78] |
| Proporción de abandono | 0,391 | [0,376; 0,407] | [0,376; 0,407] | [0,376; 0,407] |
| Diferencia de admisión | −3,79 | [−4,84; −2,74] (Welch) | [−4,82; −2,76] | [−4,81; −2,75] |
| RR de aranceles | 3,067 | [2,896; 3,247] (Katz) | [2,899; 3,249] | [2,896; 3,245] |

![Distribuciones bootstrap frente a los IC clásicos](mcdi501-desercion-estudiantil/sumativa-2/fig_s2_bootstrap.png)

**Conclusión: los tres métodos coinciden.** El mayor desplazamiento entre el IC clásico y el bootstrap fue de **0,08 errores estándar**. La implementación propia del grupo también coincidió con `scipy.stats.bootstrap` (diferencias < 0,11 EE).

**¿Por qué coinciden, si la edad es tan asimétrica?** Es una aplicación directa del **TCL**. Lo asimétrico son los **datos** (asimetría de la edad = 1,99). Lo que importa para el IC es la distribución de la **media**, y su asimetría se reduce como γ/√n = 1,99/√3.630 ≈ **0,03**, es decir, prácticamente simétrica. Con n = 3.630, la t ya es válida. **Con muestras chicas esto no se cumpliría** (ver la cobertura en IV.3.5).

**Conceptos nuevos que aparecen aquí:**

| Término | Qué significa |
|---|---|
| **z₀ (corrección de sesgo del BCa)** | Mide si la distribución bootstrap está corrida respecto del estimador original. Si vale 0 no hay sesgo. En el proyecto fue \|z₀\| < 0,02 |
| **a (aceleración del BCa)** | Mide si el error estándar cambia según el valor del parámetro. Se estima con jackknife. Si vale 0 no hay que corregir. En el proyecto fue \|a\| < 0,006 |
| **IC de Katz** | Fórmula clásica del IC para un riesgo relativo: se calcula en escala logarítmica y luego se vuelve a la escala original |
| **IC "degenerado"** | La mediana de la edad dio IC bootstrap **[20; 20]**: como el 57,3 % de los estudiantes tiene ≤ 20 años, en casi todas las remuestras la mediana sigue siendo 20. La edad se registra en años enteros, así que la mediana "no tiene dónde moverse" |
| **IC de la asimetría** | El grupo también estimó la forma con bootstrap: edad 1,99 [1,88; 2,11], nota del 1.er sem. −1,49 [−1,59; −1,39] y sin los ceros 0,30. Así se confirma que la asimetría **no es casualidad** |

### IV.3.2 Permutación: ¿eran correctas las pruebas de la S1?

| Prueba | Estadístico | p paramétrico | p permutación | p Fisher |
|---|---|---|---|---|
| Welch (admisión) | −7,10 | 1,63 × 10⁻¹² | **1,00 × 10⁻⁴** (cota) | — |
| χ² aranceles | 706,96 | 9,19 × 10⁻¹⁵⁶ | **1,00 × 10⁻⁴** (cota) | 9,27 × 10⁻¹⁶⁸ |
| MCAR admisión | 0,19 | 0,662 | 0,639 | 0,638 |
| MCAR nota 1.er sem. | 0,51 | 0,475 | 0,461 | 0,464 |

![Distribuciones nulas por permutación](mcdi501-desercion-estudiantil/sumativa-2/fig_s2_permutacion.png)

**Cómo leerla:** en las 10.000 permutaciones, el |t| máximo obtenido mezclando etiquetas fue **4,51** (el real es 7,10) y el χ² máximo fue **15,36** (el real es 707). **Ninguna permutación se acercó al valor real**, así que las conclusiones de la S1 se confirman sin necesidad de suponer normalidad.

| Término | Qué significa |
|---|---|
| **p = (b + 1)/(B + 1)** | Fórmula de Phipson y Smyth (2010). b es el número de permutaciones tan extremas como la real. Se suma 1 arriba y abajo porque el dato real cuenta como una permutación posible, y así **el p nunca es 0**. Con b = 0 da 1/10.001 ≈ 10⁻⁴, que es **una cota** ("p < 0,0001"), no un valor exacto |
| **t de Welch "estudentizada" (Janssen, 1997)** | En vez de permutar la diferencia de medias cruda, se permuta el **estadístico t**, que divide por su error estándar. Esto hace válida la permutación cuando las varianzas de los grupos difieren |
| **Corrección de Yates** | Ajuste del χ² para tablas 2×2 que lo hace algo **más conservador** (p levemente mayores) |
| **Prueba exacta de Fisher** | Calcula el p **exacto** de una tabla 2×2 sin aproximaciones. Es ideal con frecuencias pequeñas |
| **Verificación MCAR** | Se prueba si **tener el dato faltante** se asocia con el abandono. p = 0,66 y 0,48 → **no hay asociación**: los faltantes son coherentes con MCAR, como se diseñó |
| **V de Cramér = 0,44** [0,42; 0,46] | Tamaño del efecto para χ²: 0 indica que no hay asociación y 1, una asociación perfecta. 0,44 es **moderada**. El χ² enorme se debe en parte al n grande; la V mide la **fuerza** |

> **Recomendación del grupo:** en subgrupos pequeños (una carrera tiene solo 9 estudiantes) conviene usar Fisher o permutación, no el χ² aproximado.

### IV.3.3 Estabilidad de las correlaciones

| Par | ρ | IC 95 % percentil | CV | % con el mismo signo | Veredicto |
|---|---|---|---|---|---|
| Aprobadas 1.er sem. – abandono | −0,62 | [−0,64; −0,59] | 2,0 % | 100 % | ✅ Robusta |
| Edad – abandono | +0,32 | [0,28; 0,34] | 5,0 % | 100 % | ✅ Robusta |
| Admisión – abandono | −0,13 | [−0,16; −0,09] | 13,7 % | 100 % | ⚠️ Estable pero **débil** (\|ρ\| < 0,2) |
| Aprobadas 1.er – 2.º sem. | +0,91 | [0,90; 0,92] | 0,5 % | 100 % | ✅ Robusta, pero **colinealidad** para la S3 |
| Inflación – abandono | +0,03 | [−0,01; 0,06] | 65,6 % | 93,9 % | ❌ **Inestable** (el IC incluye 0) |

![Distribuciones bootstrap de las correlaciones](mcdi501-desercion-estudiantil/sumativa-2/fig_s2_correlaciones.png)

| Término | Qué significa |
|---|---|
| **CV (coeficiente de variación del bootstrap)** | EE bootstrap / \|ρ\|. Indica qué tan "ruidosa" es la correlación en relación con su tamaño. < 5 % es muy estable; 65 % es puro ruido |
| **% con el mismo signo** | En qué % de las remuestras la correlación mantuvo su signo. 100 % significa que la dirección es segura; 94 % significa que a veces se invierte |
| **IC de Fisher (transformación z)** | IC clásico para correlaciones: se transforma ρ con z = atanh(ρ), se arma el IC y se vuelve atrás. Para ρ = 0,91 dio un IC **37 % más angosto** que el bootstrap, porque los conteos tienen muchos **empates** (muchos estudiantes con el mismo número de aprobadas) y la fórmula no los considera. En este caso **el bootstrap es más honesto** |
| **Remuestrear filas completas** | Se remuestrean los pares (x, y) juntos y se recalculan los rangos en cada remuestra, para no romper la relación (ver [II.5.5](#ii55-bootstrap-para-correlaciones)) |

### IV.3.4 Monte Carlo: ¿qué tasas de abandono puede tener una cohorte?

**Pregunta de decisión:** si ingresa una cohorte de **400 estudiantes** (4.424 ingresos en 11 años ≈ 400 por año), ¿qué tasa de abandono puede esperarse y qué tan probable es un año malo (≥ 45 %)?

Se construyeron **dos modelos distintos** con **solo parámetros de la S1**. Que dos modelos distintos lleguen al mismo resultado es en sí una validación:

```mermaid
flowchart TD
    subgraph A["<b>Modelo A · aranceles</b>"]
        A1["Sortear s = % con atraso<br/>p0 = abandono si al día<br/>p1 = abandono si atrasado<br/>(normal de Wald truncada a 0–1)"] --> A2["Simular 400 estudiantes:<br/>¿atrasado? → ¿abandona?"]
    end
    subgraph B["<b>Modelo B · tramos de aprobadas</b>"]
        B1["Sortear la composición de tramos<br/>0–3 / 4–5 / 6+ (Dirichlet)<br/>+ tasa de cada tramo"] --> B2["Simular 400 estudiantes:<br/>¿tramo? → ¿abandona?"]
    end
    A2 --> R["Tasa de abandono de la cohorte"]
    B2 --> R
    R --> X["× 20.000 iteraciones<br/>→ media, percentiles, P(tasa ≥ 45 %)"]
```

| Término | Qué significa |
|---|---|
| **Normal de Wald truncada** | Cada parámetro (p0, p1, s) no se fija en su valor puntual, sino que se **sortea** desde una normal centrada en la estimación de la S1 con su error estándar. Así se **propaga la incertidumbre** del parámetro. "Truncada a [0, 1]" significa que se descartan valores imposibles para una proporción |
| **Distribución de Dirichlet** | Genera al azar **varias proporciones que suman 1**, como los % de los tres tramos. Es la versión multicategoría de la Beta |
| **Dos fuentes de azar** | (1) incertidumbre de los **parámetros** (no sabemos la tasa exacta) y (2) azar de la **cohorte** (aunque supiéramos la tasa exacta, 400 personas no se comportan exactamente igual que el promedio) |

**Resultados** (`sumativa-2/resultados/montecarlo_resumen.csv`):

| Indicador | Modelo A | Modelo B |
|---|---|---|
| Tasa media | **39,17 %** | **39,12 %** |
| Error estándar de Monte Carlo | 0,018 pp | 0,018 pp |
| 95 % central de las cohortes | **34,25 % – 44,25 %** | 34,0 % – 44,0 % |
| P(tasa ≥ 45 %) | **1,5 %** | 1,2 % |
| P(tasa ≥ 43 %) | 7,5 % | 7,2 % |
| % de cohortes dentro del IC de la S1 | **solo 45 %** | 44 % |
| Varianza debida al azar de la cohorte | **92 %** | 90 % |

![Simulación Monte Carlo y convergencia](mcdi501-desercion-estudiantil/sumativa-2/fig_s2_montecarlo.png)

**Cómo leer la figura:**

- **Arriba:** histogramas de la tasa de abandono de 20.000 cohortes simuladas. La banda dorada es el IC de la S1 y la línea roja es el umbral de 45 %. El histograma es **mucho más ancho** que la banda.
- **Abajo a la izquierda:** convergencia de la media (con ±1,96 EE). Se estabiliza hacia las **1.000 iteraciones**: es la Ley de los Grandes Números en acción. Para un error de 0,1 pp bastan unas 2.500.
- **Abajo a la derecha:** convergencia de P(tasa ≥ 45 %). Las probabilidades de eventos raros convergen **más lento** que la media, lo que justifica usar 20.000 iteraciones en vez de 10.000.

> 🧠 **La lección más importante de la S2: intervalo de confianza ≠ intervalo de predicción.** El IC de la S1 ([37,6 %; 40,7 %]) dice dónde está la **tasa promedio** de la población. Una **cohorte concreta** de 400 estudiantes varía mucho más por puro azar: entre 34 % y 44 %. Por eso solo el 45 % de las cohortes cae dentro del IC. **Para planificar un año concreto** (cupos de tutoría, presupuesto) hay que usar la banda de Monte Carlo, no el IC.

**Análisis de sensibilidad:**

![Sensibilidad: tornado, barrido de atrasos y escenario de apoyo](mcdi501-desercion-estudiantil/sumativa-2/fig_s2_sensibilidad.png)

| Panel | Qué muestra | Hallazgo |
|---|---|---|
| **(a) Tornado** | Cada parámetro se lleva a los extremos de su IC dejando los demás fijos (OAT), y se mide cuánto cambia P(tasa ≥ 45 %) | El parámetro más influyente es **p0 = abandono de los que están al día** (0,15 % → 3,87 %). El atraso pesa menos porque afecta a pocos estudiantes (13,4 %) |
| **(b) Barrido de atrasos** | Se varía el % de estudiantes con atraso de 0 a 30 % | Cada punto porcentual de atrasados suma unos **0,63 pp** a la tasa. Con más de 20 % de atrasados, P(≥ 45 %) se dispara |
| **(c) Apoyo académico** | Escenario: una fracción f del tramo 0–3 pasa al tramo 4–5 | Con **f = 0,2** la tasa esperada baja a **36,2 %**. Es un **límite optimista y no causal**: supone que quien sube de tramo adopta la tasa de ese tramo |

> El tramo 0–3 aporta el **64 % de los abandonos esperados**. Es ahí donde una intervención tendría más impacto potencial.

### IV.3.5 Robustez: ¿qué conclusiones resisten?

![Robustez: errores estándar, estimadores de ubicación, error tipo I, potencia, cobertura y faltantes](mcdi501-desercion-estudiantil/sumativa-2/fig_s2_robustez.png)

**Panel por panel:**

| Panel | Qué se hizo | Resultado | Concepto |
|---|---|---|---|
| **(a)** EE relativo | Se compararon los errores estándar **clásico, bootstrap y jackknife** | Coinciden dentro de ±1 %, con sesgo jackknife = 0 | Tres métodos distintos dan lo mismo → el EE es confiable |
| **(b)** Ubicación de la edad | Se compararon la media, la **media recortada** al 10 % y al 20 % y la mediana | 23,46 → 21,74 → 20,78 → 20,00 | **Media recortada**: se elimina el x % más alto y más bajo antes de promediar. Es un punto intermedio entre la media y la mediana. Que bajen tanto confirma que **la media de la edad la arrastra la cola** |
| **(c)** Error tipo I de Welch | Se generaron **datos sintéticos** sin diferencia real (H₀ cierta) desde 4 distribuciones (normal, gamma, t de 3 gl y empírica) y se contó cuántas veces Welch rechaza | Entre **4,6 % y 5,3 %**, cerca del 5 % nominal | Welch **no se equivoca más de lo prometido** aunque los datos no sean normales |
| **(d)** Potencia de Welch | Datos sintéticos **con** una diferencia real de d = 0,26 | Con 50 por grupo detecta la diferencia **solo el 25–30 %** de las veces; con 200, el 74–77 %; con 3.194, el 100 % | **Potencia** = P(detectar un efecto que existe) = 1 − P(error tipo II). Con efectos pequeños hacen falta muchos datos. ⚠️ En subgrupos chicos "no significativo" **no** significa "no hay efecto" |
| **(e)** Cobertura del IC t de la edad | Se tomaron muchas muestras chicas de la edad y se contó cuántas veces el IC 95 % contiene la media real | n = 20: **90,3 %** · n = 50: 93,5 % · n = 100: 94,6 % | **Cobertura**: % real de IC que contienen el valor verdadero. Con n chico y datos asimétricos, el IC t "promete" 95 % pero entrega menos. **El TCL necesita n suficiente**. (El bootstrap percentil cubrió todavía menos con n chico.) |
| **(f)** Sesgo según el mecanismo de faltantes | Se simularon faltantes MCAR, MAR y **MNAR** (faltan más los puntajes bajos) y se midió el sesgo de la media de admisión al analizar solo los casos completos | MCAR: ≈ 0 · MAR: +0,14 · **MNAR: +1,39 puntos** (y +0,53 en la diferencia entre grupos) | Si los datos faltan por su propio valor, **eliminar filas sesga**. Ninguna imputación simple lo corrige del todo |

**Observaciones influyentes detectadas** (jackknife y análisis de outliers):

| Caso | Efecto | Implicancia |
|---|---|---|
| **389 estudiantes de 35+ años** | Sin ellos, la edad media baja de 23,46 a **21,21**. Las otras conclusiones se mantienen (diferencia de admisión −3,83, RR 3,21 y ρ de aprobadas −0,60) | Reportar la mediana. Considerar tramos de edad en el modelo |
| **554 notas = 0 en el 1.er semestre** | Significan **"sin nota"** (no evaluado), no un cero real. Sin ellas, la media sube de 10,61 a **12,83** y la correlación con el abandono pasa de −0,52 a **−0,34** | ⚠️ En la S3 hay que codificarlas aparte |
| **29 titulados con aranceles atrasados** | Si esa celda se duplicara, el RR bajaría de 3,07 a 2,89 | El RR depende de una celda pequeña |
| **152 estudiantes sin asignaturas inscritas en ambos semestres** | Abandonan el 50,7 % | Es un grupo especial que conviene tratar con cuidado |
| **Diferencia de admisión** | Se mantiene sin outliers (t = −7,59), con **Yuen** (t = −6,54) y con **Mann-Whitney** (p = 1,9 × 10⁻¹³) | **Yuen** = t de Welch sobre **medias recortadas**, robusta a outliers. **Probabilidad de superioridad = 0,577**: si se elige un desertor y un titulado al azar, hay un 57,7 % de probabilidad de que el desertor tenga menor puntaje (50 % sería no discriminar nada). Es otra forma de ver que el efecto es pequeño |
| `Application order = 0` | 1 registro con un valor que UCI no documenta | Es un error de datos menor que hay que documentar |

### IV.3.6 Síntesis: qué es confiable

| Hallazgo | Veredicto | Por qué |
|---|---|---|
| Proporción de abandono 39,1 % | ✅ Robusto | Todos los IC coinciden; jackknife sin sesgo; Monte Carlo da 39,2 % |
| Admisión media 127,2 | ✅ Robusto | IC estables; solo 58 outliers de 3.194 |
| Correlaciones de aprobadas y edad | ✅ Robusto | CV < 5 % y 100 % del mismo signo |
| Edad media 23,46 | ⚠️ Con matices | La arrastran los 35+ (mediana 20) |
| Diferencia de admisión −3,79 | ⚠️ Con matices | Se sostiene con todos los métodos, pero el efecto es pequeño y MNAR podría sesgarla |
| RR de aranceles 3,07 | ⚠️ Con matices | Depende de la celda de 29; es asociación, no causa (posible causalidad inversa) |
| Variabilidad de cohortes | ⚠️ Con matices | Hay que planificar con la banda 34–44 %, no con el IC |
| Nota media del 1.er sem. 10,61 | ❌ Cautela | Los 554 ceros cambian la media y la correlación |
| Correlación inflación–abandono | ❌ Cautela | El IC incluye 0 |
| Imputación de faltantes | ❌ Cautela | Con MNAR el sesgo es de +1,39 |

### IV.3.7 Los términos técnicos de tu S2, explicados desde cero

Las tablas anteriores mencionan muchos métodos con nombre propio. Aquí se explica cada uno con **(1) la idea en palabras simples**, **(2) cómo funciona** y **(3) qué pasó en tu proyecto**. Los términos están agrupados según la sección de la S2 en que aparecen.

---

#### A. Pruebas de permutación y pruebas para tablas

**1. Test de permutación, con un ejemplo hecho a mano**

*Idea:* si no hay diferencia real entre dos grupos, las etiquetas "grupo A" y "grupo B" son intercambiables. Se pueden repartir de nuevo al azar y ver qué diferencias produce el puro azar.

*Ejemplo pequeño.* Grupo A = [5, 7, 9] (media 7) y grupo B = [1, 2, 3] (media 2). La diferencia observada es **5**.

- Con 6 valores hay **20 formas** de elegir cuáles 3 van al grupo A.
- Solo 2 de esas 20 formas dan una diferencia de 5 o más en valor absoluto: {5, 7, 9} frente al resto (+5) y {1, 2, 3} frente al resto (−5).
- **Valor p = 2/20 = 0,10.** Aunque la diferencia parece grande, con solo 6 datos podría ser azar, así que no se rechaza H₀ con α = 0,05.

Con miles de datos no se pueden revisar todas las formas de repartir (son astronómicas), así que se toman **10.000 repartos al azar**. Eso es lo que hizo tu grupo.

**2. La fórmula p = (b + 1) / (B + 1)**

- **B** = número de permutaciones realizadas (10.000).
- **b** = cuántas de ellas dieron un resultado tan o más extremo que el real.
- *¿Por qué se suma 1?* Porque el reparto real **también es uno de los repartos posibles** y hay que contarlo. Así el p **nunca da 0**: decir "p = 0" afirmaría que el resultado es imposible bajo H₀, y eso no se puede saber con un número finito de permutaciones (Phipson y Smyth, 2010).
- *En tu proyecto:* b = 0 (ninguna de las 10.000 permutaciones llegó a t = −7,10), así que p = 1/10.001 ≈ **0,0001**. Esto se reporta como **"p < 0,0001"**: es un **techo**, no el valor exacto. El p real es mucho menor (el paramétrico dio 1,6 × 10⁻¹²).

**3. Permutación "estudentizada"**

*Problema:* si se permuta la **diferencia de medias cruda**, en realidad se está probando que los dos grupos son **idénticos en todo** (también en su dispersión). Pero tu grupo quería probar solo que las **medias** son iguales, y la prueba de Levene ya había mostrado que las **varianzas** son distintas (p = 0,0009).

*Solución:* en cada permutación se calcula la **t de Welch** (la diferencia dividida por su error estándar) en vez de la diferencia cruda. Dividir por el error estándar "descuenta" la diferencia de varianzas, y así el test responde a la pregunta correcta (Janssen, 1997). A eso se le llama *estudentizar*, en honor a "Student", el seudónimo del creador de la prueba t.

**4. Corrección de Yates (para el χ² en tablas 2×2)**

*Idea:* la prueba χ² usa una curva continua (la distribución χ²) para aproximar **conteos**, que son números enteros (457 personas, no 457,3). En tablas 2×2 esa aproximación exagera un poco la evidencia, y Yates la corrige restando 0,5 a cada diferencia:

$$\chi^2_{\text{Yates}} = \sum \frac{(|O - E| - 0{,}5)^2}{E}$$

(O = conteo observado; E = conteo esperado si no hubiera asociación)

- *Efecto:* el χ² baja un poco y el valor p sube un poco, así que la prueba es **más conservadora** (rechaza menos).
- *En tu proyecto:* en la verificación MCAR, el p con Yates (0,662) fue algo mayor que el de permutación (0,639) y el de Fisher (0,638). Ese es el comportamiento esperado.

**5. Prueba exacta de Fisher**

*Idea con una urna:* imagina una urna con los 3.630 estudiantes, de los cuales 1.421 son desertores. Sacas **al azar** 486 (tantos como estudiantes con atraso hay). ¿Qué tan probable es que te salgan **457 o más desertores** si el atraso no tuviera nada que ver con el abandono?

- Esa probabilidad se calcula **exactamente** con combinatoria (la distribución hipergeométrica), sin aproximar con curvas. Por eso se llama "exacta".
- *Cuándo usarla:* siempre se puede, pero es **imprescindible con conteos pequeños** (frecuencias esperadas < 5), donde el χ² falla.
- *En tu proyecto:* para los aranceles dio p ≈ 9 × 10⁻¹⁶⁸, es decir, prácticamente imposible que sea azar. En las verificaciones MCAR coincidió con la permutación (0,638 frente a 0,639).

**6. V de Cramér**

*Problema:* el χ² **crece con n**. Con 3.630 estudiantes, incluso una asociación débil puede dar un χ² enorme. El χ² dice *si* hay asociación, pero no *cuán fuerte* es.

*Solución:* se divide por n y se saca la raíz, lo que da un número entre 0 (sin asociación) y 1 (asociación perfecta):

$$V = \sqrt{\frac{\chi^2}{n \cdot (\min(\text{filas}, \text{columnas}) - 1)}}$$

*En tu proyecto:* $V = \sqrt{706{,}96 / 3.630} = \sqrt{0{,}195} \approx$ **0,44**, una asociación **moderada**: fuerte, pero lejos de perfecta. El IC bootstrap fue [0,42; 0,46].

**7. IC de Katz para el riesgo relativo**

*Idea:* el RR es un cociente y su distribución es asimétrica (no puede bajar de 0, pero sí crecer mucho). Para obtener un intervalo simétrico, se trabaja en **escala logarítmica**, se arma ahí un IC normal y se vuelve con la exponencial:

$$\ln(RR) \pm 1{,}96\sqrt{\tfrac{1}{a} - \tfrac{1}{n_1} + \tfrac{1}{c} - \tfrac{1}{n_2}}$$

*En tu proyecto:* a = 457 desertores de n₁ = 486 con atraso, y c = 964 de n₂ = 3.144 al día.

1. ln(3,067) = 1,121 y el EE = √(1/457 − 1/486 + 1/964 − 1/3.144) = 0,029.
2. 1,121 ± 1,96 × 0,029 = [1,064; 1,178].
3. Al aplicar la exponencial se obtiene **[2,90; 3,25]**. El bootstrap dio lo mismo.

---

#### B. Correlaciones

**8. Transformación z de Fisher (IC clásico de una correlación)**

*Problema:* una correlación está atrapada entre −1 y +1. Cerca de los extremos (ρ = 0,91), su distribución se "aplasta" contra el borde y deja de ser simétrica, así que no sirve "ρ ± 1,96·EE".

*Solución:* se "estira" la escala con $z = \text{atanh}(\rho)$, que lleva el rango (−1, 1) a (−∞, +∞). En esa escala la distribución es casi normal, con EE ≈ $1/\sqrt{n-3}$ para Pearson (para Spearman se usa $\sqrt{1{,}06/(n-3)}$). Se arma el IC y se vuelve con $\tanh$.

**9. Empates (*ties*) en Spearman**

Spearman trabaja con **rangos** (posiciones al ordenar). Si 500 estudiantes aprobaron exactamente 6 asignaturas, todos comparten el mismo rango: eso es un **empate**. La fórmula de Fisher supone datos sin empates, así que con muchos empates **subestima la incertidumbre**.

*En tu proyecto:* para ρ = 0,91 (aprobadas 1.º–2.º semestre, que son conteos de 0 a ~10 con muchísimos empates), el IC de Fisher fue **37 % más angosto** que el bootstrap. **El bootstrap es más honesto**, porque no supone nada sobre los empates.

**10. Coeficiente de variación (CV) bootstrap y "% mismo signo"**

- **CV = EE bootstrap / |ρ|.** Compara el "ruido" con el "tamaño". Con ρ = −0,62 y EE = 0,012 se obtiene CV = 2 %: el ruido es mínimo respecto de la señal. Con inflación, ρ = 0,025 y EE = 0,017 dan CV = 66 %: el ruido es casi tan grande como la señal.
- **% mismo signo:** en cuántas de las 10.000 remuestras la correlación mantuvo su signo. Un 100 % significa que la dirección es segura. Un 93,9 % significa que **1 de cada 16 remuestras invierte la dirección**, así que no se puede afirmar si la relación es positiva o negativa.

---

#### C. Bootstrap BCa

**11. Las dos correcciones del BCa: z₀ (sesgo) y a (aceleración)**

El IC percentil toma directamente los percentiles 2,5 y 97,5 de la distribución bootstrap. El BCa **mueve esos percentiles** para corregir dos problemas:

| Corrección | Qué detecta | Cómo se calcula (idea) | Si vale 0… |
|---|---|---|---|
| **z₀ (sesgo)** | ¿La distribución bootstrap está **corrida** respecto del estimador original? | Se mira qué % de las 10.000 estimaciones bootstrap quedó **por debajo** del valor original. Si es el 50 %, no hay sesgo (z₀ = 0). Si es el 60 %, está corrida y z₀ > 0 | No hay que corregir el sesgo |
| **a (aceleración)** | ¿El error estándar **cambia según el valor** del parámetro? (típico en datos asimétricos) | Se calcula con el **jackknife**: se mide la asimetría de las n estimaciones "sin una observación" | No hay que corregir la asimetría |

Con z₀ = 0 y a = 0, **el BCa es idéntico al percentil**. *En tu proyecto:* |z₀| < 0,02 y |a| < 0,006, prácticamente cero. Por eso los tres IC coincidieron.

**12. IC "degenerado" de la mediana de la edad: [20; 20]**

Un IC "degenerado" tiene ancho cero (el mínimo es igual al máximo). Ocurre porque la edad está en **años enteros** y el 57,3 % de los estudiantes tiene ≤ 20 años. En casi todas las remuestras, el estudiante del medio sigue teniendo 20 años. **No significa "certeza absoluta"**, sino que la mediana es **insensible** a la variación muestral en datos con tantos valores repetidos.

---

#### D. Monte Carlo

**13. Normal de Wald truncada (para sortear parámetros)**

- **"Wald"** se refiere a la aproximación normal de una proporción: p̂ se distribuye aproximadamente como Normal(p, EE), con EE = √(p̂(1−p̂)/n). Es la misma base del IC de Wald de la S1.
- En cada iteración **no se usa p̂ fijo**, sino que se **sortea** un valor plausible desde esa normal. Así se incorpora el hecho de que **no conocemos la tasa exacta**.
- **"Truncada a [0, 1]"** significa que si el sorteo da un valor imposible (como −0,01 o 1,02), se descarta, porque una proporción no puede salir de ese rango.

**14. Distribución de Dirichlet**

*Problema:* en el modelo B había que sortear la **composición de la cohorte por tramos** (0–3, 4–5 y 6+ aprobadas). No sirve sortear cada % por separado, porque **deben sumar 100 %**.

*Solución:* la Dirichlet genera al azar **varias proporciones que siempre suman 1**. Es la generalización de la distribución Beta (que hace lo mismo para 2 categorías) a 3 o más.

- Sus parámetros funcionan como "conteos": con los de la S1 (1.035 / 818 / 1.777 estudiantes), las proporciones sorteadas giran en torno a 28,5 % / 22,5 % / 49,0 %, con poca variación porque los conteos son grandes.
- Con conteos pequeños, los sorteos variarían mucho más.

```python
rng.dirichlet([1035, 818, 1777])   # → p. ej. [0.287, 0.224, 0.489] (siempre suma 1)
```

**15. Descomposición de la varianza (el "92 % es azar de la cohorte")**

La variación total de la tasa simulada tiene **dos fuentes que se suman**:

$$\underbrace{\text{Var total}}_{(2{,}56\ \text{pp})^2} \;\approx\; \underbrace{\text{Var por azar de la cohorte}}_{p(1-p)/400 \,=\, (2{,}44\ \text{pp})^2} \;+\; \underbrace{\text{Var por no conocer } p}_{EE^2 \,=\, (0{,}81\ \text{pp})^2}$$

- 2,44² = 5,95 y 0,81² = 0,66, que suman ≈ 6,6 ≈ 2,56².
- La proporción del azar de la cohorte es 5,95 / 6,6 ≈ **90 %**. El resultado exacto del notebook fue **92 %**.
- **Lectura:** aunque conociéramos la tasa verdadera a la perfección, una cohorte de 400 variaría casi lo mismo. Más datos históricos **no** reducirían mucho esa incertidumbre, porque es **propia del tamaño de la cohorte**.

**16. Tornado y análisis OAT (*one-at-a-time*)**

Se toma **un parámetro a la vez**, se lleva al extremo bajo y al extremo alto de su IC, dejando los demás en su valor central, y se mide cuánto cambia el resultado. Cada parámetro es una barra horizontal, y se ordenan de mayor a menor impacto, por lo que el gráfico queda con forma de **tornado**. La barra más larga es el parámetro que más importa: *en tu proyecto*, la tasa de abandono de los que están al día (p0).

---

#### E. Robustez y datos sintéticos

**17. Media recortada y t de Yuen**

- **Media recortada al 20 %:** se ordenan los datos, se elimina el 20 % más bajo y el 20 % más alto, y se promedia el resto. Es un punto intermedio entre la media (usa todo) y la mediana (usa solo el centro). *En tu proyecto, para la edad:* media 23,46 → recortada al 10 % 21,74 → al 20 % 20,78 → mediana 20.
- **t de Yuen:** es la prueba de Welch, pero comparando **medias recortadas** en vez de medias. Así los outliers casi no influyen. *En tu proyecto:* t = −6,54, así que la diferencia de admisión se sostiene aunque se ignoren los extremos.

**18. Mann-Whitney y probabilidad de superioridad**

- **Mann-Whitney** compara grupos usando **rangos** en vez de valores, así que no supone normalidad. Pregunta si los valores de un grupo tienden a ser mayores que los del otro.
- Su resultado se traduce en una medida muy intuitiva: la **probabilidad de superioridad**. Si se elige al azar un desertor y un titulado, es la probabilidad de que el desertor tenga **menor** puntaje.
- *En tu proyecto:* **0,577**. Un 0,5 significaría que el puntaje no distingue a los grupos y un 1,0, que los separa perfectamente. Un 0,577 está **cerca del azar**, lo que coincide con d = −0,26 (de hecho, Φ(d/√2) = Φ(0,18) ≈ 0,57).

**19. Error tipo I medido con datos sintéticos**

*Pregunta:* ¿la prueba de Welch realmente se equivoca solo el 5 % de las veces, como promete, cuando los datos **no** son normales?

*Cómo se responde:*

1. Se generan miles de datasets **donde H₀ es verdadera a propósito** (ambos grupos salen de la misma distribución).
2. Se aplica Welch a cada uno.
3. Se cuenta en qué % rechaza. Cada rechazo es un error tipo I, porque sabemos que no hay diferencia.

*En tu proyecto:* entre **4,6 % y 5,3 %** con datos normales, gamma, t de 3 gl y la distribución empírica de admisión. **Welch cumple lo prometido**, aunque los datos no sean normales.

**20. Potencia (medida con datos sintéticos)**

*Idea:* la potencia es la probabilidad de **detectar un efecto que sí existe**. Funciona como una lupa: con poco aumento (poca n), los detalles pequeños (efectos pequeños) no se ven aunque estén ahí.

*Cómo se mide:* igual que el error tipo I, pero generando datasets **con** una diferencia real (d = 0,26, la de tu proyecto) y contando cuántas veces Welch la detecta.

| n por grupo | Potencia | Lectura |
|---|---|---|
| 50 | **25–30 %** | 3 de cada 4 estudios de este tamaño **no verían** la diferencia |
| 200 | 74–77 % | Razonable (lo habitual es exigir ≥ 80 %) |
| 3.194 | 100 % | Con tu muestra completa, la detección está garantizada |

*Consecuencia práctica:* en subgrupos pequeños (por ejemplo, una carrera con 9 estudiantes), un resultado "no significativo" **no prueba que no haya efecto**. Probablemente no hay potencia para verlo.

**21. Cobertura de un IC (medida con datos sintéticos)**

*Pregunta:* el IC "95 %", ¿contiene al valor verdadero el 95 % de las veces?

*Cómo se mide:* se trata a los 3.630 estudiantes como si fueran **la población**, así que la media "verdadera" se conoce. Luego se sacan miles de muestras pequeñas, se calcula el IC en cada una y se cuenta cuántos IC contienen esa media verdadera.

*En tu proyecto (edad):* con n = 20, solo el **90,3 %**. El IC "promete" 95 % pero entrega 90 %, porque con n chico el TCL no alcanza a compensar la fuerte asimetría. Con n = 100 ya llega al 94,6 %. Esto **demuestra con datos** la regla "el IC t necesita n suficiente cuando los datos son asimétricos".

**22. Simular MCAR, MAR y MNAR**

Para saber cuánto sesgo introduciría cada tipo de faltante, se **borran datos a propósito** de tres maneras y se compara la media de lo que queda con la media verdadera (que se conoce, porque el dataset original estaba completo):

| Mecanismo simulado | Cómo se borró el 12 % | Sesgo en la media de admisión |
|---|---|---|
| **MCAR** | Completamente al azar, como una moneda para cada estudiante | ≈ **0** (+0,0007) |
| **MAR** | La probabilidad de borrar dependía de **otra variable observada** | +0,14 (pequeño) |
| **MNAR** | Se borraron **más los puntajes bajos**, es decir, la probabilidad dependía del propio valor | **+1,39 puntos** |

*Lectura:* si en la realidad faltaran más los puntajes bajos (por ejemplo, porque a esos estudiantes les cuesta más reportarlos), analizar solo los casos completos **sobrestimaría** el puntaje medio. Por eso la S2 recomienda evaluar la imputación de la S3 también bajo MNAR.

---

## IV.4 De la S2 a la S3: cómo usar lo aprendido

Las 6 recomendaciones de `resultados_validados.md`, traducidas a decisiones concretas de la S3:

| # | Recomendación de la S2 | Qué hacer en la S3 | Parte de la S3 |
|---|---|---|---|
| 1 | **Predictores:** priorizar aprobadas (1.º y 2.º sem.), edad y aranceles. Admisión es débil (ρ = −0,13). Las variables macroeconómicas no aportan (inflación inestable) | **Modelo ① "S1 validada en S2":** aprobadas 1.er sem., edad, aranceles, becado y deudor. Justificar cada variable citando su ρ e IC bootstrap | Parte 2 |
| 2 | **Colinealidad:** aprobadas 1.º–2.º sem. tienen ρ = 0,91 | Usar **una sola** (la del 1.er sem. está disponible antes, lo que es útil como alerta temprana) o **regularización** (ver [III.8](#iii8-temas-extra-que-vas-a-necesitar-en-la-s3)). Verificar VIF < 5 | Parte 2 (diagnóstico) |
| 3 | **Nota = 0** significa "sin nota" | Crear un indicador `sin_nota_1sem` (0/1) y dejar la nota como NaN o imputada cuando es 0. **No** tratarla como calificación | Partes 1 y 2 |
| 4 | **Imputación:** evaluarla también bajo MAR y MNAR | Como existen los valores reales guardados, calcular el **RMSE de imputación** de cada estrategia contra la verdad. Discutir qué pasaría con MNAR | Partes 1 y 3 |
| 5 | **Incertidumbre de las métricas:** IC bootstrap de AUC, recall, etc. + **validación cruzada estratificada** | Usar `StratifiedKFold` y hacer bootstrap del conjunto de test para el AUC (ver III.8) | Parte 2 (desempeño) |
| 6 | **Potencia baja en subgrupos; asociación ≠ causa** | No sacar conclusiones de carreras con pocos estudiantes. Redactar los OR como asociaciones. Advertir sobre la causalidad inversa de los aranceles | Informe y presentación |

```mermaid
flowchart LR
    subgraph S3["Sumativa 3"]
        P1["Parte 1<br/>Imputación<br/>eliminación vs media<br/>vs regresión<br/>+ RMSE vs valores reales"] --> P2["Parte 2<br/>3 modelos logísticos<br/>① S1+S2 · ② stepwise · ③ AIC/BIC<br/>bootstrap de β y OR<br/>VIF, Cook, ROC/AUC"]
        P2 --> P3["Parte 3<br/>modelo final × 3 datasets<br/>¿cambian las conclusiones?"]
        P3 --> P4["Parte 4-5<br/>informe ≤ 10 págs.<br/>video 10 min<br/>narrativa S1 → S2 → S3"]
    end
    R1["S1: faltantes MCAR 12 %<br/>matriz de Spearman"] --> P1
    R2["S2: correlaciones robustas<br/>nota 0 · colinealidad 0,91"] --> P2
    R3["S2: sesgo MNAR +1,39"] --> P3
```

**Narrativa sugerida para el informe final y el video** (la rúbrica premia que se vea la progresión):

> *"En la **S1** describimos que el 39,1 % de los estudiantes con desenlace conocido abandona y que el abandono se asocia sobre todo al avance académico del primer semestre y al estado de pago. En la **S2** validamos esos resultados: los IC y las pruebas resisten el bootstrap y la permutación, tres de cinco correlaciones son robustas, y una cohorte de 400 estudiantes puede tener entre 34 % y 44 % de abandono solo por azar. También detectamos los problemas que hay que tratar: la nota 0 como 'sin nota', la colinealidad entre semestres y el riesgo de un sesgo MNAR. En la **S3** usamos esos hallazgos para imputar, elegir predictores y construir un modelo logístico cuya estabilidad verificamos con bootstrap…"*

## IV.5 Sumativa 3: modelamiento predictivo integrado (lo que hicimos)

> Esta sección resume el trabajo de la S3 que quedó en `sumativa-3/` del repositorio del grupo (notebook maestro `Sumativa3_Modelamiento_Predictivo.ipynb`, tablas en `resultados/`, informe en `informe/informe_s3.tex` y guion del video). Al final, en [IV.5.6](#iv56-los-términos-nuevos-de-tu-s3-explicados-desde-cero), están explicados **todos los términos nuevos**.

### IV.5.1 El punto de partida: la retroalimentación del profesor a la S2

El profesor (10 dic) pidió siete cosas concretas, y cada una quedó en una sección del notebook:

| Lo que pidió | Qué hicimos | Sección |
|---|---|---|
| Partición 70/30 **estratificada** por el abandono | 2.541 estudiantes para entrenar y 1.089 para evaluar, ambos con 39,1 % de abandono | 2 |
| 3 regresiones logísticas: validada, **stepwise por AIC** y reducida | M1 (3 variables), M2 (13) y M3 por **BIC** (7) | 3 |
| Cuidar el **VIF** de las aprobadas de ambos semestres | Con las dos, el VIF sube a 6,7 (8,7 con las inscritas); usamos solo las del 1.er semestre | 3 y 6 |
| Comparar 3 estrategias para los faltantes MCAR | Eliminación, media y regresión, con el error medido contra los valores reales | 1 |
| **Acotar** la imputación de la nota (R² ≈ 62 % pero predice fuera de 0–20) | Acotada a 0–20 y en **dos partes** (nota 0 si hay 0 aprobadas) | 1 |
| **Ponderar las clases** (peso ≈ 1,28 para el abandono) | Pesos 1,277 (abandono) y 0,822 (titulados) | 2 |
| Odds ratios con **bootstrap de coeficientes** | 2.000 remuestras, IC percentil y BCa | 5 |

```mermaid
flowchart LR
    A["Base MCAR de la S1<br/>3.630 estudiantes<br/>12 % faltante en 2 variables"] --> B["Parte 1<br/>imputación<br/>eliminación · media · regresión"]
    B --> C["Partición 70/30<br/>estratificada<br/>pesos de clase"]
    C --> D["M1 validado<br/>M2 stepwise AIC<br/>M3 reducido BIC"]
    D --> E["Desempeño en test<br/>ROC/AUC con IC<br/>→ eligen M3"]
    E --> F["Bootstrap de β y OR<br/>VIF · Box-Tidwell<br/>Cook · residuos"]
    F --> G["Parte 3<br/>modelo final × 3 datasets<br/>+ escenario MNAR"]
```

### IV.5.2 Parte 1: datos faltantes

**Resumen de la S1 y S2.** 436 faltantes (12,0 %) en el puntaje de admisión y otros 436 en la nota del 1.er semestre. 822 estudiantes (22,6 %) tienen al menos uno. La S2 no encontró relación entre faltar y abandonar (permutación con p = 0,64 y p = 0,46), coherente con MCAR.

**Imputación por regresión.**

| Variable | Predictores | R² | Error frente a la verdad (RMSE) | Comentario |
|---|---|---|---|---|
| Nota 1.er sem., MCO sin acotar | aprobadas, inscritas, evaluaciones, edad | 0,619 | 3,26 | 9 predicciones fuera de 0–20 |
| Nota 1.er sem., MCO acotada | igual | 0,619 | 3,15 | se recortan a 0–20 |
| **Nota 1.er sem., dos partes acotada** ✅ | igual, ajustada solo a notas positivas | 0,163 | **1,08** | nota = 0 ⇔ 0 aprobadas (se cumple en el 100 % de los observados) |
| **Admisión, MCO acotada** ✅ | nota previa, edad, aprobadas | 0,340 | **12,1** | ninguna predicción fuera de rango |

> 💡 **¿Por qué el modelo de dos partes tiene un R² tan bajo (0,16) y aun así es el mejor?** Porque su R² se calcula solo entre quienes aprobaron algo, donde la nota varía poco. El gran salto de error del MCO viene de las notas 0: el MCO no sabe que "0 aprobadas" significa "sin nota" y les predice valores positivos. La regla lógica las acierta todas.

**Comparación de las tres estrategias:**

| Estrategia | n | DE de la nota | ρ nota–abandono | RMSE nota |
|---|---|---|---|---|
| Eliminación | 2.808 | 5,01 | −0,517 | — |
| Media | 3.630 | **4,70** (se encoge) | **−0,478** (se atenúa) | 5,38 |
| **Regresión** ✅ | 3.630 | 5,05 | −0,528 | **1,08** |
| Verdad (base completa) | 3.630 | 5,06 | −0,524 | — |

![Distribución de la nota y la admisión con cada estrategia](img/s3/fig_s3_imputacion.png)

### IV.5.3 Parte 2: los tres modelos logísticos

**Preparación.** Partición 70/30 estratificada (semilla 42); los imputadores y las medias se calculan **solo con el entrenamiento** (para evitar la fuga de información); variables continuas **estandarizadas** (los OR se leen "por cada desviación estándar"); pesos de clase 1,277 y 0,822; regresión logística ponderada con **errores estándar robustos**.

**Candidatas:** todo lo conocido al cerrar el 1.er semestre (18 variables). Se excluyen las aprobadas del 2.º semestre (colinealidad 0,91 y aún no existen al emitir la alerta) y las macroeconómicas (inflación inestable en la S2).

| Modelo | Variables | AIC | AUC test [IC 95 %] | Recall test |
|---|---|---|---|---|
| M1 · validado S1 → S2 | aprobadas 1.º, edad, aranceles atrasados | 2.124 | 0,898 [0,877; 0,920] | 0,805 |
| M2 · stepwise AIC | 13 variables | 1.632 | 0,940 [0,924; 0,956] | 0,878 |
| **M3 · reducido BIC** ✅ | aprobadas 1.º, inscritas 1.º, aranceles, convalidadas 1.º, becado, deudor, hombre | 1.656 | **0,940 [0,923; 0,955]** | **0,866** |

**¿Por qué M3?** M2 y M3 empatan en AUC (diferencia −0,001, IC [−0,004; 0,003]), pero M3 usa 7 variables en vez de 13 y no tiene colinealidad: en M2 la nota y el indicador "sin nota" tienen VIF de 22,5 y 19,2. Es el principio de **parsimonia**: a igual desempeño, el modelo más simple.

**Odds ratios del modelo final (por DE en las continuas):**

| Variable | OR | IC 95 % | Lectura |
|---|---|---|---|
| Aprobadas 1.er sem. | 0,020 | [0,013; 0,030] | Con las inscritas fijas, aprobar más reduce mucho las *odds* de abandonar |
| Inscritas 1.er sem. | 7,71 | [5,51; 10,78] | Con las aprobadas fijas, inscribir más (y no aprobarlas) las aumenta. Juntas miden la **proporción aprobada** |
| Aranceles atrasados | 11,58 | [6,79; 19,76] | Asociación muy fuerte; ojo con la **causalidad inversa** |
| Convalidadas 1.er sem. | 1,73 | [1,42; 2,10] | Más convalidaciones, más riesgo |
| Becado | 0,47 | [0,34; 0,65] | Menos riesgo |
| Deudor | 3,03 | [1,94; 4,72] | Más riesgo |
| Hombre | 1,89 | [1,46; 2,47] | Más riesgo |

![Curvas ROC](img/s3/fig_s3_roc.png)

![Matrices de confusión](img/s3/fig_s3_confusion.png)

### IV.5.4 Estabilidad y diagnóstico del modelo final

- **Bootstrap de coeficientes (B = 2.000):** los 8 parámetros son **estables**. El signo de cada predictor se mantiene en el 100 % de las remuestras, ningún IC de un OR incluye el 1 y los IC BCa miden entre 0,96 y 1,04 veces los tradicionales.
- **VIF:** todos menores que 5 (máximo 4,2).
- **Box-Tidwell:** linealidad en el logit para aprobadas y convalidadas; **no** para las inscritas (p = 0,007), cuyo efecto se aplana en valores altos.
- **Cook:** máximo 0,023 (lejos de 1). Sin las 10 observaciones más influyentes, los OR cambian a lo más un 16 %.
- **Calibración:** los pesos de clase **inflan** la probabilidad (43,5 % predicha frente a 39,2 % real). Se corrige restando ln(1,277/0,822) ≈ 0,44 al logit; el AUC y el orden de los estudiantes no cambian.

![Odds ratios con IC tradicional y BCa, y distribución bootstrap](img/s3/fig_s3_bootstrap_or.png)

![Diagnóstico: residuos de devianza, residuos agrupados y distancia de Cook](img/s3/fig_s3_diagnostico.png)

### IV.5.5 Parte 3: ¿cambia algo la estrategia de imputación?

| Modelo | Eliminación | Media | Regresión |
|---|---|---|---|
| M3 final: AUC test | 0,935 | 0,940 | 0,940 |
| M2 (usa la nota): OR de la nota | 0,56 | **0,83 (p = 0,26)** | 0,58 |
| Alerta del docente (usa admisión): OR de admisión | 0,79 | 0,78 | 0,79 |

- **El modelo final no usa variables imputadas**, así que media y regresión dan el mismo modelo; la eliminación entrena con un 23 % menos de estudiantes.
- **Donde la variable imputada sí entra**, la media produce **sesgo de atenuación**: el OR de la nota se acerca a 1 y deja de ser significativo.
- **Si los faltantes fueran MNAR** (faltan más las notas bajas): la eliminación y la media sesgan la nota media en +1,24 puntos; la regresión en dos partes, en +0,01.

> 🎯 **En tu proyecto:** la conclusión para el informe es "la estrategia de imputación casi no cambia el modelo final porque sus predictores no tienen faltantes, pero la imputación por la media sesga los modelos que sí usan la nota; recomendamos la regresión acotada estimada solo con el entrenamiento".

### IV.5.6 Los términos nuevos de tu S3, explicados desde cero

| Término | Qué es, en simple | En tu S3 |
|---|---|---|
| **Partición estratificada** | Dividir los datos en entrenamiento y prueba manteniendo la misma proporción de cada clase en ambos | 39,1 % de abandono en train y en test |
| **Fuga de información (data leakage)** | Usar, al entrenar, información que proviene del conjunto de prueba. Infla artificialmente el desempeño | Las medias y los imputadores se calculan solo con el train |
| **Estandarizar** | Restar la media y dividir por la DE, para que cada variable quede en "unidades de desviación estándar" | El OR de las aprobadas es "por cada 3,2 asignaturas más" |
| **Ponderación de clases** | Dar más peso a la clase menos frecuente para que el modelo no la ignore. Peso = n / (2 · n de la clase) | 1,277 al abandono y 0,822 a los titulados |
| **Regresión logística ponderada** | La misma regresión logística, pero cada observación cuenta según su peso al estimar los β | `sm.GLM(..., family=Binomial(), var_weights=w)` |
| **Errores estándar robustos (sándwich, HC0)** | Errores estándar que no dependen de que el modelo de varianza sea exacto. Son los adecuados cuando hay pesos | Los IC "tradicionales" de los OR |
| **Logit y odds** | Odds = p / (1 − p). Logit = ln(odds). La regresión logística es lineal en el logit | Odds 1 = 50 % de probabilidad |
| **AIC (criterio de información de Akaike)** | −2·log-verosimilitud + 2·k. Premia el ajuste y castiga cada parámetro. Menor es mejor | M2: 1.632 |
| **BIC (criterio bayesiano)** | Igual que el AIC, pero castiga cada parámetro con ln(n) en vez de 2. Con n = 2.541, castiga casi 4 veces más, así que elige modelos más chicos | M3: 7 variables |
| **Stepwise bidireccional** | Selección automática: en cada paso prueba agregar o quitar una variable y se queda con el cambio que más baja el criterio. Se detiene cuando ningún cambio mejora | 13 pasos con AIC, 7 con BIC |
| **Parsimonia** | A igual desempeño, preferir el modelo más simple | M3 en vez de M2 |
| **Pseudo-R² de McFadden** | 1 − log-verosimilitud del modelo / log-verosimilitud del modelo sin variables. No es un % de varianza explicada; 0,2–0,4 ya es buen ajuste | M1: 0,40 · M3: 0,53 |
| **VIF (factor de inflación de la varianza)** | Cuánto se infla la varianza de un β por la correlación con las otras variables. VIF = 1/(1 − R²ⱼ). Sobre 5–10 es problema | Máximo 4,2 en M3; 22,5 en M2 |
| **Box-Tidwell** | Prueba de linealidad en el logit: agrega x·ln(x) al modelo; si su coeficiente es significativo, la relación no es lineal | Inscritas, p = 0,007 |
| **Distancia de Cook** | Cuánto cambian todos los β al quitar una observación. Umbral clásico 1; umbral exigente 4/n | Máximo 0,023 |
| **Residuo de devianza** | La contribución de cada observación a la falta de ajuste, con signo. En respuestas 0/1 siempre forma dos "bandas" | Figura de diagnóstico |
| **Residuos agrupados** | Se agrupan los estudiantes por su probabilidad predicha y se compara el promedio real con el predicho. Si caen dentro de ±2 EE, el modelo está bien calibrado | 18 de 20 grupos dentro tras corregir los pesos |
| **Calibración** | Que las probabilidades predichas coincidan con las frecuencias reales | Predicha 43,5 % → corregida 39,1 % |
| **Separación (casi) completa** | Cuando una combinación de variables predice casi perfectamente la clase, los β se disparan y se vuelven muy sensibles a pocos casos | Al quitar 25 influyentes los OR cambian mucho |
| **Matriz de confusión** | Tabla de 2×2 con verdaderos y falsos positivos y negativos | Train y test de los 3 modelos |
| **Accuracy (exactitud)** | % de predicciones correctas | M3: 0,878 |
| **Precision (precisión)** | De los que el modelo marca como "abandono", qué % realmente abandona | M3: 0,829 |
| **Recall (sensibilidad)** | De los que realmente abandonan, qué % detecta el modelo. Es la métrica clave en una alerta temprana | M3: 0,866 |
| **F1-score** | Media armónica de precisión y recall | M3: 0,847 |
| **Umbral de clasificación** | La probabilidad a partir de la cual se dice "abandona". Por defecto 0,5; se puede mover según cuántas alertas se pueden atender | 0,5 sobre el modelo ponderado |
| **Curva ROC** | Gráfico de la tasa de verdaderos positivos (recall) contra la de falsos positivos para todos los umbrales posibles | Figura ROC |
| **AUC** | Área bajo la curva ROC: probabilidad de que el modelo le asigne más riesgo a un desertor que a un titulado elegidos al azar. 0,5 = azar, 1 = perfecto | 0,940 |
| **IC bootstrap del AUC** | Se remuestrea el conjunto de test 2.000 veces y se calcula el AUC en cada una | [0,923; 0,955] |
| **Comparación pareada** | Se usan **las mismas** remuestras para dos modelos y se mira la distribución de la diferencia; si su IC incluye 0, empatan | M3 − M2: [−0,004; 0,003] |
| **Validación cruzada estratificada (k = 5)** | Dividir el train en 5 partes con la misma proporción de clases, entrenar con 4 y evaluar con 1, cinco veces | AUC 0,925 ± 0,013 |
| **Bootstrap de coeficientes** | Remuestrear las filas del train, reajustar el modelo y guardar los β, miles de veces. Da IC sin suponer normalidad | 2.000 remuestras |
| **Parámetro inestable** | En esta S3: IC bootstrap que incluye 0, signo que cambia en más del 5 % de las remuestras o IC bootstrap más de un 20 % más ancho que el tradicional | Ninguno |
| **IRLS** | Mínimos cuadrados ponderados iterativos: el algoritmo con que se ajusta una regresión logística. Lo usamos a mano para que el bootstrap fuera rápido | Coincide con statsmodels |
| **Imputación acotada** | Recortar las predicciones de la imputación al rango válido de la variable | Nota en 0–20 |
| **Regresión en dos partes** | Un modelo para "¿es cero?" y otro para el valor cuando no es cero | Nota 0 si hay 0 aprobadas |
| **Breusch-Pagan** | Prueba de heterocedasticidad: ¿la varianza de los residuos cambia con los predictores? | p < 0,001 en ambos imputadores |
| **RMSE** | Raíz del error cuadrático medio: el error típico de una predicción, en las unidades de la variable | Nota: 1,08 puntos |
| **Sesgo de atenuación** | Cuando los valores imputados son poco variables (como la media), la relación con otras variables se debilita y los coeficientes se acercan a 0 (OR hacia 1) | OR de la nota 0,83 con la media |
| **Causalidad inversa** | Cuando el "efecto" puede ser la causa: quien ya decidió abandonar deja de pagar | Aranceles atrasados |

---
# PARTE V · Las evaluaciones explicadas

**Regla de oro del curso:** *las evaluaciones no son independientes*. La S2 se construye sobre los resultados de la S1, y la S3 sobre los de la S1 y la S2. Si no se usan explícitamente los resultados anteriores, **no se puede obtener la nota máxima**, aunque el resto esté técnicamente perfecto.

```mermaid
flowchart LR
    S1["<b>S1</b> · Describir e inferir<br/>parámetros, IC, pruebas,<br/>correlaciones, outliers,<br/>faltantes"] -->|"IC a validar<br/>pruebas a validar<br/>correlaciones a validar<br/>parámetros para Monte Carlo"| S2["<b>S2</b> · Validar<br/>bootstrap, permutación,<br/>Monte Carlo, robustez"]
    S2 -->|"parámetros robustos<br/>correlaciones estables<br/>observaciones influyentes<br/>recomendaciones"| S3["<b>S3</b> · Predecir y comunicar<br/>imputación, logística,<br/>bootstrap del modelo,<br/>informe + video"]
    S1 -->|"análisis de faltantes<br/>matriz de correlaciones<br/>outliers"| S3
```

**Ejemplos resueltos del profesor** (dataset *Give Me Some Credit*), en `Repo profesor - MCDI501-202683/03-evaluaciones/`. **Revísalos antes de cada entrega:**

| Evaluación | PDF de ejemplo | Notebook |
|---|---|---|
| Formativa 1 | [Formativa1_GiveMeSomeCredit.pdf](<Repo profesor - MCDI501-202683/03-evaluaciones/formativa-1-eda-inferencia/Formativa1_GiveMeSomeCredit.pdf>) | [ipynb](<Repo profesor - MCDI501-202683/03-evaluaciones/formativa-1-eda-inferencia/Formativa1_GiveMeSomeCredit_Codigo.ipynb>) |
| Sumativa 1 | [Sumativa01-ejemplo.pdf](<Repo profesor - MCDI501-202683/03-evaluaciones/sumativa-1-analisis-exploratorio-inferencial/Sumativa01-ejemplo_MCDI501_Give-me-some-credit.pdf>) | [ipynb](<Repo profesor - MCDI501-202683/03-evaluaciones/sumativa-1-analisis-exploratorio-inferencial/Sumativa1_GiveMeSomeCredit_Codigo.ipynb>) |
| Sumativa 2 | [Sumativa02-ejemplo.pdf](<Repo profesor - MCDI501-202683/03-evaluaciones/Sumativa-2-validacion-simulacion-remuestreo/Sumativa02-ejemplo_MCDI501_Give-me-some-credit.pdf>) | [ipynb](<Repo profesor - MCDI501-202683/03-evaluaciones/Sumativa-2-validacion-simulacion-remuestreo/Sumativa2_GiveMeSomeCredit_Codigo.ipynb>) |

Las **plantillas** de informe (Word y LaTeX) para todas las evaluaciones están en `Repo profesor - MCDI501-202683/04-plantillas/`.

---

## V.1 Formativa 1 · Informe 1 (0 %, 99 pts)

- **Vence:** domingo 13 de diciembre a las 23:59. El docente recomendó entregarla en la semana 1 para recibir retroalimentación a tiempo.
- **Modalidad:** grupal (3–4 personas), en PDF, en dos etapas: **(1)** entrega del trabajo y **(2)** publicación en el foro y comentario a **al menos 2** publicaciones de otros grupos.
- **Evalúa:** RA1 / ID 1.1 (y, según la rúbrica, también ID 1.2–1.4).

**Qué hay que hacer:**

1. Revisar los datasets disponibles en la plataforma.
2. Elegir uno en grupo, de un contexto real (salud, educación, medioambiente o industria).
3. Reconocer las variables que lo componen.
4. Clasificarlas por tipo y describir las posibles relaciones entre ellas.
5. Elaborar una **ficha descriptiva** con el problema, las variables, sus tipos y las relaciones preliminares.
6. Publicar en el foro y comentar 2 trabajos de otros grupos.

| Criterio | Pts | Excelente (puntaje máximo) | Bueno | Deficiente | No cumple |
|---|---|---|---|---|---|
| Estadística descriptiva (ID 1.2) | 15 | Medidas de tendencia central, dispersión y gráficos pertinentes, completos y correctos | Leves imprecisiones en las medidas o los gráficos (10) | Parcial o con errores relevantes (5) | No aplica o es incorrecta (0) |
| Estimación puntual e IC (ID 1.3) | 15 | Correcta y con interpretación adecuada de los parámetros | Interpretación general (10) | Incompleta o con errores (5) | No aplica (0) |
| Pruebas de hipótesis (ID 1.4) | 15 | Procedimiento adecuado al tipo de variable y α, interpretación coherente | Leves imprecisiones (10) | Incorrecta o incompleta (5) | No aplica (0) |
| Documentación | 15 | Clara, ordenada, completa y trazable | Menos detalle (10) | Incompleta o poco clara (5) | No documenta (0) |
| Interpretación preliminar | 15 | Clara y coherente, vinculada al problema de decisión | General (10) | Superficial (5) | No interpreta (0) |
| Presentación formal | 15 | Bien estructurada, redacción formal, lenguaje estadístico | Leves problemas (10) | Problemas relevantes (5) | No cumple el formato (0) |
| Participación en el foro | 9 | Aporte oportuno y ≥ 2 comentarios fundamentados que enriquecen la discusión | ≥ 2 comentarios de menor profundidad (6) | < 2 comentarios o superficiales (3) | No publica o no comenta (0) |

---

## V.2 Sumativa 1 · Informe técnico de avance (20 %, 90 pts) ✅ entregada

- **Venció:** miércoles 2 de diciembre a las 23:59. **La retroalimentación ya está en Canvas** (anuncio del 5 de diciembre): úsala en la S2 y la S3.
- **Entrega:** PDF de máximo 8 páginas sin anexos, notebook `.ipynb` documentado y enlace a GitHub.
- **Evalúa:** RA1 / ID 1.2, 1.3 y 1.4.

**Qué se pedía** (resumen de las instrucciones):

| Sección | Contenido exigido |
|---|---|
| 1. Preparación y carga | Cargar en Python; verificar estructura y tipos; documentar faltantes, duplicados e inconsistencias; limpieza básica; reporte de calidad |
| 2. EDA | Numéricas: tendencia central, dispersión y gráficos. Categóricas: frecuencias absolutas y relativas con gráficos. **Análisis bivariado** con correlaciones y visualizaciones, interpretado en contexto |
| 3. Estimación | **≥ 3 variables numéricas**: estimación puntual + **IC 95 %**, con interpretación, justificación del método y limitaciones |
| 4. Pruebas de hipótesis | **≥ 2 pruebas**: H₀ y H₁, α justificado, supuestos verificados, ejecución, interpretación e implicancias prácticas |
| 5. Informe | Introducción, métodos, resultados, interpretaciones preliminares y **próximos pasos** |

| Criterio | Pts | Excelente | Bueno (10) | Deficiente (5) | No cumple (0) |
|---|---|---|---|---|---|
| Estadística descriptiva (ID 1.2) | 15 | Completa y correcta, con gráficos pertinentes | Leves imprecisiones | No aplica o es incorrecta *(el texto de Canvas está desordenado en este criterio)* | — |
| Estimación puntual e IC (ID 1.3) | 15 | Correcta, con interpretación adecuada de los parámetros | Interpretación general | Incompleta o con errores conceptuales | No aplica |
| Pruebas de hipótesis (ID 1.4) | 15 | Procedimiento adecuado, interpretación coherente | Leves imprecisiones | Incorrecta o incompleta | No aplica |
| Documentación | 15 | Trazable, clara y completa | Menos detalle | Incompleta | No documenta |
| Interpretación preliminar | 15 | Vinculada al problema de decisión | General | Superficial | No interpreta |
| Presentación formal | 15 | Estructura, redacción y formato completos | Leves problemas | Problemas relevantes | No cumple |

> 🎯 **Lo que tu grupo hizo en la S1** (`mcdi501-desercion-estudiantil/report/informe.md` y `sumativa-1/`): describieron el estado académico de los 4.424 estudiantes, compararon las asignaturas aprobadas en el 1.er semestre entre desertores y titulados y estimaron con IC 95 % la **nota de admisión media, la edad media al ingreso, la nota media del 1.er semestre y la proporción de abandono**. Estos son los parámetros que la S2 validó. **El detalle completo, con números y figuras, está en la [Parte IV](#iv2-sumativa-1-describir-e-inferir-entregada-el-2-de-diciembre).**

---

## V.3 Sumativa 2 · Informe 3: validación, simulación y remuestreo (20 %, 87 pts) ✅ entregada

- **Venció:** miércoles 9 de diciembre a las 23:59. ✅ **Tu grupo la entregó**: informe en `sumativa-2/informe/informe_s2.pdf`, notebook `sumativa-2/Sumativa2_Validacion_Remuestreo.ipynb` y reporte `sumativa-2/resultados_validados.md`. Cómo se resolvió cada criterio está en la [Parte IV](#iv3-sumativa-2-validar-con-simulación-y-remuestreo-entregada).
- **Entrega:** PDF de **máximo 7 páginas**, notebook `.ipynb` documentado y **repositorio de GitHub con carpetas `S1` y `S2` y un archivo de resultados validados**.
- **Evalúa:** RA2 / ID 2.1, 2.2 y 2.3.
- ⚠️ **Todo debe construirse sobre los resultados propios de la S1**: sus parámetros, IC, pruebas de hipótesis y correlaciones.

```mermaid
flowchart TD
    S1R["Resultados de tu S1"] --> A["<b>1 · Bootstrap de IC</b> (18 pts)<br/>≥ 3 parámetros · ≥ 10.000 remuestras<br/>IC percentil + BCa · histograma<br/>comparar con IC clásico"]
    S1R --> B["<b>2 · Permutación</b> (15 pts)<br/>≥ 1 prueba de la S1 · ≥ 10.000 permutaciones<br/>p de permutación vs p paramétrico"]
    S1R --> C["<b>3 · Correlaciones</b> (6 pts)<br/>3–5 correlaciones · IC bootstrap 95%<br/>¿incluye 0? ¿variabilidad?"]
    S1R --> D["<b>4 · Monte Carlo</b> (24 pts) ⭐ el que más vale<br/>solo parámetros de la S1 · ≥ 10.000 iteraciones<br/>convergencia · estadísticos · interpretación"]
    S1R --> E["<b>5 · Robustez</b> (15 pts)<br/>outliers + supuestos · jackknife/bootstrap/<br/>distribuciones alternativas · síntesis crítica"]
    A & B & C & D & E --> F["<b>6 · Reporte para la S3</b> (9 pts)<br/>parámetros robustos · correlaciones estables<br/>observaciones influyentes · recomendaciones"]
```

### Rúbrica completa

| Criterio | Pts | Excelente (puntaje máximo) | Bueno | Deficiente | No cumple |
|---|---|---|---|---|---|
| **Bootstrap de IC** | 18 | ≥ 10.000 remuestras, IC **percentil y BCa**, **comparación sistemática** con los IC clásicos de la S1, visualización, **análisis crítico de discrepancias y supuestos** | Implementa y compara con análisis parcial (12) | Incompleto o con errores (6) | No implementa o no valida los IC de la S1 (0) |
| **Permutación** | 15 | ≥ 10.000 permutaciones, compara los valores p con la S1, **visualiza la distribución** y discute la robustez | Implementa y compara con interpretación limitada (10) | Incompleto o con errores (5) | No lo hace (0) |
| **Correlaciones** | 6 | IC bootstrap de las correlaciones relevantes, identifica estabilidad o inestabilidad, visualizaciones claras | Análisis parcial (4) | Limitado (2) | No lo hace (0) |
| **Monte Carlo** | **24** | **Diseño basado en parámetros de la S1**, ≥ 10.000 iteraciones, **verifica convergencia**, analiza e **interpreta en el contexto** del problema | Implementación adecuada con interpretación incompleta (16) | Poco justificada o con errores (8) | No implementa o no usa la S1 (0) |
| **Robustez** | 15 | Evalúa rigurosamente la sensibilidad a **outliers y supuestos**, identifica resultados robustos y sensibles y da **recomendaciones para la S3** | Análisis parcial (10) | Limitado (5) | No lo hace (0) |
| **Documentación** | 9 | Documenta resultados validados, parámetros robustos, correlaciones estables, **outliers influyentes** y recomendaciones para la S3 | General o incompleta (6) | Insuficiente (3) | No prepara insumos para la S3 (0) |

### ✅ Checklist de la S2 (sirve como referencia de lo que se evaluó)

- [ ] El notebook corre **de principio a fin sin errores** (*Restart & Run All*).
- [ ] Hay una semilla fija documentada (`rng = np.random.default_rng(42)`).
- [ ] Cada sección **cita el resultado de la S1** que valida ("En la S1 se estimó X = …, IC 95 % [a; b]").
- [ ] **Bootstrap:** 3 parámetros o más, B = 10.000, percentil + BCa, histograma con las líneas del IC y una **tabla comparativa** (clásico / percentil / BCa / ancho / ¿coinciden?).
- [ ] **Permutación:** estadístico observado, 10.000 permutaciones, histograma de la distribución nula con la línea del observado, p de permutación frente a p paramétrico y la decisión en ambos.
- [ ] **Correlaciones:** 3 a 5, IC bootstrap BCa (remuestreando pares), histogramas y clasificación como estable o inestable.
- [ ] **Monte Carlo:** escenario justificado en contexto, parámetros **solo de la S1**, N ≥ 10.000, **gráfico de convergencia**, error estándar de Monte Carlo, percentiles y probabilidades de interés, e interpretación orientada a una decisión.
- [ ] **Robustez:** con y sin outliers, jackknife (observaciones influyentes), distribución alternativa o prueba no paramétrica, y una tabla de **conclusión robusta / sensible**.
- [ ] **Reporte para la S3:** un archivo en el repositorio (por ejemplo `S2/resultados_validados.md` o `.csv`).
- [ ] El repositorio tiene las carpetas `S1/` y `S2/`.
- [ ] El PDF tiene ≤ 7 páginas.

**Tabla tipo para el informe:**

| Parámetro (S1) | Estimación | IC clásico (S1) | IC bootstrap percentil | IC bootstrap BCa | ¿Concuerdan? | Comentario |
|---|---|---|---|---|---|---|
| Nota de admisión media | … | … | … | … | Sí/No | … |
| Edad media al ingreso | … | … | … | … | … | Asimétrica: revisar BCa |
| Nota media del 1.er semestre | … | … | … | … | … | … |
| Proporción de abandono | 39,1 % | [37,5 %; 40,7 %] | … | … | … | … |

---

## V.4 Formativa 2 · Informe 4: práctica de modelamiento (0 %, 96 pts)

- **Vence:** domingo 13 de diciembre a las 23:59. **Es un ensayo de la S3**: hacerla bien ahorra trabajo después.
- **Entrega:** notebook `.ipynb` ejecutable con código, visualizaciones y síntesis en Markdown. Hay plantilla: `Semana 3 - Fase 3-4/f3_s03_template_formativa2.ipynb`.
- **Evalúa:** RA3 / ID 3.1 y 3.2.

| Parte | Qué hacer |
|---|---|
| 1. Preparación | Cargar los datos; **documentar los hallazgos de la S1** (correlaciones con y, faltantes, outliers) y **de la S2** (correlaciones estables, parámetros robustos); tratar los faltantes (eliminación o imputación simple, justificada); **train 70 % / test 30 %**; estandarizar |
| 2. Regresión logística | Elegir **3–5 predictores** justificados con la S1 y la S2; ajustar; resumen del modelo; interpretar **coeficientes, OR y significancia**; calcular el **VIF** |
| 3. Desempeño | Predicciones en test; **matriz de confusión**; accuracy, precision, recall y F1 interpretados en contexto; **curva ROC + AUC** |
| 4. Síntesis | Markdown de máximo 1 página: cómo se integraron S1 y S2, evaluación del modelo y mejoras para la S3 |

| Criterio | Pts | Excelente | Bueno | Deficiente | No cumple |
|---|---|---|---|---|---|
| Preparación de datos | 21 | Carga correcta, referencia explícita a S1 y S2, tratamiento justificado, partición correcta | Referencias parciales (14) | Incompleta (7) | No usa S1/S2 (0) |
| Regresión logística | 30 | Variables justificadas con S1/S2, ajuste correcto, coeficientes, OR y significancia interpretados en contexto | Interpretación general (20) | Errores conceptuales (10) | No ajusta o no justifica (0) |
| Desempeño predictivo | 30 | Métricas correctas, matriz de confusión y ROC visualizadas, AUC interpretado en contexto | Interpretación poco profunda (20) | Errores o incompleto (10) | No evalúa (0) |
| Síntesis y reflexión | 15 | Integra S1 y S2, evaluación crítica, mejoras pertinentes para la S3 | Integración parcial (10) | Superficial (5) | No presenta (0) |

---

## V.5 Sumativa 3 · Cierre y comunicación del proyecto (60 %, 108 pts) 🔴

- **Vence:** domingo 13 de diciembre a las 23:59.
- **Entregables** (según la plantilla del profesor): **informe final en PDF de máximo 10 páginas**, **notebook maestro `.ipynb`**, **presentación de 10 minutos** (video o en vivo) y **repositorio de GitHub completo**. Bibliografía en **formato APA 7**.
- **Evalúa:** RA1 + RA2 + RA3 integrados.
- ⚠️ La descripción de Canvas está vacía. Las instrucciones salen de la rúbrica y de la plantilla `Repo profesor - MCDI501-202683/04-plantillas/latex/sumativa-3-modelamiento-predictivo-integrado/`.

```mermaid
flowchart TD
    P1["<b>Parte 1 · Datos faltantes</b> (21 pts)<br/>1a Resumir faltantes de la S1 (% y patrón MCAR/MAR/MNAR)<br/>1b Imputar por regresión lineal múltiple (3–5 predictores de la S1/S2)<br/>1c Comparar: eliminación vs imputación simple vs regresión"] --> P2
    P2["<b>Parte 2 · Regresión logística</b> (30 + 30 pts)<br/>2a Preparación: 70/30, outliers de la S1, estandarizar, codificar<br/>2b <b>3 modelos</b>: ① correlaciones S1 validadas en S2 · ② stepwise · ③ AIC/BIC<br/>2c <b>Bootstrap</b> del mejor modelo: IC de coeficientes y OR vs IC tradicionales<br/>2d Diagnóstico: VIF, linealidad en el logit, influyentes, residuos<br/>2e Desempeño de los 3: matrices (train y test), métricas, ROC/AUC → elegir el final"] --> P3
    P3["<b>Parte 3 · Impacto de la imputación</b> (9 pts)<br/>Modelo final × 3 datasets: n, coeficientes, IC, AUC, accuracy<br/>¿cambian las conclusiones?"] --> P4
    P4["<b>Parte 4 · Informe final</b> (9 pts)<br/>Resumen ejecutivo · intro · metodología · resultados · discusión<br/>narrativa explícita S1 → S2 → S3"] --> P5
    P5["<b>Parte 5 · Presentación</b> (9 pts)<br/>10 min · todo el grupo participa"]
```

| Criterio | Pts | Excelente (puntaje máximo) | Bueno | Deficiente | No cumple |
|---|---|---|---|---|---|
| **Imputación** (Parte 1) | 21 | Usa explícitamente el análisis de faltantes de la S1, implementa **imputación por regresión** correctamente, **compara las tres estrategias** y justifica con solidez | Comparación o justificación parcial (14) | Superficial o débilmente conectada a la S1 (7) | No usa la S1 o no imputa adecuadamente (0) |
| **Regresión logística** (Parte 2) | 30 | Construye **los tres modelos**, selección informada por S1 y S2, interpretación rigurosa de coeficientes y OR, decisión final fundamentada | Interpretación general (20) | Incompleto o con errores (10) | No construye los modelos o no usa S1/S2 (0) |
| **Estabilidad y bootstrap del modelo** | 30 | Bootstrap del modelo elegido, **IC bootstrap de coeficientes y OR**, identifica **parámetros inestables**, compara con los IC tradicionales | Análisis parcial (20) | Incompleto (10) | No aplica bootstrap (0) |
| **Impacto de la imputación** (Parte 3) | 9 | Compara sistemáticamente los 3 datasets en coeficientes, IC y desempeño, con recomendaciones | General (6) | Limitado (3) | No lo hace (0) |
| **Informe final** (Parte 4) | 9 | Cohesivo, **narrativa clara S1 → S2 → S3**, conclusiones accionables | Integración parcial (6) | Poco cohesivo (3) | Incompleto (0) |
| **Presentación** (Parte 5) | 9 | Clara y sintética en 10 minutos, progresión S1-S2-S3 explícita, **todo el grupo participa de forma equitativa**, precisión técnica y buen manejo del tiempo | Menos profundidad o participación desigual (6) | Fragmentada (3) | No presenta (0) |

> 📌 La plantilla del profesor asigna 6 pts a la presentación y Canvas le asigna 9. **Manda Canvas** (total 108).

### ✅ Checklist de la S3

- [ ] Hay una sección "Conexión con S1 y S2" al inicio de cada parte, aplicando las **6 recomendaciones de la S2** ([IV.4](#iv4-de-la-s2-a-la-s3-cómo-usar-lo-aprendido)).
- [ ] La nota = 0 del 1.er semestre está codificada como "sin nota" (indicador aparte), no como calificación.
- [ ] Solo una de las dos variables de aprobadas (1.º o 2.º semestre), o regularización. Variables macroeconómicas descartadas (inflación inestable).
- [ ] IC bootstrap del AUC y validación cruzada **estratificada** ([III.8.3](#iii83-incertidumbre-de-las-métricas-ic-bootstrap-y-cv-estratificada)).
- [ ] Faltantes: tabla con el % por variable y el patrón (en tu caso **MCAR artificial al 12 %**).
- [ ] Imputación por regresión: predictores elegidos según la matriz de correlaciones de la S1 y la estabilidad de la S2, supuestos verificados, R²/RMSE del modelo imputador y número de valores imputados.
- [ ] Comparación de 3 datasets: n, distribuciones (histogramas superpuestos) y correlaciones preservadas. **Ventaja de tu grupo:** pueden calcular el error de imputación real.
- [ ] 3 modelos logísticos con una tabla de variables, β y OR para cada uno.
- [ ] Bootstrap de los coeficientes del mejor modelo, con una tabla: IC tradicional frente a IC bootstrap y si es estable.
- [ ] VIF < 5 o problema documentado; observaciones influyentes (Cook).
- [ ] Matrices de confusión en **train y test** y métricas de los 3 modelos en una sola tabla, con las curvas ROC en un mismo gráfico.
- [ ] Justificación del modelo final (AUC, recall, parsimonia e interpretabilidad).
- [ ] El modelo final ajustado con los 3 datasets (eliminación, simple, regresión) en una tabla comparativa.
- [ ] Informe ≤ 10 páginas con resumen ejecutivo y bibliografía APA 7.
- [ ] Video de 10 minutos en que hablan todos los integrantes.
- [ ] Repositorio completo y ordenado (S1, S2, S3, datos, README).

---
# PARTE VI · Información del curso, recursos y anuncios

## VI.1 Contactos y espacios

| Rol | Persona | Contacto / detalle |
|---|---|---|
| Docente de las sesiones | Jean Paul Maidana González | Por Canvas (mensajería) y en las sesiones sincrónicas. Horario de atención: 10:00–12:00 |
| Secretario académico | Paolo Herrera | paolo.herrera@unab.cl |
| Tutora de plataforma (problemas con Canvas) | Consuelo Parga | tutoriaonline70@unab.cl. **Siempre incluir: programa, nombre del curso, código/NRC y una captura de pantalla** |

**Espacios en Canvas:**

- **Foro de presentación:** para conocerse.
- **Foro de consultas:** dudas permanentes, abiertas a todo el curso.
- **Sala Virtual (Zoom):** sesiones en vivo, que quedan **grabadas**.
- **Mensajería:** correo interno de Canvas.

**Trámites obligatorios:**

- ✅ Completar el **Compromiso de Integridad Académica** (botón en la bienvenida) antes de empezar.
- ✅ Inscribirse en el **grupo de trabajo** desde *Canvas → Personas → Grupos*. Es obligatorio y no hacerlo puede afectar la nota de las evaluaciones grupales.

## VI.2 Sesiones sincrónicas

| Sesión | Fecha | Hora (Chile) | Material |
|---|---|---|---|
| 1 | martes 24 de noviembre | 20:30 | [Diapositiva-Semana01.pdf](<Semana 1 - Fases 0-2/Diapositiva-Semana01.pdf>) + GitHub con plantillas |
| 2 | martes 1 de diciembre | 20:30 | [Semana02_MCDI501.pdf](<Repo profesor - MCDI501-202683/02-diapositivas/Semana02_MCDI501.pdf>) · Zoom ID 873 3788 8920, código 482965 |
| **3** | **miércoles 9 de diciembre** (movida por el festivo del 8) | **21:00** | Link en la Sala Virtual |

Formato de las sesiones: se comparte la ruta de aprendizaje, se refuerzan los contenidos y se resuelven dudas. Conviene revisar los recursos antes para llegar con preguntas.

## VI.3 Anuncios (del más reciente al más antiguo)

| Fecha | De | Resumen |
|---|---|---|
| 7 dic | Tutora | Comienza la **3.ª y última semana**: Formativa 2 y Sumativa 3. Consultar con anticipación |
| 5 dic | Docente | La sesión 3 pasa al **miércoles 9 de diciembre a las 21:00** (el martes 8 es festivo). **La retroalimentación de la S1 ya está en Canvas** |
| 4 dic | Director MCDI (Danilo Leal) | Invitación al conversatorio **"IA, industria y formación de talento avanzado"** (convenio UNAB–CENIA): **15 de diciembre, 10:30–12:00**, presencial (sala 207, Campus Antonio Varas, Providencia) y online. Requiere inscripción. Zoom: `https://unab-cl.zoom.us/j/82748299795` |
| 4 dic | Tutora | Cierre de la semana 2: recordatorio de la Sumativa 2 |
| 1 dic | Docente | Sesión 2, martes 1 de diciembre a las 20:30 (link en la Sala Virtual) |
| 30 nov | Tutora | Inicio de la semana 2 (Sumativa 2). **Inscribirse en los grupos** (Personas → Grupos) |
| 27 nov | Tutora | Cierre de la semana 1. Insiste en inscribirse en los grupos |
| 25 nov | Tutora | Al escribir a tutoría, incluir programa, curso y código/NRC |
| 25 nov | Docente | Material de la sesión 1 (diapositivas + GitHub con plantillas). Formativa 1: idealmente entregarla el viernes de la semana 1. **Sumativa 1: miércoles 2 de diciembre a las 23:59** |
| 24 nov | Docente | Primera sesión, martes 24 de noviembre a las 20:30 |

## VI.4 Mapa de archivos locales del curso

```
MCDI501/
├── MCDI501_contenido_canvas.md            ← ESTA GUÍA
├── img/                                   ← gráficos de esta guía
├── Semana 1 - Fases 0-2/                  ← apuntes PDF + tutoriales de la Unidad 1
├── Semana 2 - Fase 3/                     ← apuntes PDF + tutoriales de la Unidad 2
├── Semana 3 - Fase 3-4/                   ← apuntes PDF + tutoriales de la Unidad 3
├── Repo profesor - MCDI501-202683/
│   ├── 01-apuntes/                        ← apuntes en formato notebook (ejecutables)
│   ├── 02-diapositivas/                   ← slides de las sesiones
│   ├── 03-evaluaciones/                   ← ⭐ ejemplos resueltos (Give Me Some Credit)
│   └── 04-plantillas/                     ← plantillas Word y LaTeX de cada informe
└── mcdi501-desercion-estudiantil/         ← repositorio de TU GRUPO
    ├── data/raw/                          ← CSV original de UCI + CHECKSUMS.txt
    ├── data/processed/                    ← estudiantes_mcar.csv + valores_originales_mcar.csv (para la S3)
    ├── docs/diccionario_variables.md
    ├── formativa-1/                       ← notebook + figuras F1
    ├── sumativa-1/  report/               ← notebook S1 + informe S1 (informe.md / .pdf)
    ├── sumativa-2/                        ← notebook S2, figuras fig_s2_*, resultados/*.csv,
    │                                        resultados_validados.md, informe/informe_s2.pdf
    └── README.md
```

---

# Apéndice A · Chuleta de Python

```python
# ---------- Importaciones típicas ----------
import numpy as np, pandas as pd, matplotlib.pyplot as plt, seaborn as sns
from scipy import stats
import statsmodels.api as sm
rng = np.random.default_rng(42)

# ---------- Carga y calidad ----------
df = pd.read_csv("data/raw/students_dropout_academic_success.csv", sep=";")
df.shape; df.info(); df.head()
df.isna().sum(); df.duplicated().sum()
df["Target"].value_counts(normalize=True)

# ---------- Descriptiva ----------
df.describe()                         # media, DE, min, cuartiles, max
df["x"].median(); df["x"].mode(); df["x"].skew(); df["x"].kurt()
q1, q3 = df["x"].quantile([.25, .75]); ric = q3 - q1
outliers = df[(df.x < q1 - 1.5*ric) | (df.x > q3 + 1.5*ric)]
df.groupby("desercion")["x"].agg(["mean", "median", "std", "count"])
pd.crosstab(df.a, df.b, normalize="index")
df.corr(numeric_only=True)            # Pearson; method="spearman" para Spearman

# ---------- IC ----------
stats.t.interval(0.95, len(x)-1, loc=x.mean(), scale=stats.sem(x))

# ---------- Pruebas ----------
stats.ttest_1samp(x, 120)
stats.ttest_ind(a, b, equal_var=False)       # Welch
stats.mannwhitneyu(a, b)
stats.chi2_contingency(pd.crosstab(df.a, df.b))
stats.shapiro(x); stats.levene(a, b)
from statsmodels.stats.proportion import proportions_ztest
proportions_ztest([x1, x2], [n1, n2])

# ---------- Simulación y remuestreo ----------
rng.normal(mu, sd, N); rng.binomial(n, p, N); rng.choice(x, len(x), replace=True)
stats.bootstrap((x,), np.mean, n_resamples=10_000, method="BCa", random_state=42)
stats.permutation_test((a, b), lambda u, v: u.mean() - v.mean(),
                       n_resamples=10_000, permutation_type="independent", random_state=42)
np.cumsum(sim) / np.arange(1, len(sim) + 1)   # convergencia

# ---------- Modelos ----------
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.metrics import classification_report, roc_auc_score, RocCurveDisplay, ConfusionMatrixDisplay
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=.3, stratify=y, random_state=42)
sm.Logit(y_tr, sm.add_constant(X_tr)).fit().summary()
np.exp(modelo.params)                 # odds ratios
```

---

# Apéndice B · Autoevaluación rápida

Intenta responder antes de abrir la respuesta. Si fallas en alguna, vuelve a la sección indicada.

<details><summary><b>1.</b> ¿Cuál es la diferencia entre parámetro y estimador?</summary>

El **parámetro** es el valor verdadero de la población: es fijo y desconocido (μ, p). El **estimador** se calcula con la muestra y cambia de una muestra a otra (x̄, p̂). → [I.5](#i5-inferencia-estadística-de-la-muestra-a-la-población)
</details>

<details><summary><b>2.</b> ¿Por qué en la edad conviene reportar la mediana?</summary>

Porque la edad es **asimétrica a la derecha**: unos pocos estudiantes mayores tiran la media hacia arriba. La mediana es robusta a esos valores. → [I.2](#i2-estadística-descriptiva-resumir-los-datos)
</details>

<details><summary><b>3.</b> ¿Qué significa un IC 95 % = [37,5 %; 40,7 %] para la tasa de deserción?</summary>

Que, con un 95 % de confianza, la tasa real está en ese rango. Técnicamente: el 95 % de los intervalos construidos con este método contendrían el valor verdadero. → [I.6](#i6-intervalos-de-confianza-ic)
</details>

<details><summary><b>4.</b> Obtuve p = 0,20. ¿Puedo decir que "no hay diferencia"?</summary>

**No.** Solo se puede decir que **no hay evidencia suficiente** para afirmar que existe una diferencia. No rechazar H₀ no prueba H₀. → [I.7](#i7-pruebas-de-hipótesis)
</details>

<details><summary><b>5.</b> ¿Qué dice la Ley de los Grandes Números y por qué importa para Monte Carlo?</summary>

Que el promedio de muchas repeticiones independientes converge al valor esperado verdadero. Monte Carlo es un promedio de simulaciones, así que con N grande su resultado se acerca al valor real. "Evaluar convergencia" es mostrarlo en un gráfico. → [II.3](#ii3-la-ley-de-los-grandes-números-lgn)
</details>

<details><summary><b>6.</b> ¿En qué se diferencian bootstrap y Monte Carlo?</summary>

Monte Carlo simula desde **distribuciones teóricas** con parámetros supuestos. El bootstrap **remuestrea tus datos reales con reemplazo**, sin suponer ninguna distribución. → [II.10](#ii10-resumen-de-la-unidad-2-qué-método-uso)
</details>

<details><summary><b>7.</b> ¿Cuándo prefiero el IC BCa sobre el IC percentil?</summary>

Cuando la distribución bootstrap es **asimétrica** o está **sesgada** (edad, correlaciones, muestras chicas). BCa corrige ambos problemas. → [II.5.3](#ii53-los-tipos-de-ic-bootstrap)
</details>

<details><summary><b>8.</b> El IC bootstrap de una correlación es [−0,02; 0,11]. ¿Qué concluyo?</summary>

Que incluye el 0, así que la correlación es **inestable**: no se puede afirmar que exista. No debería ser base para elegir variables en la S3. → [II.5.5](#ii55-bootstrap-para-correlaciones)
</details>

<details><summary><b>9.</b> ¿Para qué sirve un test de permutación?</summary>

Para comprobar si la diferencia entre grupos podría deberse al azar, **sin suponer normalidad**. Se mezclan las etiquetas miles de veces y se ve qué tan seguido sale una diferencia tan extrema como la observada. → [II.6](#ii6-test-de-permutación)
</details>

<details><summary><b>10.</b> Un coeficiente logístico vale β = 0,40. ¿Cómo se interpreta?</summary>

OR = e^0,40 ≈ 1,49. Por cada unidad adicional de la variable, las **odds** de desertar aumentan un 49 %, manteniendo constantes las demás variables. → [III.4.2](#iii42-odds-y-odds-ratio-cómo-interpretar-los-coeficientes)
</details>

<details><summary><b>11.</b> Mi modelo tiene un 61 % de accuracy. ¿Es bueno?</summary>

Probablemente no. Con un 60,9 % de titulados, un modelo que dice siempre "no deserta" ya obtiene un 61 %. Hay que mirar **recall, F1 y AUC**. → [III.5.2](#iii52-para-clasificación-y-binaria)
</details>

<details><summary><b>12.</b> ¿Por qué el escalador se ajusta solo con train?</summary>

Para evitar la **fuga de datos**. Si se usa información de test al preparar los datos, las métricas quedan infladas y no reflejan el desempeño real con datos nuevos. → [III.2](#iii2-preparación-de-datos-para-modelar)
</details>

<details><summary><b>13.</b> ¿Qué indica un VIF de 14?</summary>

**Multicolinealidad grave**: esa variable está muy correlacionada con otras predictoras y sus coeficientes son inestables. Conviene eliminarla o combinarla. → [III.3.4](#iii34-multicolinealidad-y-vif)
</details>

<details><summary><b>14.</b> ¿Cuántas iteraciones de Monte Carlo necesito para un error de ±0,5 pp con p ≈ 0,39?</summary>

N ≈ p(1−p)/ε² = 0,238/0,005² ≈ **9.500**, es decir, unas 10.000. Si se quiere que ±0,5 pp sea un margen al 95 % (y no un error estándar), se multiplica por 1,96² y da ≈ 36.600. → [II.4.5](#ii45-cuántas-iteraciones-convergencia-y-error-de-monte-carlo)
</details>

### Preguntas sobre tu proyecto

<details><summary><b>15.</b> Si la edad es tan asimétrica, ¿por qué el IC t de la edad media coincidió con el bootstrap BCa?</summary>

Por el TCL: con n = 3.630, la distribución de la **media** es casi simétrica (asimetría ≈ 1,99/√3.630 ≈ 0,03), aunque los **datos** no lo sean. Con muestras chicas no ocurre: con n = 20, el IC t de la edad cubrió solo el 90 %. → [IV.3.1](#iv31-bootstrap-eran-correctos-los-ic-de-la-s1)
</details>

<details><summary><b>16.</b> ¿Por qué solo el 45 % de las cohortes simuladas cae dentro del IC de la S1?</summary>

Porque el IC describe la incertidumbre de la **tasa promedio**, mientras que una cohorte concreta de 400 estudiantes agrega su propio azar (el 92 % de la varianza). Para planificar un año concreto se usa la banda de Monte Carlo (34–44 %), que funciona como un **intervalo de predicción**. → [IV.3.4](#iv34-monte-carlo-qué-tasas-de-abandono-puede-tener-una-cohorte)
</details>

<details><summary><b>17.</b> La diferencia de admisión tiene p < 0,001. ¿Es un buen predictor del abandono?</summary>

No mucho. El efecto es **pequeño** (d = −0,26; probabilidad de superioridad de 0,577) y la correlación es débil (ρ = −0,13). Es significativa por el n grande, pero discrimina poco. → [I.7.6](#i76-tamaño-del-efecto-cuánto-importa-la-diferencia)
</details>

<details><summary><b>18.</b> ¿Por qué no se pueden usar sin más los aranceles atrasados como "alerta temprana"?</summary>

Por la posible **causalidad inversa**: el atraso puede registrarse **después** de que el estudiante deja de asistir. Además, el RR depende de una celda pequeña (29 titulados con atraso). Hay que verificar cuándo se registra el dato. → [III.8.5](#iii85-fuga-de-datos-temporal-pensar-como-la-institución)
</details>

<details><summary><b>19.</b> ¿Qué harías con las 554 notas = 0 del primer semestre en la S3?</summary>

Crear un indicador `sin_nota_1sem` y tratar esos ceros como "sin nota" (NaN), no como calificación. Con los ceros, la media es 10,61 y la correlación con el abandono −0,52; sin ellos, 12,83 y −0,34. → [III.8.4](#iii84-variables-con-valores-especiales-la-nota--0)
</details>

---

*Guía elaborada el 8 de diciembre de 2026 a partir del contenido de Canvas, los apuntes, las plantillas y los ejemplos del curso MCDI501, más el trabajo del Grupo 6 (Formativa 1, Sumativa 1 y Sumativa 2). Actualizada tras la entrega de la Sumativa 2.*
