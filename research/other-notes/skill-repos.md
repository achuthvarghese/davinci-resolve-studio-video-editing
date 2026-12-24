# Three GitHub skill repos: what they do and what we kept

Read on 22 December 2026. Nothing from them was installed or run. This was not a full security audit; nothing malicious was seen.

| Repo | What it does | Decision |
|---|---|---|
| kajisho5/ffmpeg-skill (MIT) | 41 tools to cut, caption, resize, fix loudness and check exports without Resolve | Skip for now. Useful for many clips in bulk |
| remotion-dev/skills (no licence file found) | Guides for making animation in Remotion, which builds video from React code | Keep for later, mainly for maps and 3D terrain. Do not copy its text |
| kajisho5/remotion-ffmpeg-skill (MIT) | Animated captions, jump cuts and beat-timed graphics | Skip. Overlaps most with the existing skills |

## What they would need
- Both kajisho5 skills need Python 3.10 or newer. The shared environment is 3.9.6.
- ffmpeg-skill needs a full FFmpeg install. Remotion needs Node.js.
- Avoid `npx ffmpeg-skill setup`: it can install FFmpeg through Homebrew by itself.
- ffmpeg-skill tells Claude never to run FFmpeg directly, which clashes with the Shorts skills.
- Remotion is free for individuals and companies of up to 3 people. Check again before using it.

## What we kept
The useful ideas were written again as our own tools in `video-toolkit/`: route map, render checker, loudness fixer and separate transparent layers. Sources are in `video-toolkit/CREDITS.md`.
