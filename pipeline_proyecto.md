# 📊 Laboratorio Final - Ingeniería de Datos

## 🎯 Objetivo

Construir un pipeline completo de datos simulando un caso real, aplicando conceptos de generación, almacenamiento, procesamiento, modelado, automatización y visualización.

---

## 🧠 Contexto del Problema

Se desea analizar el **rendimiento de estudiantes en exámenes**, considerando factores:

- Académicos
- Sociales
- Personales

El objetivo es identificar patrones y generar insights que permitan entender qué variables impactan el desempeño.

---

## 📦 Dataset Propuesto

Columnas:

- studied_hours  
- attendance (%)  
- parental_involvement (low / medium / high)  
- access_to_learning_resources (low / medium / high)  
- extracurricular_activities (yes / no)  
- sleep_hours  
- previous_scores (0–5)  
- motivation_level (low / medium / high)  
- internet_access (yes / no)  
- socioeconomic_level (1–5)  

---

## 🏗️ Arquitectura del Pipeline
Generación (Python + IA opcional)
↓
CSV (Google Drive)
↓
Databricks Bronze
↓
Silver (limpieza + validación)
↓
Gold (KPIs)
↓
Looker Studio (Dashboard)
↓
Automatización (GitHub Actions + Databricks Jobs)


---

## 🔷 Parte 1: Generación de Datos

### Requisitos:

- Generar tabla de hechos
- Incluir identificador único (`event_id`)
- Implementar lógica incremental o UUID

### Implementación:

- Script en Python
- Generación híbrida:
  - Lógica estadística (correlaciones)
  - IA opcional (Hugging Face)

### Campos adicionales recomendados:

- timestamp  
- batch_date  

---

## 🔷 Parte 2: Almacenamiento

### Requisitos:

- Guardar datos en CSV
- Ruta estable
- Acceso público

### Implementación:

- Guardar en Google Drive
- Compartir enlace público

---

## 🔷 Parte 3: Capa Bronze (Databricks)

### Requisitos:

- Leer CSV desde fuente externa
- Crear almacenamiento raw
- Manejar evolución de esquema

### Implementación:

- Lectura con Spark
- Guardado en formato Delta
- Uso de `mergeSchema`

---

## 🔷 Parte 4: Capa Silver

### Requisitos:

- Limpieza de datos
- Normalización
- Conversión de tipos
- Validación de calidad

### Implementación:

- trim / lower
- validaciones:
  - attendance <= 100
  - previous_scores <= 5
- eliminación de nulos

---

## 🔷 Parte 5: Capa Gold

### Requisitos:

- Crear métricas agregadas
- Mínimo 3 KPIs
- Uso de SQL

### KPIs sugeridos:

1. Promedio de notas por motivación  
2. Impacto de horas de estudio  
3. Rendimiento por nivel socioeconómico  

---

## 🔷 Parte 6: Automatización

### Requisitos:

- Crear Job en Databricks
- Ejecución diaria

### Implementación completa:

#### 🔹 Generación automática

- Uso de GitHub Actions
- Script Python ejecutado diariamente

#### 🔹 Flujo completo
GitHub Actions
↓
Generación CSV
↓
Google Drive
↓
Databricks Job
↓
Procesamiento automático


---

## 🔷 Parte 7: Publicación y Visualización

### Requisitos:

- Enviar datos a Google Sheets
- Crear dashboard en Looker Studio
- Mínimo 3 gráficos
- Incluir filtros

### Visualizaciones recomendadas:

- Horas de estudio vs rendimiento  
- Motivación vs notas  
- Nivel socioeconómico vs desempeño  

### Filtros:

- motivación  
- internet_access  
- socioeconomic_level  

---

## 🤖 Uso de Inteligencia Artificial

Se utiliza IA únicamente en la etapa de generación de datos para:

- Simular registros más realistas
- Introducir variabilidad contextual

Justificación:

> Se evita el uso innecesario de agentes complejos, priorizando una arquitectura robusta y determinista.

---

## ⚙️ Automatización Completa

Se implementa automatización mediante:

- GitHub Actions → generación de datos  
- Databricks Jobs → procesamiento  

Esto simula un entorno real de producción.

---

## 📊 Entregables

- Código fuente
- CSV generado
- Evidencias (capturas)
- Dashboard en Looker Studio
- Enlace al dashboard

---

## ✅ Criterios de Evaluación

- Implementación Bronze-Silver-Gold
- Uso de claves únicas
- Manejo incremental
- Automatización funcional
- Dashboard claro
- Buenas prácticas

---

## 🧠 Justificación Técnica

El pipeline fue diseñado siguiendo principios de:

- separación de responsabilidades
- simplicidad estructural
- escalabilidad

Se evaluó el uso de frameworks de agentes, pero se descartó debido a que el flujo es determinista y no requiere toma de decisiones dinámica.

---

## 🚀 Objetivo Final

Construir un pipeline robusto, automatizado y claro, que simule un caso real de análisis de datos educativos.