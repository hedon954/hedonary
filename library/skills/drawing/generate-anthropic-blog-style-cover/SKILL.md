---
name: generate-anthropic-blog-style-cover
description: Create or revise a 16:9 minimal editorial illustration cover for a technical, reading, product, AI, or personal-essay blog post. Draw on the conceptual composition, ink line, paper texture, restrained palette, and negative space common to Claude / Anthropic blog covers, without copying existing artwork. Use when the user supplies an article, Markdown, title, summary, URL, or existing cover and asks for a blog cover, Claude Blog style, a simple image that still matches the piece, or a cover that does not look AI-generated. Leave unused for UI mockups, architecture diagrams, infographics, logos, branded Anthropic or Claude artwork, and covers that must include titles or labels.
---

# Generate Anthropic Blog Style Cover

Inspired by Anthropic visual language, this skill produces an original blog cover. The goal is a cover that lets a reader sense the article's distinctive conflict without reading the title. Keep the meaning accurate, then pursue the restraint, texture, and recognizability of editorial illustration.

## When to use

- The user wants a 16:9 cover for a blog post, essay, reading note, or similar article.
- The input is an article, Markdown file, title plus summary, article URL, existing cover, or a clearly stated theme.
- The user asks for Claude Blog style, a simple cover that still matches the piece, or a cover that does not look AI-generated.

## When not to use

- The request is a UI mockup, architecture diagram, flowchart, infographic, logo, or product screenshot.
- The image must include a title, subtitle, labels, brand marks, or watermarks.
- The user wants an official Anthropic or Claude brand asset, or a copy of an existing cover.
- The user asks for a cute character, 3D render, or glossy tech advertisement.

## Scope and defaults

- If an article file is provided, read it in full. Do not guess the body from the title. If the file cannot be opened, say so, then work from the visible content.
- Default delivery is **one original cover image**, **16:9 landscape**, with **no title, subtitle, label, logo, watermark, or other text**. Keep it readable as a mobile thumbnail.
- Prefer a still image over an SVG flowchart. Use a vector or source-file tool only when the user asks for an editable source. Do not pass a bitmap off as an editable source file.
- Anthropic / Claude blog visual principles may inform the work. **Do not reproduce the subject, layout, or composition of a specific existing cover**, and do not use Anthropic or Claude brand marks.
- If an image-generation tool is available, generate the image. If not, deliver a complete prompt that a drawing model can run, and do not claim that an image was generated.
- A version the user already approved, and the edits they asked for, outrank this skill's defaults. When revising an existing image, edit locally and keep the parts they did not ask to change.

## Workflow

### Step 1 · Distill one sentence worth drawing

Write a short internal brief. Do not interview the user item by item unless the input is too thin to work from:

1. **Subject**: What is the article actually about? Examples: image hosting, a memory system, a book, time management.
2. **Cause or problem**: What is out of control, missing, contradictory, or confusing?
3. **Core turn**: What mechanism, judgment, or new view does the author offer?
4. **What makes this piece distinct**: Which concrete detail must survive?
5. **Visual thesis**: Compress this to one sentence of the form "the tension between X and Y" or "X becomes Y through Z".

**Express the argument. Do not list the tools or nouns the article mentions.** If only a title is available, offer a cautious provisional thesis. Do not invent the article's conclusion.

### Step 2 · Design the concept before the style

Propose at least **three distinct metaphors** derived from this article's own thesis and distinctive detail. Each metaphor needs:

- **A subject symbol**: one recognizable anchor for the article's topic, at most one. Examples: an image card, a clock, a page, a line of code.
- **A force or conflict**: one change or contrast, such as surge versus boundary, fragments versus whole, or repetition versus reassembly.
- **An outcome or authorial view**: a result the viewer can read, rather than a picture of the problem alone.

Keep a metaphor only if:

- Within three seconds it shows a **distinct topic and a core tension**, rather than a generic idea of technology, safety, or thinking.
- It still means something after the title and logo are removed.
- It can be done with **one main visual action plus one or two supporting elements**.
- It can differ from the previous article's cover, so the series does not repeat shields, circles, or arrows.

If every candidate is too abstract, add **one small graphic that anchors the article's topic**. Do not compensate by adding many objects.

See `references/concept-playbook.md`. Its cases show **how to reason from a thesis to a picture**; they are not compositions to reuse. Never pick a case because the article shares its topic, and never copy a case's objects or layout. If a candidate resembles a case, it must be justified by this article's own sentence, not by the case.

### Step 2.5 · Confirm the concept with the user

Generating an image without agreeing on the concept is a lottery. Before the first generation, ask the user to pick one concept, using the structured question tool (such as `AskQuestion`) when available:

- Offer the **2–3 strongest candidates**, each as one plain sentence describing what the picture shows and which part of the article it comes from, plus an option for the user to describe their own direction.
- Put the recommended candidate first and mark it recommended.
- Skip this step only when the user already named a concept, asked for N alternatives at once, approved a previous version, or asked for a local edit.
- If the user rejects a result as ugly or off-topic, go back to this step with new concepts rather than regenerating variants of the rejected one.

### Step 3 · Apply the visual language

Follow `references/visual-language.md`:

