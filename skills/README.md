# Hedonary Skills

English · [Simplified Chinese](README.zh-CN.md)

```mermaid
flowchart TD
    C["Capture<br/>Identify and record lessons"] --> L["Library<br/>Reusable resources"]
    L --> R["Reuse<br/>Find and apply resources"]
    R -->|Usage data from hooks| A["Audit<br/>Evaluate and maintain resources"]
    A --> L
    A -.-> C
```

## hedonary-capture

Lessons from a task can disappear when the conversation ends.

The skill should:

- Identify findings worth keeping from the collaboration.
- Assess where each finding applies, how it might be reused, and what evidence supports it.
- Check the library for existing work.
- With your approval, turn the finding into a reusable resource and submit a pull request.

Future projects can then draw on work completed in a single session.

## hedonary-reuse

An agent can repeat earlier work when it has no way to discover what the library already contains.

At the start of a relevant task, the skill should:

- Search Hedonary for resources relevant to the task.
- Identify applicable skills, patterns, templates, packages, and tools.
- Load, invoke, or integrate them as needed.
- Check each resource against the current requirements.

For example, when optimizing SwiftUI performance in Lumen-PDF, an agent should be able to discover a technique previously verified in Soma.

This saves investigation and implementation time and helps avoid known mistakes.

## hedonary-audit

As the library grows, its resources take more time to find and maintain, and consume more of an agent's context.

The skill should use data collected by hooks to answer these questions:

- Which resources see frequent use and warrant further investment?
- Which rarely used resources still serve an important purpose?
- Which resources are redundant, obsolete, or no longer useful?
- Which relevant resources did agents overlook?

Recommend improvements, consolidation, archiving, or removal, then submit the proposed changes in a pull request.

Regular audits keep the library manageable and improve the quality and reuse of its resources.
