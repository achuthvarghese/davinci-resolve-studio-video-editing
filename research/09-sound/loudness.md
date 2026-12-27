# Loudness

Levels while mixing and for export.

## Levels and loudness

*From `editing-craft/sound.md`, section 5. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftsoundmd)*

| Unit | Meaning | Use |
|---|---|---|
| dBFS (sample peak) | Highest stored sample | Editing headroom |
| dBTP (true peak) | Estimated peak between samples after playback/encoding | Final ceiling |
| LUFS = LKFS | Loudness over time; "integrated" = whole programme | Final delivery |
| LU | A difference in loudness; 1 LU = 1 dB of gain | Speech-to-music gap |

"-14 dB" with no unit is meaningless. Two files with equal peaks can differ greatly in loudness.

| Destination | What is **published** | Status |
|---|---|---|
| YouTube | Help describes Stable volume and Voice boost but gives **no LUFS number** [verified: https://support.google.com/youtube/answer/16619284?hl=en] | -14 LUFS playback is **measured** with Stats for Nerds [practice: https://productionadvice.co.uk/youtube-music/] |
| Instagram, TikTok, Facebook | No official LUFS figure found | Treat any quoted number as third-party |
| Apple Podcasts | -16 LKFS ±1 dB, true peak ≤ -1 dBFS [verified: https://podcasters.apple.com/support/audio-requirements] | Official |
| EBU R 128 v5 | -23.0 LUFS (±1.0 LU where exact is impractical, e.g. live), ≤ -1 dBTP in production [verified: https://tech-qual.ebu.ch/files/live/sites/tech/files/shared/r/r128v5_0.pdf] | European broadcast |
| EBU streaming supplement v2 | -23 by default; -20 to -16 as an interim range [verified: https://knowledgehub.ebu.ch/files/live/sites/tech/files/shared/r/r128s2v2_0.pdf] | Broadcasters' streams, not social rules |
| ATSC A/85:2026 | -24 LKFS when nothing else is agreed, about ±2 dB, below -2 dBTP; long-form measured on dialogue, short-form on full mix [verified: https://www.atsc.org/wp-content/uploads/2026/07/A85-2026-07.pdf] | US TV. Streaming annex exists but was not readable |
| AES TD1008 | -18 LUFS speech/mixed, -16 music [practice: https://productionadvice.co.uk/td1008/] | Recommendation for audio streaming; secondary source |

**What to export** [judgement]
- YouTube, Shorts, Reels, TikTok, Facebook: one master around **-14 LUFS integrated, true peak ≤ -1 dBTP**. This is a practical convention, **not a platform rule**.
- If reaching -14 needs heavy limiting, accept -16 to -18. A quiet travel film may stay quieter.
- Podcast version: -16 ±1. Broadcast: follow the client's written spec.
- Never add gain to an already loud file to "beat" normalization.
- Working level: speech peaks roughly -10 to -6 dBFS. One Resolve trainer mixes to -4 dB peaks and -14 LKFS for social [practice: https://larryjordan.com/articles/optimizing-dialog-for-quality-and-levels-in-davinci-resolve/].

## Loudness

*From `clips-and-motion/02-hooks-retention.md`. [Sources and marks](../13-evidence/sources-and-labels.md#clips-and-motion02-hooks-retentionmd)*

| Platform | Official target found | Reported by others |
|---|---|---|
| YouTube | None found | About -14 LUFS reference; louder is turned down, quieter not raised [secondary] https://www.forasoft.com/learn/audio-for-video/articles-audio/lufs-targets-per-platform-2026 |
| TikTok, Instagram | None found | Around -14 LUFS is an estimate on thin evidence; same source |

- YouTube "Stats for nerds": positive content loudness means turned down; negative means *not* turned up. Older test, 2017, updated 2022. [secondary] https://productionadvice.co.uk/stats-for-nerds/
- The first source also reports a separate YouTube "Stable Volume" leveller on Android and TV, so playback can differ by device.
- Export default [craft]: about -14 LUFS integrated, true peak no higher than -1 dBTP. Say "common practice", never "YouTube requires".

## Loudness in Resolve

*From `editing-craft/guide-resolve-2-sound-deliver-studio-tools.md`, section 1.5. [Sources and marks](../13-evidence/sources-and-labels.md#editing-craftguide-resolve-2-sound-deliver-studio-toolsmd)*

| Unit | Meaning |
|---|---|
| dBFS | Momentary level; 0 is the digital maximum |
| dBTP (true peak) | The highest point the played-back wave really reaches |
| LUFS | How loud it *feels* over time. "Integrated" = the whole video |

**Normalise** means moving a clip's volume to a target without changing its dynamics. Right-click > **Normalize Audio Levels**. *Independent* adjusts each clip separately; *Relative* moves the group together. Use it to even out speech clips. Do not normalise speech and music to the same number: the balance disappears.

**Measure the finished mix.**
1. Project Settings > Fairlight: set the target. It starts at −23 LUFS, a European TV level.
2. For online video use about **−14 LUFS integrated, true peak no higher than −1 dBTP**. This is a working habit, not a confirmed platform rule; see `sound.md`.
3. In the loudness meter press Reset and play the **whole** video.
4. Read *Integrated*. Too quiet: raise the bus. Peaks too high: use the limiter.
