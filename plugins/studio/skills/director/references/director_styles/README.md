# Director Style Modules

Style overlays used by the main `cinematic-director` skill. Each file is a coherent lens — narrative tendencies, camera grammar, lens kit, lighting, palette, editing rhythm, sound, performance, a machine-readable parameter block, a transferable shot checklist, prompt templates, and a worked example — that overrides defaults in the main workflow when the user asks for an "in the style of X" treatment.

These are **reference modules**, not standalone skills. The host agent never loads them on its own. The main skill pulls exactly one in at Step 4 (Style lens selection) when a style is named.

> Usage rule: these files describe high-level methods only. Do not copy specific shots, lines, characters, plots, or other copyrighted expression from any director's actual films. Use them to inform original work.

## Available styles

| File | Director | Lens in one line |
|---|---|---|
| [01_spielberg.md](01_spielberg.md) | Steven Spielberg 斯皮尔伯格 | Emotional mainstream narrative, family stakes, awe via reaction-before-reveal |
| [02_hitchcock.md](02_hitchcock.md) | Alfred Hitchcock 希区柯克 | Suspense via shared knowledge, voyeurism, mistaken identity, controlled withholding |
| [03_kubrick.md](03_kubrick.md) | Stanley Kubrick 库布里克 | Wide-angle one-point perspective, central symmetry, cold formalism, allegory |
| [04_kurosawa.md](04_kurosawa.md) | Akira Kurosawa 黑泽明 | Epic ensemble, humanism, weather as drama, dynamic action space |
| [05_scorsese.md](05_scorsese.md) | Martin Scorsese 斯科塞斯 | Urban energy, guilt, voice-over, kinetic camera, moral fall |
| [06_fellini.md](06_fellini.md) | Federico Fellini 费里尼 | Dream logic, circus parade, autobiographical fantasy, grotesque tenderness |
| [07_bergman.md](07_bergman.md) | Ingmar Bergman 伯格曼 | Interior psychological drama, face close-ups, existential silence |
| [08_tarkovsky.md](08_tarkovsky.md) | Andrei Tarkovsky 塔可夫斯基 | Poetic time, long takes, water and fire, spiritual search |
| [09_wong_kar_wai.md](09_wong_kar_wai.md) | Wong Kar-wai 王家卫 | Urban loneliness, missed connections, neon, fragmented memory, voice-over |
| [10_nolan.md](10_nolan.md) | Christopher Nolan 诺兰 | High-concept structure, time puzzles, large-format practical spectacle |
| [11_villeneuve.md](11_villeneuve.md) | Denis Villeneuve 维伦纽瓦 | Monumental scale, mist, geometric symmetry, low-rumble silence |
| [12_fincher.md](12_fincher.md) | David Fincher 芬奇 | Surgical control, teal-amber palette, procedural investigation, restrained dread |
| [13_refn.md](13_refn.md) | Nicolas Winding Refn 雷弗恩 | Neon color blocks, symmetric ritual framing, slow gaze, sudden violence |
| [14_bi_gan.md](14_bi_gan.md) | Bi Gan 毕赣 | Misty SW-China small towns, single ultra-long take, dream-memory loops, poetic voice-over |
| [15_zhang_yimou.md](15_zhang_yimou.md) | Zhang Yimou 张艺谋 | Saturated single-color fields, mass choreography as image, folk-ritual iconography |
| [16_hou_hsiao_hsien.md](16_hou_hsiao_hsien.md) | Hou Hsiao-hsien 侯孝贤 | Static distant long take, doorway depth, real-time duration, ellipsis over exposition |
| [17_park_chan_wook.md](17_park_chan_wook.md) | Park Chan-wook 朴赞郁 | Baroque revenge, improbable camera geometry, ironic beauty over cruelty, pattern density |
| [18_malick.md](18_malick.md) | Terrence Malick 泰伦斯·马力克 | Available light, wide wandering handheld at magic hour, whispered voice-over, associative montage |
| [19_michael_mann.md](19_michael_mann.md) | Michael Mann 迈克尔·曼 | Urban night as a cold luminous field, professional competence, loneliness as architecture |
| [20_coen_brothers.md](20_coen_brothers.md) | Coen Brothers 科恩兄弟 | Deadpan geometric dark comedy, wide low-mounted moves, fate as a flat joke |
| [21_guy_ritchie.md](21_guy_ritchie.md) | Guy Ritchie | Ensemble crime caper told by a wry narrator, wide lens in the face, name-card introductions, music-led cutting |
| [22_jeunet.md](22_jeunet.md) | Jean-Pierre Jeunet | Storybook world with an all-knowing narrator, very wide lens on centred faces, green-red-gold palette, likes-and-dislikes introductions, chain reactions |
| [23_demme.md](23_demme.md) | Jonathan Demme | Close-ups with the eyes straight into the lens, earned step by step; every bystander a person; music played inside the scene |
| [24_cunningham.md](24_cunningham.md) | Chris Cunningham | Picture cut to the track; one wrong body, face or machine made practically in a cold ordinary place; held stillness, then bursts on the beat |
| [25_glazer.md](25_glazer.md) | Jonathan Glazer | One controlling idea per piece; a fixed observer camera or a frontal face held for minutes; natural light; the event off-screen and carried by sound |
| [26_lasseter.md](26_lasseter.md) | John Lasseter | Camera at the small hero's height, every action side-on in silhouette one idea at a time, materials move only as they really would, songs comment from outside the scene |
| [27_docter.md](27_docter.md) | Pete Docter | Two worlds, two camera and colour languages (with DP Patrick Lin); saturation follows the lead's feeling; caricatured asymmetric acting; the big feeling in a wordless montage to one theme |
| [28_stanton.md](28_stanton.md) | Andrew Stanton | CG shot as if a crew had been there: anamorphic optics, shallow focus and racks, visible air; a small, nearly silent lead in a vast world carried by pantomime and sound |
| [29_bird.md](29_bird.md) | Brad Bird | Camera designed in the animatic; low waist-height lens and low horizon in a wide frame; the big thing shown in parts; eye led from cut to cut, fast, then one long silent held frame |
| [30_unkrich.md](30_unkrich.md) | Lee Unkrich | Cover every beat like a live-action editor, crosscut suspense toward a deadline, reveal with real-camera moves, strip colour to one or two hues at the peak |
| [31_clements_musker.md](31_clements_musker.md) | Ron Clements & John Musker | One caricaturist's line for the whole cast, held funny pictures, songs as story-moving set pieces with their own colour world, colour that flips with power, camera flown only through built worlds |
| [32_buck_lee.md](32_buck_lee.md) | Chris Buck & Jennifer Lee | Each number in one place: a long held opening, fast cutting at the release, the space changing state on the beat; a small figure under tall verticals in scope; cold blue-violet against warm crimson rooms |
| [33_howard_moore.md](33_howard_moore.md) | Byron Howard & Rich Moore | Mixed-size cast as speaking peers in one bright city; camera height changes per setup with steep up/down POV pairs; one rule per district; frame-timed gags in repeated locked setups |
| [34_adamson_jenson.md](34_adamson_jenson.md) | Andrew Adamson & Vicky Jenson | Stage the familiar fairy tale straight, then break it with one modern beat; the mismatched pair face the lens in a locked deadpan two-shot; symmetry only for the villain's order; each parody in its genre's camera; pop records as score; one sincere close-up lands |
| [35_sanders_deblois.md](35_sanders_deblois.md) | Chris Sanders & Dean DeBlois | Camera low and operated beside a small lead and a feared creature until wordless trust is earned, then flight: chaos, then a calm ride through vast backlit sky |
| [36_lord_miller.md](36_lord_miller.md) | Phil Lord & Christopher Miller (producers) with directors Bob Persichetti, Peter Ramsey, Rodney Rothman | CG rendered as a printed page: ink lines, halftone and hatching for light, colour-plate offset for focus, characters on twos against a smooth camera, lettering and panels in the shot, one held face |
| [37_oshii.md](37_oshii.md) | Mamoru Oshii 押井守 | 2D layout drawn as a real lens (low wide-angle, long-lens compression), dense city with near-still figures, glass and screens in frame, a wordless music montage, short heavy action bursts |

