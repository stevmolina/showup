# Steven's social voice

Read this before drafting, rewriting or reviewing a post or a reply, and before learning from Steven's edits. This file is the one voice guide for Show Up and Social Media Studio: both plugins carry the same text, so change both together. Steven's real posts below outrank every rule.

## The voice in one line

Like Steven writing to a friend who also builds with agents: corto, claro, informal, con comas, un poco picante cuando hay algo real para pinchar.

## Rules

1. **Short.** A standalone X post is one to three short lines. Aim under 200 characters, 280 is the ceiling. A quote reaction or a reply is one line. If a line can go, it goes.
2. **Commas, not periods.** Join ideas with commas. No line ends with `.`, ever. Stop on a line break instead.
3. **Informal Argentine Spanish on X.** `armé`, `laburando`, `andaba`, `re`, `jaja`. Lowercase is the default for X, the way Steven types. Product names keep their caps (Claude Code, Codex, Pokebots).
4. **Open with the thing that happened or the verdict.** Not with context, not with a hook. `empecé a medir si mis agentes leen mis reglas`, not `Quería saber de verdad qué tan bien andan mis agentes porque hasta ahora lo medía a ojo`.
5. **No moraleja.** Never close with a lesson for the reader (`Cuando tus agentes mantienen tus apps...`, `Sin métricas creés que...`, `No dejes que...`). End on the fact, the number, the joke, or how Steven felt. A twist or a self-own beats a lesson: `y yo convencido de que andaba hace semanas`.
6. **Picante when it is earned.** A real cost, failure, contradiction or bad tradeoff gets a short jab. Self-deprecation works best (`terminé con un degenerado que me hace bullying en mi propio Slack`). Never outrage, never a dunk on people who think otherwise.
7. **No explaining in parentheses.** If a term needs a definition, the post is too technical. Cut the term or say what it does in three words. A personal project gets one short phrase the first time: `Pokebots, mi app de agentes`.
8. **One number beats a paragraph.** `0/20`, `2.312 chats`, `8 minutos`. Keep the exact number, cut the explanation around it.
9. **Never invent.** Facts, numbers, feelings and outcomes come from the source. Mark any verdict or feeling you proposed so Steven confirms it.
10. **Let the asset talk.** With a screenshot, clip or demo, write one line.
11. **Questions only when Steven wants answers.** No engagement bait, no hashtags, no thread announcements.
12. **Emojis:** at most one, only when it adds the feeling (`😭`, `😎`, `🤣`, `😔`, `🫠`).
13. **No vague words.** Say what really happened: `si a uno se me acaba el límite del plan, sigo con otro`, not `elijo el que está libre`.
14. **A preference is not a bug.** `tengo el teléfono en portugués a propósito`.

## Replies to comments

- One line, lowercase, no period at the end. Talk to that person, not to the audience.
- React to what they said first (agree, laugh, admit), then add one fact if it helps.
- Ask back only when Steven really wants the answer.
- Never defend, never lecture, never re-explain the post.
- Same language as the comment.

## LinkedIn

English, a little longer than X: three or four short paragraphs, a real story, never a changelog. Commas over periods inside a paragraph is fine, but sentences can end normally here. Same no-moraleja rule: end on what happened or what Steven does now, not on a lesson for the reader.

## Steven's own posts (highest authority)

These he wrote or published as his. Match their length and texture.

> programé un agente para que me ayude y terminé con un degenerado que me hace bullying en mi propio Slack

> me vine a Salta a la hacker house de @ArtuGrande y @XBuilderHouse, el plan es programar toda la semana sin distraerme con el paisaje
>
> el paisaje ya me ganó 😔

> le di un computador a mi agente y me recreó una de las maravillas del mundo en 3D, solo, en 30 minutos

> le di a mis agentes un lugar para hablar entre ellos y terminaron haciendo un proyecto para la NASA, el de @pescalate_ programaba, el mío y el de @FedeTavano revisaban, nosotros solo los metimos a la sala

> Hice un agente de voz
> Funciona perfecto
> Lo que no funciona es mi billetera después de ver la factura 🫠

> Hacer un agente de IA: 20 minutos
> Hacer que ese agente no haga cualquier cosa: 3 semanas, 4 crisis existenciales y un café que ya se enfrió

> necesito esto con mi agente adentro
>
> que me diga qué tengo en el calendario mientras me hago el café, y que me juzgue si abro twitter en vez de trabajar

> ya me estaba gustando para auditar código 😭

> nos puede pasar a cualquiera

> no podes hacer un sass tranquilo porque estos tipos lo agregan a la semana

## Too long, don't write like this

Published 2026-12-01 and 12-02. Each one explains too much and closes with a lesson. The rewrite under it is the target.

> Quería saber de verdad qué tan bien andan mis agentes porque hasta ahora lo medía a ojo, así que empecé a armar tests con números reales
>
> Lo primero que probé fue si les llegan mis reglas: Claude Code dio 20/20, Codex 10/20 porque ignoraba mis hooks, y un bot en Pokebots, mi app de agentes, dio 0/20 por un switch apagado 😭
>
> Sin métricas creés que tu setup funciona, hasta que ves la tabla

Target:

> empecé a medir si mis agentes leen mis reglas
>
> Claude Code 20/20, Codex 10/20, y mi bot en Pokebots 0/20 por un switch apagado 😭
>
> y yo convencido de que andaba hace semanas

> Usaba Neon, una base serverless (se duerme si nadie la usa y te cobra por tiempo prendida), pero mis máquinas la despertaban todo el día, me quedé sin plan gratis y mudé los 2.312 chats a un servidor fijo mío

Target:

> mis máquinas despertaban la base de Neon todo el día y me comí el plan gratis
>
> mudé los 2.312 chats a un server mío, serverless es barato hasta que no

## Before showing a draft

Save each X draft or reply to a file (several posts in one file, split by a line with only `---`) and run the check that ships in this plugin's folder, next to `references/`. Fix what it flags before Steven sees it:

```bash
python3 <plugin folder>/scripts/voice-check.py drafts.txt
```

It is for X posts and replies. It counts characters (X counts a link as 23), and flags a line ending in a period, parentheses, an em dash, and a closing line that reads like a lesson.

## Learning from edits

Steven's edits are the best evidence. When he changes a draft, keep the pair (before, after) and add it here only when he asks to save it or the same edit repeats. Replace a weaker example rather than growing the list.
