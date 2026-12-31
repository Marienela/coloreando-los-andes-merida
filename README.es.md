# Coloreando los Andes venezolanos: Mérida

[English](README.md) · **Español**

Un cuento bilingüe español-inglés para leer y colorear en familia, creado con ayuda de IA y publicado en Amazon KDP en diciembre de 2026. Es el primer libro de una serie y lo firmo como **Nela Buendía**.

### 📖 [Ver el libro en Amazon](https://www.amazon.com/dp/B0HWXVMSRV)

<a href="https://www.amazon.com/dp/B0HWXVMSRV"><img src="imagenes/portada.jpg" alt="Portada del libro: dos niños con sus abuelos y un perro en el páramo de Mérida" width="420"></a>

| | |
|---|---|
| **Formato** | Tapa blanda, A4, 72 páginas a color |
| **Contenido** | 27 escenas, cada una con su página para colorear, además de recetas, mapa, glosario y actividades |
| **Lectores** | Familias con niños de 4 a 9 años |
| **Idiomas** | Español e inglés |

## El reto

Muchas familias venezolanas viven fuera del país y quieren que sus hijos conozcan la tierra de sus abuelos. Quería hacer un libro que se sintiera auténtico para alguien de Mérida, y no una postal genérica hecha con IA.

Estudié Biología en la Universidad de Los Andes, en Mérida, así que conozco el lugar y sé cuándo algo no se ve como es de verdad.

## El proceso

1. **Investigación.** Agentes de IA buscaron información sobre comida, tradiciones, leyendas, naturaleza y vida en el campo, y los datos clave se contrastaron con otras fuentes.
2. **Guion.** La historia sigue a Lucía, de nueve años, que viaja a Mucuchíes para pasar la Navidad con sus abuelos.
3. **Textos bilingües.** Redacción y traducción con IA, con revisiones y ajustes míos de tono, diálogos y detalles culturales.
4. **Ilustraciones.** Imágenes generadas con ChatGPT a partir de instrucciones escritas y fichas de personajes.
5. **Control de calidad.** Revisión de las imágenes y corrección de las que no eran fieles a la realidad.
6. **Armado.** Programas en Python, creados con Claude, que generan el PDF del interior y la portada con las medidas de impresión.
7. **Publicación.** Ficha en KDP, copia de prueba impresa y lanzamiento.

![La misma escena en color y en versión para colorear](imagenes/escena-color-y-lineas.jpg)

## Errores que hubo que corregir

| Problema | Solución |
|---|---|
| La IA dibujó los pastelitos andinos como medias lunas | Describir su forma real: redondos, aplastados y con borde rizado |
| Las montañas del páramo aparecían cubiertas de bosque | Indicar la vegetación correcta: pasto, frailejones y rocas |
| Una niña aparecía muy cerca del fuego | Regla fija de seguridad: solo los adultos manejan el fuego |
| Los personajes cambiaban de ropa entre escenas | Fichas con ropa fija, repetidas en cada instrucción |
| Un texto quedó fuera del margen de impresión | Un programa que revisa los márgenes antes de subir el archivo |

## De un libro a un proceso repetible

Reuní lo aprendido en una habilidad reutilizable de Claude, con reglas de texto e imagen, instrucciones para cada agente, programas de armado y listas de control. Con ella ya empecé la edición del Táchira.

## Qué hizo la IA y qué hice yo

- **La IA** ayudó a investigar, redactar, traducir, ilustrar y programar.
- **Yo** definí la idea, el público y el tono, elegí qué contar, corregí los detalles culturales, aprobé el resultado y publiqué el libro.

## Herramientas

Claude · ChatGPT · Python (ReportLab, OpenCV, pdfplumber) · Amazon KDP

## Sobre este repositorio

Incluye la explicación del proyecto, una muestra de las imágenes y [el programa que revisa los márgenes](programas/revisar_margenes.py). No incluye el texto completo ni los archivos de impresión, porque el libro está [a la venta en Amazon](https://www.amazon.com/dp/B0HWXVMSRV).

© 2026 Nela Buendía. Todos los derechos reservados.
