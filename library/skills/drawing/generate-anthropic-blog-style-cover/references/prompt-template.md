# Prompt Template · Image-prompt structure

The English templates below pass clear visual instructions to an image model. Replace the brackets with the article's real content. Do not copy them mechanically.

## Single-image template

```
Create an original 16:9 editorial illustration for a thoughtful blog essay.

Core idea: [ONE SENTENCE: the article's distinct thesis].

Visual metaphor: [ONE CONCRETE SUBJECT] undergoing [ONE VISIBLE ACTION OR CONTRAST].
Anchor the scene to [ONE SMALL DOMAIN-SPECIFIC OBJECT OR CUE] so the concept
remains understandable without a title.

Composition: [ASYMMETRIC/CENTERED] with a single clear focal point,
large areas of intentional negative space, strong silhouettes,
and a visual rhythm of [DENSITY/REPETITION/SEPARATION/INTERRUPTION].

Art direction: restrained contemporary editorial print illustration;
flat unoutlined geometric color blocks (or a single bold charcoal ink line
only when a curve or path is the metaphor);
visible coarse risograph / screenprint grain across every color block and
paper surface; matte uncoated paper with slightly imperfect registration;
[PALETTE: either a solid muted colored ground with charcoal ink and warm
off-white, or a warm ivory paper ground anchored by 2–3 large muted earth-tone
blocks]. Tactile, bright enough, conceptually memorable. A small, deliberate
amount of visual wit.

Strict constraints: landscape 16:9, no text, no title, no captions,
no typography, no numbers, no logos, no trademarks, no watermarks;
not an infographic, not a flowchart or interface; no smooth digital vector
finish, no drop shadows, no paper thickness, no realistic lighting,
no sketchy black outlines wrapping every small shape, no jagged dark rubble,
no glossy 3D, no photorealism, no holographic effects, no exaggerated gradients,
no stock-tech illustration, no decorative clutter.

Must convey: [PROBLEM] versus [INSIGHT / RESOLUTION], at thumbnail scale.
```

## Example: abused image-host traffic

```
Create an original 16:9 editorial illustration about the tension between
unbounded public image requests and a bounded cloud-storage bill.

An irregular charcoal line rises into several sharp peaks on the left,
then reaches a narrow, immovable terracotta boundary. After the boundary,
the line becomes calm and horizontal. A restrained stack of two simple
image cards anchors the illustration to image hosting, but does not
compete with the dramatic line.

Use an art-director's minimalism: full warm terracotta paper background,
black hand-drawn ink, warm off-white flat shapes, visible coarse risograph
grain, light imperfect print registration. Strong asymmetry and generous
negative space. The viewer should read “traffic spikes, cost held constant”
without needing labels.

Absolutely no words, no brands, no logos, no people, no computers,
no lock or shield icon, no glossy 3D, no drop shadows, no smooth vector
finish, no dashboard charts, no UI, no neon gradients. One visual idea only.
```

## Editing an existing image

### Local edit (style and texture are already right)

```
Keep the existing [APPROVED ELEMENTS] exactly as they are.
Change only [SPECIFIC REQUESTED CHANGES].
Maintain the same palette, coarse print grain, flatness, visual weight,
and 16:9 framing. Do not redesign the concept. Do not add any text.
```

### Style or texture reset (layout is good, medium feels wrong)

Do **not** pass a flawed draft back into image-to-image editing if its brushwork,
smoothness, or jagged outlines are the problem. Redraw fresh from text using
the approved layout; if the user provides a style reference image, attach it
with this boundary:

```
Match only the print language of the attached style reference: flat
unoutlined geometric color blocks, visible coarse risograph grain, matte
uncoated paper, and muted editorial color temperature. Do not copy the
reference composition, shapes, or layout.

Original composition for this article: [DESCRIBE THE APPROVED LAYOUT IN WORDS].
```

## Generating several alternatives

Generate 3 design theses, not 3 color versions:

- A: Emphasize the cause or conflict.
- B: Emphasize the solving mechanism.
- C: Emphasize the author's final view.

Require each image to use a different subject symbol and composition, while keeping the same visual language. Each image must be able to stand alone as a cover.
