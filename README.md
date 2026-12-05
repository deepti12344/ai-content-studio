# AI Content Studio

**Year:** 2025 · **Stack:** Python · **Focus:** Using AI tools in real projects

In 2025 I used AI tools to produce content for real projects: written posts, videos, images, storytelling, voice-overs and reading/accessibility material. The hardest part was keeping everything **consistent** across tools and **checking facts**. This project is the workflow I built for that: one content brief goes in, and a complete prompt pack comes out for each type of AI tool.

## Workflow

```
           brief.json  (topic, audience, goal, tone, platform, key points, brand style)
                |
                v
        content_studio.py
                |
   +------------+-------------+--------------+-------------+--------------+
   v            v             v              v             v              v
 Blog post   Video script   Image prompts  Voice-over    Story version  Reading level
 (text AI)   + shot list    (image AI)     (TTS)         (text AI)      summary
                |
                v
        Human review checklist  (fact check, brand style, captions, AI disclosure)
```

## Why a brief-first workflow

| Problem with ad-hoc prompting | How the pack fixes it |
|---|---|
| Each tool gets a different description, so outputs do not match | Every prompt is generated from the same brief and tone |
| Images look unrelated | One shared brand style line is added to every image prompt |
| AI invents numbers | Every text prompt says: do not invent statistics, mark facts with [CHECK] |
| Videos run too long | Shot list is timed from the platform length (for example 45 s for a Short) |
| Content is hard to read for some viewers | A plain-language summary and glossary are part of every pack |

## Run

```bash
python3 content_studio.py example_brief.json -o example_output.md
```

See [`example_output.md`](example_output.md) for a full pack generated from [`example_brief.json`](example_brief.json) (a short video on safer online banking).

## Types of AI tools covered

- **Text:** blog posts, scripts, stories, summaries
- **Image:** thumbnails and illustrations with a consistent style
- **Video:** platform-specific scripts and shot lists
- **Voice:** text-to-speech scripts with pauses and emphasis
- **Reading tools:** plain-language summaries for accessibility

## What I learned

- Good AI output starts with a clear brief: audience, goal and tone matter more than clever wording
- Consistency across tools needs shared style instructions
- AI content always needs a human review step for accuracy and disclosure
