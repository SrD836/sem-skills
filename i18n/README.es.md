<p align="center">
  <img src="../assets/logo.svg" alt="Semanalia" width="360">
</p>

# Semanalia skills

Skills para asistentes de IA, una por cada post de [Semanalia](https://semanalia.com): un procedimiento corto que tu asistente sigue en un trabajo real (auditar un proyecto, probar un plan, revisar un consejo), con las pruebas que muestran si lo hace mejor que el mismo modelo sin él y un archivo de fuentes para cada afirmación. Este resumen está en español; el README principal, los skills y toda la documentación están en inglés.

## Instalar

En una terminal, en una línea (cambia `semqcrypt` por el skill que quieras):

```
claude plugin marketplace add SrD836/sem-skills && claude plugin install semqcrypt@sem-skills
```

- **Codex, Cursor, Gemini CLI u otro agente que lea `SKILL.md`:** copia `plugins/<skill>/skills/<skill>/` (con `references/` y `scripts/`) en la carpeta de skills de tu agente.
- **ChatGPT, Claude o Gemini en el navegador:** abre `chat/<skill>.md`, copia el texto y pégalo al empezar la conversación.

## Skills

[semagora](../plugins/semagora), [sembosun](../plugins/sembosun), [semcadence](../plugins/semcadence), [semcicero](../plugins/semcicero), [semdynamo](../plugins/semdynamo), [semelenchus](../plugins/semelenchus), [semgriot](../plugins/semgriot), [semhall](../plugins/semhall), [semjanus](../plugins/semjanus), [semlethe](../plugins/semlethe), [semmetis](../plugins/semmetis), [semoccam](../plugins/semoccam), [semparallax](../plugins/semparallax), [sempolaris](../plugins/sempolaris), [semqcrypt](../plugins/semqcrypt), [semscribe](../plugins/semscribe), [semtabula](../plugins/semtabula), [semtessera](../plugins/semtessera), [semtiller](../plugins/semtiller), [semvarro](../plugins/semvarro), [semwalden](../plugins/semwalden).

La tabla con lo que hace cada uno y su resultado medido (con y sin el skill, y si la ronda es independiente) está en el [README principal](../README.md#the-skills), generada a partir de los ficheros `results.json` de cada skill.

## Cómo se prueba

Tres comprobaciones, porque un skill puede fallar de tres maneras ([método completo, en inglés](../docs/how-we-test.md)):

1. ¿El asistente lo encuentra? `scripts/run_trigger.py` envía peticiones normales a Claude Haiku con todos los skills cargados a la vez y cuenta cuántas veces salta el correcto y cuántas salta por error.
2. ¿El trabajo sale mejor con él? `scripts/run_eval.py` ejecuta tres peticiones con y sin el skill en Claude Haiku y Claude Sonnet, y un evaluador aparte puntúa a ciegas contra los archivos de ejemplo reales.
3. ¿Dice lo que dice el post? Un revisor lista las ideas aplicables del post y comprueba que el skill las cubre.

## Límites

- Una ejecución por caso, unos tres casos por skill, evaluados por modelos y probados solo con modelos de Claude. Los números son una comprobación de cordura, no un benchmark.
- Los skills y los criterios los escribimos nosotros, lo que favorece al skill. Las rondas posteriores a una edición hecha tras leer respuestas anteriores de los mismos casos aparecen como «not independent».
- Son ayudas de planificación: encuentran pistas y proponen un orden. Tú decides y compruebas. Ninguno es una certificación de seguridad ni una garantía.
- Notas por skill, en inglés: [docs/limits.md](../docs/limits.md).

Licencia MIT, véase [LICENSE](../LICENSE). Autor: Semanalia.
