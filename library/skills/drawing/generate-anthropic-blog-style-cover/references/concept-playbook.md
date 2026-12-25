# Concept Playbook · Distilling a visual metaphor from an article

## How to use this file

- The toolbox and cases demonstrate **a way of reasoning**: article sentence → tension → one physical action → anchor. They are not a catalog of pictures per topic.
- **Do not match by topic.** An article about memory does not get the memory case's picture; an article about cost does not get the cost case's picture. Start from the article's own most distinctive sentence every time.
- **Do not copy objects or layouts from a case.** If your candidate happens to look like a case, rewrite its justification using only this article's content. If you cannot, discard it.
- Read the failure example as carefully as the good ones: it shows what a "reasonable-sounding" concept looks like when it produces an ugly, generic cover.

## Analysis format (for the agent's internal use)

```
Article topic:
The author's most important sentence (quote or close paraphrase):
What only this article says (not true of every article on the topic):
Cause / conflict:
Turn / mechanism:
Domain anchor that must be kept:
Action that can be visualized:
Candidates A / B / C (each traced to a sentence or section of the article):
Recommended choice, and why the other two are weaker:
```

Then confirm the choice with the user (SKILL.md Step 2.5) before generating.

## Metaphor toolbox (generic actions; the article supplies the meaning)

| Article logic | Visual action | Caution |
|---|---|---|
| Disorder → order | Tangled lines become a clear path after a boundary | Avoid pure decoration; keep a topic anchor |
| Runaway → constraint | A rising curve is cut by a clear threshold | Keep the thing being constrained in view |
| Scatter → gather | Fragments form a meaningful figure inside one container | Do not draw generic building blocks alone |
| Blind spot → discovery | A folded or partly lifted sheet reveals a hidden structure | Do not overuse a magnifying glass |
| Repetition → progress | A repeatedly offset path gradually converges | Fits iterative learning, not any article that mentions AI |
| Permission → boundary | A real connection is selectively admitted at a specific boundary | A shield is not the default answer |
| Enclosure → opening | Something wrapped by its own past is cut open to an outside | The wrapping must visibly come from the subject itself |
| Attention → allocation | Fine fragments disappear into a limited window | Needs a distinctive point of view |
| Uncertainty → judgment | Several forked paths leave one clear decision | Do not draw a tree as a flowchart |

## Good case: image-host traffic abuse, migrate to R2

Most distinctive sentence: **Public access should not mean unlimited cost risk.**

Candidates:

- A: A hand-drawn traffic curve surges from the left, hits a clear boundary, and becomes a horizontal line after it. A few image cards beside it anchor the domain. (Chosen: the tension and the outcome are both visible.)
- B: A download tape that once extended without limit is cut by a fixed-length ruler. (Weaker: too abstract, the anchor disappears.)
- C: A small stack of images sits still while request threads outside merge into one. (Weaker: static, no visible outcome.)

The user judged A more on-topic than a version that only sent ripples into a shield. What made A work is the reasoning (surge → boundary → calm), not the curve itself; do not reuse the curve for other cost topics.

## Good case: AI memory that traps the user in past preferences

Most distinctive sentence: **An agent that knows your past too well may only keep showing you your past.**

Chosen picture: a person silhouette wrapped in threads of their own preference; a few threads are cut, opening a gap to something they have never been shown.

Why it worked: the wrapping comes from the subject itself (memory of preference), the cut is the author's view (memory should leave room to rediscover the user), and the picture still reads without the title. It came from the article's necessity section, not from the word "memory".

## Failure example: stacked memory cards

Concept that sounded reasonable: "Memory is a correctable knowledge state, so draw three offset cards with the top one being revised."

What came out: flat rectangles holding rows of small squares. It read as a UI wireframe or a table, not as memory; topic anchor scored 0–1, and there was no wit. Regenerating it three times only produced cleaner wireframes.

Lessons:

- Cards, sheets, and grids of squares are the default vocabulary of software UI; on their own they do not anchor any topic.
- "Version / revision" is a mechanism, not a picture. It needs a concrete object that is changed, and a reason the viewer cares.
- When a concept fails twice, change the concept, not the rendering.

## Evaluation questions

Ask three things:

1. After the title is removed, does the article's distinctive conflict remain?
2. Could this image be used unchanged for a different article on the same topic? If yes, it is too generic.
3. If one more decorative element is removed, is the meaning still complete? If yes, delete it.
