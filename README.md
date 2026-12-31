# Coloring the Venezuelan Andes: Mérida

**English** · [Español](README.es.md)

A bilingual Spanish-English story for families to read and color together. I created it with the help of AI and published it on Amazon KDP in December 2026. It is the first book in a series, and I sign it as **Nela Buendía**. The original title is *Coloreando los Andes venezolanos: Mérida*.

### 📖 [See the book on Amazon](https://www.amazon.com/dp/B0HWXVMSRV)

<a href="https://www.amazon.com/dp/B0HWXVMSRV"><img src="imagenes/portada.jpg" alt="Book cover: two children with their grandparents and a dog in the mountains of Mérida, Venezuela" width="420"></a>

| | |
|---|---|
| **Format** | Paperback, A4, 72 color pages |
| **Content** | 27 scenes, each with its own coloring page, plus recipes, a map, a glossary and activities |
| **Readers** | Families with children ages 4 to 9 |
| **Languages** | Spanish and English |

## The challenge

Many Venezuelan families live abroad and want their children to know the land of their grandparents. I wanted the book to feel authentic to someone from Mérida, not like a generic AI postcard.

I studied Biology at the Universidad de Los Andes in Mérida, so I know the place and can tell when something does not look right.

## The process

1. **Research.** AI agents looked for information about food, traditions, legends, nature and farm life. Key facts were checked against other sources.
2. **Story.** The book follows Lucía, a nine-year-old girl who travels to Mucuchíes to spend Christmas with her grandparents.
3. **Bilingual text.** Written and translated with AI. I reviewed and adjusted the tone, the dialogue and the cultural details.
4. **Illustrations.** Images generated with ChatGPT from written instructions and character sheets.
5. **Quality control.** Image review, and correction of the images that were not true to life.
6. **Layout.** Python programs, created with Claude, that build the interior and cover PDFs with the right print measurements.
7. **Publishing.** KDP listing, printed proof copy and launch.

![The same scene in color and as a coloring page](imagenes/escena-color-y-lineas.jpg)

## Mistakes that had to be fixed

| Problem | Solution |
|---|---|
| The AI drew Andean *pastelitos* (fried pastries) as half-moons | Describe their real shape: round, flat and with a curly edge |
| The high mountains were covered in forest | Specify the correct vegetation: grass, *frailejones* (native plants) and rocks |
| A girl appeared too close to a fire | A fixed safety rule: only adults handle fire |
| Characters changed clothes between scenes | Character sheets with fixed outfits, repeated in every instruction |
| Some text was outside the print margin | A program that checks the margins before uploading the file |

## From one book to a repeatable process

I collected what I learned in a reusable Claude skill. It has rules for text and images, instructions for each agent, layout programs and checklists. I am already using it for the next book, about Táchira.

## What AI did and what I did

- **AI** helped with research, writing, translation, illustration and programming.
- **I** defined the idea, the audience and the tone, chose what to tell, corrected the cultural details, approved the result and published the book.

## Tools

Claude · ChatGPT · Python (ReportLab, OpenCV, pdfplumber) · Amazon KDP

## About this repository

It includes the project story, sample images and [the program that checks the margins](programas/revisar_margenes.py) (comments in Spanish). It does not include the full text or the print files, because the book is [for sale on Amazon](https://www.amazon.com/dp/B0HWXVMSRV).

© 2026 Nela Buendía. All rights reserved.
