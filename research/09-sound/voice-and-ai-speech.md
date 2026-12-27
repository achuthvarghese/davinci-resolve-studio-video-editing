# Voice and AI speech

Why a voice sounds human or artificial, and every word needed to describe and fix it. Researched 28 December 2026.
The working steps are in the [`natural-voice-sound`](../../skills/natural-voice-sound/SKILL.md) skill. General dialogue mixing stays in [sound and music](sound-and-music.md#speech), and Fairlight's controls in [sound in Resolve](sound-in-resolve.md).

**Marks:** **[S1]** and so on: source at the end, read as an extract, so check wording before quoting. **[tested]** measured here. **[craft]** our starting value or plain-word explanation, no source.
Words marked **+** were not in the user's list and were added because the goal needs them.

## What was wrong in the test video

"Why are sunsets red?" was judged off-putting or AI-made. Its nine voice lines (Mac built-in voice "Daniel"), the mix and the sound script were measured. Nobody at this end can hear the file, so these are likely causes, not proof.

| Measured [tested] | Result | Meaning |
|---|---|---|
| File rate of the voice | 22,050 Hz | Nothing real above 11 kHz: dull, and EQ cannot restore it |
| 13 pauses inside the lines | All 0.20 to 0.23 s; variation 6% | The clearest machine habit: comma, full stop and question mark all wait the same time |
| Level in the pauses | -78 dBFS | The gaps are dead |
| Pitch movement | 9.3 semitones (middle 80%) | **Not** flat. Where the pitch falls may still be wrong, which numbers do not show |
| Voice against music | Gaps between lines are about 15 dB lower than speech | The balance is reasonable. Turning music down would not fix it |
| Birds | Pure tones, repeated every 0.13 s | Sounds electronic |
| Music | Added pure tones, equal note strengths, exactly on the beat | Sounds like a machine playing |

**Finishing test [tested]:** four lines were cut at their pauses, given uneven gaps (0.16 to 0.85 s), slowed or sped by up to 5%, then high-passed, compressed, de-essed and laid on room tone with a small room 18 dB down.
Pause variation rose from 35% to 41% over the joined lines, and the pause floor from -88 to about -55 dBFS. With a light de-esser before the compressor, "s" came out harsher than at the start; a stronger one **after** it fixed that. The top end did not come back, and stress did not change. 

**Listening result, 28 December 2026 [tested]:** the user compared both versions, could not tell them apart, and said both still sound computerised. The numbers changed but the impression did not. **Finishing cannot rescue this voice; replace it.** It also means `voice_check.py` passing is no sign that a voice sounds human.

## Speech and vocal expression

| Word | Plain meaning | Why it matters for a natural voice |
|---|---|---|
| **Prosody** | The rhythm and melody of speech: stress, rhythm, intonation and phrasing together [S1] | The main difference between reading words and meaning them. Natural pitch movement was rated far more natural than flat pitch in a 16-listener test, but was harder to understand in noise [S2] |
| **Inflection** | Pitch change that shows intent [S3] | A question, doubt or a joke needs its own shape |
| + Intonation, pitch (F0), pitch range | The melody over a phrase; how fast the vocal folds vibrate; how far it moves | "Lacking intonation" and "unexpected intonation" are both listener complaints [S4]. More movement is not always better |
| + Stress, emphasis, focus | Which syllable or word stands out | Stress on an already known word is marked as an error [S4] |
| **Cadence** | The flow, and how a phrase comes to rest [craft] | Every line falling the same way makes a sing-song |
| + Declination, final lowering | Pitch drifts down through a sentence and drops at the end [craft] | Lines made separately each restart high, so a paragraph sounds like a list |
| + Rhythm, tempo, speaking rate | Speaking rate includes pauses; articulation rate leaves them out. English averages about 4 syllables a second; BBC bulletins about 168 words a minute [S5] | Consistent pacing was heard as robotic, changing pace as human [S6] |
| + Pause, phrasing | Where speech is grouped and rests | Awkward pauses were a top complaint, mostly at punctuation [S4] |
| **Timbre** | The colour of a voice: rough, smooth, nasal, raspy [S3] | Must suit the story. "Too smooth" and "too crisp" were often labelled AI [S6] |
| **Formants** | Resonances of the mouth and throat; the first three identify vowels [S3] | Shifting pitch without protecting formants gives a chipmunk or giant [craft] |
| **Paralinguistics** (paralanguage) | How something is said: pitch, loudness, timbre, rhythm, silence [S3] | Sighs, laughs and hesitation carry attitude |
| + Breath | Air heard between phrases | Listeners take it as human [S6], yet adding it did not raise overall naturalness: 3.37 against 3.35 out of 5 [S7] |
| + Fillers, disfluency | "Um", restarts, clicks | Heard as human [S6], but lower how certain the speaker sounds [S8]. Rarely right for narration |
| **Vocal fry** (a kind of creaky voice) | Very low, strongly damped pulses that can be heard one by one [S9] | A little at a phrase end is normal. Constant fry is distracting. Do not remove it as noise |
| + Breathiness, phonation | How fully the vocal folds close [craft] | Closeness and warmth |
| + Jitter, shimmer, harmonics-to-noise ratio | Tiny changes in pitch and loudness; tone against noise | Used by AI-voice detectors. In that data the **fakes** had more jitter and shimmer, so adding wobble is not a cure [S10] |
| + Microprosody | Pitch bumps of 1 to 2 semitones caused by the sounds themselves | Real but small: preferred 53.2% of the time, with no clear effect in full sentences [S11] |
| **Phonemes** | The separate sounds of a language | A wrong one means a wrong name. Fix by respelling or phonetic entry |
| + Coarticulation, connected speech, reduction | Sounds blend; "going to" becomes "gonna"; small words weaken [craft] | Every word fully pronounced sounds like a machine |
| + Articulation, plosives | Clarity; bursts of air on p, t, k, b, d, g | Pops need a high-pass or a pop filter |
| **Sibilance** | Strong energy on s, sh, ch, about 5 to 10 kHz [S3] | Compression makes it harsher. See de-essing below |
| + Accent, dialect, code-switching | Regional sound; mixing Malayalam and English | Most English voices mispronounce Indian names. Check by ear |
| + Intent, subtext | What the speaker wants the listener to feel [craft] | Human delivery follows meaning. Write it beside each line |

## AI voice and synthesis

| Word | Plain meaning | Use |
|---|---|---|
| **Text-to-Speech (TTS)** | Text in, voice out | Good for short, well-written lines. The model guesses the meaning |
| + Concatenative or older voices, neural voices | Joined recorded pieces, or a model that generates sound [craft] | Prefer neural |
| **Speech-to-Speech (S2S)**, + voice conversion, voice changer | Your performance drives another voice | Best way to control stress and timing. In Resolve this is Voice Convert: it keeps inflection, pitch variation and emotion; the driver's accent carries over [S12] |
| **Zero-shot voice cloning**, + instant clone | Copies a voice from a short sample without training | Resolve's Speech Generator uses 10 to 20 s [S13]; ElevenLabs instant clone under 2 minutes [S14] |
| + Trained or professional clone | A model trained on one voice | About 10 minutes for Resolve Voice Convert [S12]; about 30 for ElevenLabs professional [S14] |
| **Stability** | How steady and repeatable delivery is | Low: emotional, erratic. High: monotone. Suggested start 50 [S15] |
| **Expressiveness / style exaggeration** | Pushes the speaker's style | ElevenLabs advises 0 [S15]. In Resolve, **Variation** controls rhythm, intonation and emotion [S13] |
| **Similarity boost** | How closely it copies the sample | Too high also copies noise and faults [S15] |
| + Speaker boost, speed | Extra likeness; pace | Subtle effect; speed 0.7 to 1.2, worse at the ends [S15]. Not offered for v3 |
| + Seed, Generation ID, takes | The number that repeats one performance | Resolve: same ID, same performance [S13]. ElevenLabs settings do not guarantee the same result [S15] |
| **SSML** | Tags for pause, speed, pitch, stress and pronunciation | Marks are "merely indications rather than absolutes" [S16]. Azure `break`: up to 20 s; named strengths 250 to 1,250 ms [S17]. Not every voice obeys |
| + Audio tags, prompting, punctuation | `[whispers]`, `[sighs]`; ellipsis for weight; capitals for stress | ElevenLabs v3 and v4 use these and do not support SSML breaks [S18] |
| + Text normalisation | Turning "5 km" or "2026" into words | Write numbers out. Larger models do better [S18] |
| + Pronunciation dictionary, IPA, alias | Fixed readings for names | Make one for each project's place names |
| + Context, long-form continuity | Whether each line knows its neighbours | Generate paragraphs, or supply neighbouring text [craft] |
| **Vocoder** | The last stage, which turns a sound picture into a waveform [S19] | You cannot set it, only choose another model |
| + Acoustic model, mel spectrogram | The stage that plans sound, and that picture of sound [craft] | Background only |
| **Audio artifacts** | Metallic, buzzing, smeared or watery sound | Vocoders cause aliasing up high and blurred harmonics [S19]. Regenerate; do not EQ |
| + Over-smoothing | The model averages many readings [craft] | Correct but lifeless. Try more expression or another take |
| + Bandwidth | The highest sound really present | 24 kHz models stop at 12 kHz, whatever the export says |
| + Naturalness score (MOS) | Average listener rating, 1 to 5 | Different tests cannot be compared [craft] |
| + Consent, disclosure, licence | See the last section | Before publishing |

## Mixing and post-production

Values already covered elsewhere are linked, not repeated.

| Word | Plain meaning | For an AI or studio-clean voice |
|---|---|---|
| **Room tone** | The sound of a quiet room | Under the whole narration at about -65 to -55 dBFS [craft]. See [cuts, effects, silence](sound-and-music.md#cuts-effects-silence-judgement-unless-marked) |
| + Noise floor | Level when nobody speaks | Digital silence between words sounds like a fault |
| **EQ**, + high-pass | Tone balance; removing rumble | High-pass 60 to 90 Hz [S20]. More in [clean-up values](sound-and-music.md#dialogue-clean-up-cautious-starting-values) |
| + Masking | One sound hiding another | Thin the music at 1 to 4 kHz before raising the voice |
| **Compression** | Makes loud parts quieter | 3:1, 20 ms, 150 ms, at most about 6 dB, and do not squash voice-over [S20]. AI voices are often even already |
| **Dynamic range** | Distance from soft to loud | Too little is tiring. Leave soft words soft |
| + Clip gain, gain staging | Level before effects | Match lines first |
| **De-essing** | Lowers only the "s" | 3 to 8 kHz [S20]. After the compressor here [tested] |
| **Reverb**, + early reflections, pre-delay | The room's reply; its first echoes; the wait before them | One reverb maker suggests blending room tone in, at 4 to 10% wet, and fewer early reflections if it echoes [S21] |
| + Impulse response, convolution, worldising | A captured real room; playing sound in a real place and recording it | The most believable match [craft] |
| + Dialogue Matcher | Copies tone, level and room from one clip to another. Studio [S12] | Match narration to real speech in the film |
| **Noise gate**, + expander | Closes, or gently lowers, between words | Avoid gates on narration: they remove breaths. An expander is gentler |
| + Limiter, true peak, LUFS | Final safety and loudness | See [loudness](loudness.md) |
| + Saturation | Slight added harmonics | A touch adds warmth to a thin voice; easily overdone [craft] |
| + Crossfade, declick | Joining without clicks | 5 to 10 ms at every voice cut |
| + Ducking | Music drops under speech | See [music under speech](sound-and-music.md#music-under-speech) |
| **Sample rate** | Measurements a second; half of it is the highest sound | Work at 48 kHz. Converting 22 kHz up adds nothing |
| **Bit depth** | Steps of loudness | 24-bit while working. It does not change how human a voice is |
| + Codec, bitrate | Compression of the file | Avoid making the voice as a low-rate MP3 and compressing it again |
| + Mono, phase | One channel; cancelling waves | Keep narration mono and centred |

## Music and effects that sound artificial

[craft] The same causes apply: exact repetition, equal strength, no room, pure tones.
- **Humanise**: vary note strength, timing and tone. **Round robin** uses a different recording each time a note repeats.
- **Quantise** means placing notes exactly on the grid. All of them there sounds mechanical.
- Use real recordings of birds, sea and wind. Sound made from code is fine for a rough cut.

## Which voice to try

Nothing here was downloaded, heard or bought by us. Checked 28 December 2026; check again before paying.
"Votes" is the Artificial Analysis Speech Arena score: people hear two voices read the same text, blind, and pick the more natural one [S28].

| Option | Votes | Download | Cost | Published videos | Hear it first |
|---|---|---|---|---|---|
| Own recording | - | None | Free | Yours | Yes |
| Own performance through Resolve Voice Convert | Not listed | Support files, size not found; needs about 10 minutes of speech and up to a few hours to train [S12] | In Studio | Consent of the voice's owner; read Blackmagic's terms | No sample found |
| **Eleven v4** | **1342**, 5th; first is 1360 | None, online | Free about 10 minutes a month; Starter reported at $6 a month for about 30 minutes [S29] | Paid plans include a commercial licence, kept for what was made while subscribed; free plan does not and needs credit in the title. Beta features are excluded [S30][S31] | Yes, on its site |
| Resolve Speech Generator | Not listed. One comparison calls it good, not the most realistic [S32]; a reviewer called half its voices robotic [S22] | About 1.6 GB | In Studio | One site says no extra limit beyond the Studio licence [S32]; terms not read | No sample found |
| Kokoro-82M | 1060, 75th | About 0.36 GB, plus Python packages [S33] | Free | Apache 2.0 [S24] | Sample and demo linked from its page |
| Chatterbox (Mac version) | 1021, 93rd | About 4 GB [S34] | Free | MIT; hidden watermark in the sound [S35] | Demo page |
| Qwen3-TTS | 929, 102nd | Size not found | Free | Apache 2.0 [S36]; official page targets NVIDIA cards | Online demo |
| Indic Parler-TTS (Malayalam) | Not listed; native speaker score 86.5 fine-tuned [S25] | Size not found | Free | Apache 2.0; must accept access terms; its page recommends a newer model | Not checked |
| Mac built-in voice | Not listed | None | Free | See licence below | The voice that failed |

**Choice [craft]:** for a natural English narrator without recording, try Eleven v4 first. Of the free voices that run on this Mac, Kokoro is lightest and scored highest.
A sales page says Chatterbox beat ElevenLabs in a blind test, with no details; the independent votes above say the opposite.

## Consent, labels and licence

- YouTube asks for disclosure when realistic content makes a real person appear to say something they did not. "Cloning one's own voice to create voice overs or dubs" is on its minor list. The page did not mention ordinary text-to-speech [S26]. Other label rules: [platform rules](../11-export-and-checks/platform-rules.md).
- Blackmagic: get permission before using a real person's voice, and pay voice talent fairly [S13].
- Apple's macOS **10.12** licence: system voices only while running the software and for original content for "personal, non-commercial use" [S27]. The licence of the current macOS was **not read**. Read it before publishing.

## Can listeners tell?

In one 2026 study of 22 people, only 37.5% of answers were right; most AI clips were called human, and most human clips AI [S6]. These were short scam-call scripts, not narration. Clear, warm and well-timed is a better target than "undetectable".

## Still open

- Compare Eleven v4 and one other voice on two lines of the sunset script, judged by the user.
- `voice_check.py` has only seen one synthetic voice. Run it on a human narration and correct its limits.
- The finishing chain was built in FFmpeg, not Fairlight.
- Malayalam narration was not tested.

## Sources

S1 https://arxiv.org/pdf/1704.02565 ·
S2 https://pmc.ncbi.nlm.nih.gov/articles/PMC6802860 ·
S3 https://www.sfu.ca/sonic-studio/WSPDatabase/AnalysisDVD/Handbook%20Tutorial/SpeechAcoustics.html ·
S4 https://arxiv.org/pdf/2107.02527 ·
S5 https://en.wikipedia.org/wiki/Speech_tempo (secondary) ·
S6 https://arxiv.org/pdf/2602.20061 ·
S7 https://arxiv.org/html/2402.00288v2 ·
S8 https://www.isca-archive.org/interspeech_2023/elmers23_interspeech.pdf ·
S9 https://pages.ucsd.edu/%7Emgarellek/files/Keating_etal_2015_ICPhS.pdf ·
S10 https://arxiv.org/pdf/2502.14726 ·
S11 https://www.vocaltractlab.de/publications/krug-2021-jasa.pdf ·
S12 https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_20_New_Features_Guide.pdf ·
S13 https://documents.blackmagicdesign.com/SupportNotes/DaVinci_Resolve_21_New_Features_Guide.pdf ·
S14 https://elevenlabs.io/docs/eleven-api/concepts/voice-cloning ·
S15 https://elevenlabs.io/docs/eleven-creative/playground/text-to-speech.md ·
S16 https://www.w3.org/TR/2009/CR-speech-synthesis11-20090827 ·
S17 https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-synthesis-markup-structure ·
S18 https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices.md and https://elevenlabs.io/docs/best-practices/prompting/controls ·
S19 https://arxiv.org/html/2407.04575v1 ·
S20 https://shopify.izotope.com/community/blog/mixing-audio-for-video-part-3-tools-of-the-trade ·
S21 https://www.izotope.com/en/learn/7-tips-for-making-dialogue-more-believable-with-exponential-audio-reverbs ·
S22 https://digitalproduction.com/2026/08/17/hearing-voices-what-can-ai-in-davinci-resolve-21-do-for-you.md ·
S23 https://davinciresolveclub.com/davinci-resolve-text-to-speech.md ·
S24 https://huggingface.co/hexgrad/Kokoro-82M ·
S25 https://huggingface.co/ai4bharat/indic-parler-tts ·
S26 https://support.google.com/youtube/answer/14328491?hl=en ·
S27 https://www.apple.com/legal/sla/docs/macOS1012TouchID.pdf ·
S28 https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice ·
S29 https://www.gradually.ai/en/elevenlabs-pricing/ (secondary) ·
S30 https://elevenlabs.io/docs/help-center/legal/can-i-publish-the-content-i-generate-on-the-platform.md ·
S31 https://elevenlabs.io/docs/help-center/account/general/what-happens-to-my-content-after-my-subscription-ends ·
S32 https://tryuncle.com/learn/davinci-resolve/best-ai-voice-generator-for-davinci-resolve-voiceovers.md (secondary) ·
S33 https://huggingface.co/hexgrad/Kokoro-82M/tree/main ·
S34 https://pypi.org/project/chatterbox-mlx/ ·
S35 https://pypi.org/project/chatterbox-tts/ ·
S36 https://github.com/QwenLM/Qwen3-TTS
