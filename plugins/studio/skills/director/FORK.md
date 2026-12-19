# Fork notes

- Upstream: https://github.com/wuwangzhang1216/DirectorSKILL, v2.1.0, commit c65ae0d (2026-08-31), MIT (see LICENSE, keep it).
- Forked 2026-12-08 for MediaVibe Studio productions; Stefan approved making it our own.
- Changes: renamed to `mediavibe-director`; merged the storyboard production layer (Mode P: story → scenes → beats → shots → @token assets → storyboard prompts → story.json / Framenux); Chinese labels, EN↔Chinese sections and Chinese-UI tool guidance removed; language default Dutch chat, English prompts; Seedance adapter rewritten for how Studio runs it.
- Still to do: translate `references/director_styles/*` (mostly Chinese), tooladapters fully replaced by our provider set, continuity-bible examples to @token style.
- Local git in this folder keeps the history; the baseline commit is the untouched upstream copy.
- 2026-12-19: renamed to `studio:director`; the Seedance helper and prompter it pointed to are now `studio:genai-helper` (see CHANGELOG 3.1.0).
