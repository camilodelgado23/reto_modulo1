# Evaluador de presión arterial

## Descripción

Este programa en Python permite ingresar la presión **sistólica** y **diastólica** de una persona y clasificar el resultado como:

- Presión **baja**
- Presión **normal**
- Presión **alta**

La clasificación se realiza de acuerdo con los siguientes criterios:

- Sistólica < 90 o Diastólica < 60  → Baja  
- Sistólica ≤ 120 y Diastólica ≤ 80 → Normal  
- Sistólica > 120 o Diastólica > 80 → Alta  

Además, el programa valida que los valores ingresados sean números enteros y estén dentro de un rango fisiológico razonable.

---

## Requisitos

- Python 3.x instalado en el equipo.

---

## Cómo ejecutar el programa

1. Clonar o descargar este repositorio / carpeta.
2. Abrir una terminal en la carpeta del proyecto.
3. Ejecutar el archivo:

```bash
python evaluador_presion.py