**Animation lenses (26-37).** Twelve modules direct animated work: five Pixar directors (26-30), three Disney duos (31-33), DreamWorks (34, 35), the Sony team behind a printed-page look (36) and Mamoru Oshii (37). They follow the same section order and YAML keys. Their prompts never ask for a studio's look by name; they describe rendering, shading, lens, light, palette and staging in production terms. Picture evidence for these modules is mostly storyboard frames of official uploads, so shot lengths are rough estimates by eye unless a module says a clip was measured. The Pixar lenses share a house process; each module says which choices are the director's and which belong to the studio or its department heads.

**Variety rule for several lenses on one brief.** Blind tests (docs/trials/director/anim-*) showed that the lenses stay recognisable but drift to one shared skeleton underneath. When several lenses direct the same brief, make them differ on purpose in: the reveal device, the palette arc, the sound shape (for example thump, silence, return), the shot count and where the long hold falls, and the inserts. One lens per scene still applies in production; this rule is for comparisons and tests.

## Module structure

Every module follows the same section order, so switching lenses is a diff and adding one is a template fill:

```markdown
## 一句话镜头 / Lens in one line              # bilingual, 20 words or fewer each
## 适用场景                                   # when to reach for it
## 反例：这不是什么 / What this lens is NOT     # the adjacent styles it gets confused with
## 核心风格关键词
## 叙事方法
## 镜头语言
## 灯光与色彩
## 剪辑节奏
## 声音与音乐
## 人物与表演
## 风格参数 / Style parameters                # machine-readable YAML override block
## 可迁移拍摄清单                              # 6-8 checkable imperatives
## 提示词模板 / Prompt templates               # 中文 brief (Steps 5/7) + EN i2v (Step 10) + EN keyframe (Step 8)
## 落地示例 / Worked example                   # the shared control scene, this lens
```

