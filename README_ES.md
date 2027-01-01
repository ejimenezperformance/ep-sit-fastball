# EP Sit Fastball

**¿Los bateadores de MLB se preparan para la recta, y ajustarse al lento es una habilidad?**
Emerson Jimenez · Emerson Performance · [English](README.md)

El bat tracking de Statcast ya registra si cada swing llega adelantado, a tiempo o atrasado. Este
proyecto usa los leaderboards de timing del swing de Baseball Savant (2024–2026) para responder cuatro
preguntas, con las reglas de decisión escritas antes del análisis ([`docs/PREREGISTRATION.md`](docs/PREREGISTRATION.md)).

![Los bateadores sincronizan para la recta y ajustan al resto](figures/fig1_league.png)

![El costo de ir por la recta: pocos llegan a tiempo a ambos](figures/fig2_tradeoff.png)

*Gráficas en inglés: Fastballs = rectas; Breaking balls + offspeed = rompientes y cambios; Early / On time / Late = adelantado / a tiempo / atrasado.*

## Hallazgos

| # | Pregunta | Resultado |
|---|---|---|
| H1 | ¿Prepararse para la recta es la norma de la liga? | **CONFIRMADO** en las 3 temporadas |
| H2 | ¿Estar a tiempo contra rompientes y cambios es una habilidad estable? | **CONFIRMADO** (r año a año = 0.60 y 0.65) |
| H3 | ¿Hay un costo por ir por la recta? | **CONFIRMADO** (r = −0.27) |
| H4 | ¿Predice el xwOBA del año siguiente contra rompientes, más allá del actual? | **NO CONFIRMADO** (0.07 DE, IC −0.00 a 0.15) |

**En palabras simples.** Contra la recta, el bateador típico llega adelantado en el 3% de los swings y
atrasado en el 22%. Contra rompientes y cambios se invierte: 42% adelantado y 5% atrasado. Los
bateadores sincronizan para la recta y ajustan después. Qué tan bien se ajusta cada uno se repite de
una temporada a otra, y los que casi nunca llegan tarde a la recta tienden a adelantarse con el lento.
Pero esa habilidad suma poco al rendimiento del año siguiente más allá de lo que ya muestra el xwOBA del
bateador: sirve más para diagnosticar que para proyectar.

## Controles y limitaciones

El control positivo pasa. El negativo (barajar los datos) dio intervalos que incluyen el cero en el 92%
de los casos, un poco por debajo del 95% esperado; por eso el H4, que queda en el límite, se reporta como
NO CONFIRMADO. Los detalles de método, controles, limitaciones y reproducción están en el
[README en inglés](README.md).

Datos: Baseball Savant (MLB Advanced Media), no redistribuidos. Código: MIT.
