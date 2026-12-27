# GitHub repositories checked

The outside projects looked at, and what to do with each. The newer review comes first and wins where they differ.

## Ten video editing repositories, checked on 25 December 2026

*From `repos/repos-review-2026-12-25.md`. [Sources and marks](../13-evidence/sources-and-labels.md#reposrepos-review-2026-12-25md)*

All ten are real. Their documentation was read and their code searched. Nothing was installed or run, and this was not a security audit. None of them replaces DaVinci Resolve.

### Worth trying, in this order
1. **[ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill)** cuts, captions and checks footage on your own computer. It was skipped on 22 December; that advice has changed. It can export a rough cut as a timeline that Resolve can import, and it lists Malayalam caption support. Captions, colour and loudness do not carry over in that timeline.
2. **[HyperFrames](https://github.com/heygen-com/hyperframes)** turns web code into motion graphics. It can export ProRes 4444 with transparency, so titles and maps can sit over footage in Resolve. It collects usage data, which can be turned off.
3. **[Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar)** has 99 animation styles made for Claude. The 3D map, transit map and travel poster styles suit travel videos. It makes finished films, and no transparent export was found. The films can be commercial, but its guides cannot be resold.

### Useful only for certain jobs

| Repo | What it does | When to use it |
|---|---|---|
| [rea-video](https://github.com/JuneYaooo/rea-video) | Breaks down how a video was made, shot by shot | Studying a reference reel in more depth than `reference-style-study` |
| [AutoClip](https://github.com/zhouxiaoka/autoclip) | Finds short clips in long recordings, and has code to export to Resolve | Podcasts, interviews and streams |
| [video-use](https://github.com/browser-use/video-use) | Cuts filler words and pauses from raw takes | Talking videos. It needs an ElevenLabs key and sends them the audio |

### Skip
- [OpenMontage](https://github.com/OpenMontageInc/OpenMontage) is a large system that mostly builds videos from generated or stock material, often through paid services.
- [OpenMotion](https://github.com/nexu-io/openmotion) remakes reference videos, mainly through its own cloud service, and overlaps with HyperFrames.
- [video-shotcraft](https://github.com/Vincentwei1021/video-shotcraft) and [brag](https://github.com/latent-spaces/brag) make promo videos for apps and websites.

### Before installing
- ffmpeg-skill needs Python 3.10 or newer; the shared environment is 3.9.6.
- HyperFrames needs Node.js 22.19 or newer.
- Lemo-Opuscar needs Python 3.11, Node.js 20 and FFmpeg 7, or newer.
- Suggestion: test ffmpeg-skill first on one short clip, in its own separate environment.

## Three GitHub skill repos: what they do and what we kept

*From `other-notes/skill-repos.md`. [Sources and marks](../13-evidence/sources-and-labels.md#other-notesskill-reposmd)*

Read on 22 December 2026. Nothing from them was installed or run. This was not a full security audit; nothing malicious was seen.

| Repo | What it does | Decision |
|---|---|---|
| kajisho5/ffmpeg-skill (MIT) | 41 tools to cut, caption, resize, fix loudness and check exports without Resolve | Skip for now. Useful for many clips in bulk |
| remotion-dev/skills (no licence file found) | Guides for making animation in Remotion, which builds video from React code | Keep for later, mainly for maps and 3D terrain. Do not copy its text |
| kajisho5/remotion-ffmpeg-skill (MIT) | Animated captions, jump cuts and beat-timed graphics | Skip. Overlaps most with the existing skills |

### What they would need
- Both kajisho5 skills need Python 3.10 or newer. The shared environment is 3.9.6.
- ffmpeg-skill needs a full FFmpeg install. Remotion needs Node.js.
- Avoid `npx ffmpeg-skill setup`: it can install FFmpeg through Homebrew by itself.
- ffmpeg-skill tells Claude never to run FFmpeg directly, which clashes with the Shorts skills.
- Remotion is free for individuals and companies of up to 3 people. Check again before using it.

### What we kept
The useful ideas were written again as our own tools in `video-toolkit/`: route map, render checker, loudness fixer and separate transparent layers. Sources are in `video-toolkit/CREDITS.md`.