Two sections carry most of the practical weight:

- **反例 / What this lens is NOT** names the adjacent style each director gets confused with and states the mechanical difference. Kubrick and Fincher are both cold and controlled — one presses people into architecture with a wide lens and one-point perspective, the other isolates them as specimens with long-lens compression. That distinction is what makes an overlay produce a different film rather than a different adjective.
- **风格参数 / Style parameters** is a YAML block the main skill reads directly: lens kit in mm, a `depth` block (depth of field, foreground element, layers, focus, and `basis`: which lines are the module's own and which are the house default of a foreground element with narrow depth of field), preferred and forbidden camera moves, motion budget, shot-size bias, composition patterns, key quality and ratio, palette, average shot length, transition bias, sound policy, performance register, aspect bias, AI clip duration and prompt bias, and the negative-prompt additions that style requires.

Every module ends by directing the **same** control scene — a person stands at a closed apartment door holding something they intend to give away, hesitates, and leaves without knocking — so the files can be read side by side as answers to one question.

## See it in action

[example_comparisons.md](example_comparisons.md) takes a single scene and treats it under eight lenses back to back, with a matrix of what each one changes and a "choosing a lens" table covering every module. Load it at Step 4 whenever a lens has to be chosen — the user named two directors, or named none and wants to see what an overlay concretely buys. Every figure in it is quoted from a module; where they disagree, the module wins.

## How the main skill uses these

1. The user names a director or asks for "in the style of X" — or supplies one via `project.director_style` in the intake schema.
2. The main skill loads exactly one file and applies its `风格参数` block as the override set for:
   - Step 5 (Director's book): lens policy, camera grammar, lighting, palette, editing rhythm, sound, performance
   - Step 7 (Shot list): preferred shot families, camera moves, average shot length, aspect bias
   - Step 8 (Keyframe strategy): palette, key ratio, composition patterns, negative-prompt additions — every module ships a `Keyframe / still prompt` template, and the still is where the lens is actually fixed
   - Step 10 (AI video prompt construction): prompt bias, clip duration, negative-prompt additions
3. Precedence is **director lens > genre playbook > project tone > skill defaults**.
4. If no director is named, the main skill uses [../genre-playbooks.md](../genre-playbooks.md) and the project's own tone.

Only one style is active at a time. If a user names two, pick the one that better serves the scene's dramatic core, say so in one line, and note what the other would have changed — [example_comparisons.md](example_comparisons.md) exists to make that comparison in one read.

## Adding a new style

Create `NN_<slug>.md` in this directory using the section structure above, with a complete `风格参数` YAML block and the shared worked-example scene. Then register it in `SKILL.md` (frontmatter description, intake enum, Step 4 list), the table above, and the top-level `README.md` tables. Add an eval case that proves the overlay changes camera, palette, pacing, or sound versus the unstyled baseline, plus a copyright-safety assertion. Full instructions: [../../CONTRIBUTING.md](../../CONTRIBUTING.md).

The numbered prefix controls sort order; pick the next available number.

Modules 01-20 come from the upstream skill and are bilingual (Chinese headings and commentary, English parameters and prompts). From 21 on, modules are written in English only, with English headings in the same order: `Lens in one line`, `When to use it`, `What this lens is NOT`, `Core style keywords`, `Narrative method`, `Camera language`, `Lighting and colour`, `Editing rhythm`, `Sound and music`, `Character and performance`, `Style parameters`, `Transferable shot checklist`, `Prompt templates`, `Worked example`, and a closing `Sources` list. The main skill reads the `Style parameters` block and the prompt templates the same way in both.

Three conventions the twenty existing modules already follow, so a new one does not have to be special-cased:

- **`S` is reserved.** `S1`–`S4` mean the four prompt shapes in [../ai-video-tool-adapters.md](../ai-video-tool-adapters.md) and nothing else. Number the shots in a worked example `SH1`, `SH2`, … and any generation chain `CH1`, `CH2`, …
- **Keep the three prompt-template labels verbatim** — `镜头设计简报（中文，用于 Step 5 导演本与 Step 7 分镜）：`, `Image-to-video motion prompt（英文，用于 Step 10，接关键帧）：`, `Keyframe / still prompt（英文，用于 Step 8，接图像模型）：` — so a reader can tell at a glance which pipeline step each block feeds.
- **Restate the composition rule for 9:16 where the signature depends on a wide frame.** If the lens leans on lateral ranks, extreme lateral symmetry, or a figure sized as a percentage of frame height at distance, add one bullet at the end of `镜头语言` beginning `竖幅（9:16）改写：` saying what the rule becomes vertically — never that it is abandoned — and point the `aspect_bias` line at it with a comment. Modules 04, 06, 11, 15, 16 and 19 carry one; the rest do not need it. The general vertical grammar is owned by [../cinematic-language.md](../cinematic-language.md).