- **Editorial print illustration**, led by **unoutlined flat geometric color blocks** (default) or a **single bold ink line on a solid colored ground** (when a curve, path, or boundary line is the metaphor). Avoid wrapping every small shape in sketchy black outlines.
- **One main visual focus**, about two to five kinds of form, and generous negative space. Avoid complex scenes, UI component showcases, and technical architecture diagrams.
- **Visible print roughness**: coarse risograph or screenprint grain across every color fill and paper surface, matte uncoated stock, and slightly imperfect registration. Never smooth digital vector fills, drop shadows, paper thickness, realistic lighting, glassmorphism, or glow.
- Keep the palette restrained and change it with the topic, using either **one rich colored ground plus charcoal ink and warm off-white** or **a warm cream ground anchored by two to three large muted earth-tone color blocks**. Avoid scattering dense dark charcoal fragments on bare pale paper, which reads as gloomy or bleak.
- Prefer clean geometric units and differences of size, density, direction, repetition, and truncation to express a mechanism.
- Asymmetric tension is welcome when the visual center stays clear. About **35%–55% breathing room** is an empirical design target, not a hard formula.

**Do not default to**: chibi characters, hacker silhouettes, floating brand logos, blue-purple tech gradients, glowing shields, robot heads, dense icons, photoreal clouds, 3D cloud-migration scenes, photorealistic paper-craft shadows, or long explanatory text.

### Step 4 · Write the image prompt and run it

Default to an English visual description, with a short Chinese note of intent when useful. Structure:

1. **One-sentence visual thesis**: the specific point the picture makes.
2. **Concrete subject + action**: what the subject is, and what changes.
3. **Composition**: hierarchy, viewing direction, and the reserved empty area.
4. **Art direction**: editorial, ink or print, paper texture, palette, flatness.
5. **Hard constraints**: 16:9, no text, no logo, no watermark, no 3D, no UI.

A reusable template is in `references/prompt-template.md`.

**Decide what the image should depict before specifying what style it should resemble.** Do not use "Anthropic/Claude blog style" as the only prompt.

If the user asks for N alternatives, generate N covers whose **concepts actually differ** while sharing one visual language. Do not recolor the same picture.

### Step 5 · Review the output and iterate

Open every generated image and score it against `references/quality-rubric.md` before showing it as a candidate. If topic anchor or argument is below 2, revise instead of presenting it as done; when you do show a weak draft, say plainly which item it fails. Check these five items:

1. **Topic recognition**: Without the article title, can the core object be recognized?
2. **Argument**: Can the viewer see why this article was written?
3. **Simplicity**: Would removing 30% of the detail make it better?
4. **Editorial feel**: Does it read as a printed magazine illustration rather than an AI advertisement?
5. **Format**: 16:9, no text, no logo, readable as a thumbnail.

If the user says it looks too AI or too complex: **remove objects, remove glow and 3D, and merge layers**, while keeping the article anchor and the conflict.  
If the user says it is too smooth or too vector-like: **increase visible coarse risograph grain across all fills and remove clean vector smoothness or sketchy outlines**.  
If the user says it feels gloomy, dark, or muddy: **replace dense dark jagged debris on bare pale paper with clean geometric units and brighter, larger color blocks**.  
If the user says it is too abstract or off-topic: **make the core object and the resulting change clearer**. Do not add text or brand marks as a shortcut.  
If the user likes the previous layout but rejects its medium, texture, or brushwork: **do not keep feeding the flawed image back into image-to-image editing** (which locks in bad outlines and texture). Describe the approved layout in words and redraw fresh; if the user supplies a style reference image, borrow only its grain, flatness, and color temperature—never copy its composition or shapes.  
If the user says the previous image was already right in style and only wants a local change: return to that approved image as the edit base and change only the stated detail. Do not rebuild the whole composition.

## Output contract

- When an image tool is available, output the image. If an explanation is needed, use one sentence for the chosen visual metaphor. Do not write a long design report.
- **Always embed every candidate in the reply** with Markdown image syntax and the absolute file path, for example `![cover candidate](/absolute/path/cover.jpg)`. Do not rely on the tool output being visible to the user; they review only what the reply shows. When several drafts were generated in one turn, embed each one being discussed, including rejected drafts the reply refers to.
- During visual exploration and revision, generate and present candidate images only; do not modify article files, create multiple draft files in the target project, or run unrelated build/browser checks until the user approves a version.
- Do not add the article title or subtitle to the image. Even when the user supplies a title, it is **input for understanding the meaning**, not default typesetting.
- Prefer `PNG` when export is available. Suggested size is `1920 × 1080` or another 16:9 size. A blog-optimized WebP may be added. If the generator cannot hit an exact size, crop without cutting off the key visual elements.
- Do not claim that the result matches Anthropic's official design system. This skill is **an original visual method inspired by some of those editorial illustrations**.

## Typical calls

- "Use this skill to draw a 16:9 cover for this Markdown article, with no text."
- "Make three conceptually different covers for this Agent Memory article, same visual language, different meanings."
- "The previous concept is good. Remove the shield and simplify the picture by another 30%."
- "Use the Claude Blog-inspired editorial illustration language to make a cover for this reading note."

## Failure

- If the article file cannot be read, say so and work only from the visible title, summary, or other supplied text.
- If no image tool is available, return the full prompt and say that no image was generated.
- If the first result fails the rubric, especially topic recognition or argument, revise before presenting it as done.
- If two regenerations of the same concept still fail, stop regenerating, show the drafts, and ask the user to choose a new concept.
- If a requested edit would require copying an existing Anthropic or Claude cover, decline the copy and propose an original composition for the same article.
