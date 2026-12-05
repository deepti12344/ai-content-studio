"""AI Content Studio (2025)

Turns one content brief into a complete, consistent prompt pack for AI tools:
blog post, short video script with shot list, image prompts, voice-over script,
a short story version and a reading-level summary. The pack is pasted into the
AI tool of choice (text, image, video and voice generators).

Usage:
  python3 content_studio.py brief.json                 # print the pack
  python3 content_studio.py brief.json -o pack.md      # save it as Markdown
"""
import argparse
import json

TONES = {
    "friendly": "warm, simple words, second person ('you')",
    "professional": "clear, confident, no slang, short paragraphs",
    "playful": "light humour, energetic verbs, short punchy lines",
}
PLATFORM_SPECS = {
    "youtube_short": {"seconds": 45, "ratio": "9:16"},
    "instagram_reel": {"seconds": 30, "ratio": "9:16"},
    "youtube": {"seconds": 180, "ratio": "16:9"},
}


def validate(b):
    required = ["topic", "audience", "goal", "key_points"]
    missing = [k for k in required if not b.get(k)]
    if missing:
        raise SystemExit(f"Brief is missing: {', '.join(missing)}")
    b.setdefault("tone", "friendly")
    b.setdefault("platform", "youtube_short")
    b.setdefault("brand_style", "clean, modern, soft natural light")
    if b["tone"] not in TONES:
        raise SystemExit(f"tone must be one of {list(TONES)}")
    if b["platform"] not in PLATFORM_SPECS:
        raise SystemExit(f"platform must be one of {list(PLATFORM_SPECS)}")
    return b


def style_block(b):
    return (f"Audience: {b['audience']}. Goal: {b['goal']}. Tone: {TONES[b['tone']]}. "
            f"Do not invent statistics; mark any fact that needs checking with [CHECK].")


def blog_prompt(b):
    points = "\n".join(f"  - {p}" for p in b["key_points"])
    return (f"Write a 700-word blog post titled around \"{b['topic']}\".\n{style_block(b)}\n"
            f"Cover these points in order:\n{points}\n"
            "Structure: hook, one section per point with a practical example, a 3-bullet summary, "
            "and a one-line call to action. Add a meta description under 155 characters.")


def video_script(b):
    spec = PLATFORM_SPECS[b["platform"]]
    per = spec["seconds"] // (len(b["key_points"]) + 2)
    shots = [f"| 0-{per}s | Hook: a surprising question about {b['topic']} | Close-up, text overlay |"]
    t = per
    for p in b["key_points"]:
        shots.append(f"| {t}-{t + per}s | {p} | B-roll illustrating the point |")
        t += per
    shots.append(f"| {t}-{spec['seconds']}s | Call to action: {b['goal']} | Presenter to camera, logo |")
    table = "| Time | Narration idea | Visual |\n|---|---|---|\n" + "\n".join(shots)
    prompt = (f"Write a {spec['seconds']}-second {b['platform'].replace('_', ' ')} script ({spec['ratio']}) "
              f"following this shot list. Max 2.5 words per second of narration.\n{style_block(b)}")
    return prompt, table


def image_prompts(b):
    base = f"{b['brand_style']}, consistent colour palette, no text in image"
    prompts = [f"Thumbnail: bold visual metaphor for \"{b['topic']}\", high contrast, {base}"]
    prompts += [f"Illustration for \"{p}\": {base}" for p in b["key_points"]]
    return prompts


def voiceover_prompt(b):
    return ("Turn the video script into a voice-over: mark pauses with '...', stress key words in CAPS, "
            f"keep sentences under 15 words. Voice: {TONES[b['tone']]}. "
            "Then give settings for a text-to-speech tool: pace 0.95x, warm mid-pitch voice.")


def story_prompt(b):
    return (f"Retell the topic \"{b['topic']}\" as a 300-word story about a relatable character from the "
            f"audience ({b['audience']}) who faces a problem and solves it using these ideas: "
            f"{'; '.join(b['key_points'])}. End with the lesson in one sentence.")


def reading_prompt(b):
    return ("Summarise the blog post at a Grade 6 reading level in 120 words, then list 5 key terms with "
            "one-line definitions, for use with read-aloud and accessibility tools.")


def build_pack(b):
    b = validate(b)
    video, shot_table = video_script(b)
    sections = [
        f"# Content pack: {b['topic']}",
        f"**Audience:** {b['audience']}  |  **Goal:** {b['goal']}  |  **Tone:** {b['tone']}  |  "
        f"**Platform:** {b['platform']}",
        "## 1. Blog post (text model)", blog_prompt(b),
        "## 2. Short video script (text model)", video, "", shot_table,
        "## 3. Image prompts (image model)", "\n".join(f"{i + 1}. {p}" for i, p in enumerate(image_prompts(b))),
        "## 4. Voice-over (text-to-speech)", voiceover_prompt(b),
        "## 5. Storytelling version", story_prompt(b),
        "## 6. Reading and accessibility", reading_prompt(b),
        "## Review checklist",
        "- [ ] Facts marked [CHECK] verified from a reliable source\n- [ ] Brand style consistent across images"
        "\n- [ ] Captions added to the video\n- [ ] AI use disclosed where the platform requires it",
    ]
    return "\n\n".join(sections) + "\n"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("brief")
    ap.add_argument("-o", "--output")
    args = ap.parse_args()
    with open(args.brief) as f:
        pack = build_pack(json.load(f))
    if args.output:
        with open(args.output, "w") as f:
            f.write(pack)
        print(f"Saved {args.output}")
    else:
        print(pack)
