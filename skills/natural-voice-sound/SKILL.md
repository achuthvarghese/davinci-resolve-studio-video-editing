---
name: "natural-voice-sound"
description: "Make narration sound human instead of AI-generated. Use for any text-to-speech, cloned, converted or recorded voice-over, a voice that sounds robotic, flat, harsh or pasted on, or synthetic music and effects."
---

# Natural voice sound

Marks: **(D)** documented by the maker or a study, **(T)** tested here on 28 December 2026, **(J)** judgement: a starting value, set by ear.
Sources and the full word list: `research/09-sound/voice-and-ai-speech.md` on the `research` branch of
https://github.com/achuthvarghese/davinci-resolve-studio-video-editing.

## 1. The rule

Fix in this order: **voice source, performance, timing, mix, room**. Each step can only polish what the step before gave it.
EQ, compression, new pauses, room tone and reverb **do not rescue a basic computer voice**. We tried all of them on the Mac's built-in voice; the listener heard no difference and it still sounded computerised (T).
So if the voice itself sounds like a machine, go straight to section 3 and replace it. Sections 4 and 5 polish a voice that is already good.

Choose the source by what the video needs:

| Source | Naturalness | Use when |
|---|---|---|
| The person's own recording | Best | Default for travel, opinion and personal stories, and for Malayalam or mixed speech |
| Own performance, converted to another voice (speech-to-speech) | Keeps real timing and emotion (D) | They want a different voice but can act the lines |
| Modern neural text-to-speech | Varies widely by model, so choose with a blind listening ranking and your own script | No one can record |
| A computer's basic built-in voice | Poor | Timing drafts only. Never the final |

**Ask before** downloading a voice model, opening a paid service or cloning a voice. Say what it is, its size or price, and its licence.

## 2. Find the cause first

Listen once with eyes closed, then run the checker on the voice **alone**, without music. It is in the same repository; without it, use the table by ear.

```
/path/to/venv/bin/python video-toolkit/voice_check.py line_01.wav line_02.wav
```

| What you hear | Likely cause | Fix |
|---|---|---|
| Flat, bored, "reading" | Little pitch movement; stability too high | More expression, another take, a different voice |
| Sing-song: every line falls the same way | Repeated intonation | Vary sentence length; mix takes; make lines depend on each other |
| Wrong word stressed | The model does not know what is new information | Rewrite so the key word comes last; mark emphasis; speech-to-speech |
| Machine rhythm | Every pause the same length | Re-time pauses by meaning (section 4) |
| Never breathes | Breaths missing or cut | Leave space; keep the voice's own breaths; do not gate |
| Dull, like a phone | 22 or 24 kHz voice, or a low-quality export | Better voice or export. EQ cannot restore it |
| Metallic, watery, buzzing | Vocoder artifacts, or too much noise removal | Regenerate; lower Voice Isolation |
| Harsh "s" | Sibilance, made worse by compression | De-ess after compression |
| Pasted on top of the picture | No room, digital silence in gaps | Room tone and a very small room (section 5) |
| Tone or speed jumps between lines | Lines generated separately | Same voice, settings and model; give the neighbouring text; match levels |
| Wrong name or number | Text normalisation | Spell it out, respell it, or use a pronunciation entry |
| Voice is fine, video still feels fake | Synthetic music, birds, whooshes | Section 6 |

## 3. Write and perform for the ear

- Write as people talk: contractions, one idea a sentence, uneven sentence lengths. Read it aloud and cut whatever trips you (J).
- Give each line an intention: explain, tease, warn, wonder. Note the one word that carries the meaning.
- Put new information last. Do not stress a word the viewer already heard; listeners mark that as an error (D).
- Punctuation is timing: comma short, full stop long, question mark for a real question. Listeners notice awkward pauses at punctuation most (D).
- Spell out numbers, units, abbreviations and place names. Check Malayalam and other Indian names by ear.
- Generate a paragraph at a time where possible, so lines connect. Make three takes of important lines and choose by ear.
- Speed: about 150 to 170 words a minute suits narration (J); BBC bulletins were measured near 168 (D). Slow a key line instead of the whole script. Slowing everything made speech less natural in one study (D).

### Choose the model before the settings

Blind votes on Artificial Analysis, read 28 December 2026 (D; higher is more natural, and the list changes often):
Eleven v4 1342, Eleven v3 1199, Kokoro 1060, Chatterbox 1021, Qwen3-TTS 929. Resolve's Speech Generator was not seen in that list.
The free models that run on a Mac are well behind the best online ones. Test **two of your real lines** in each candidate, and let the person choose by ear before making the rest.

### Settings by tool

**ElevenLabs** (D): choosing the voice matters most. Stability 50 is the suggested start; lower gives more emotion and more mistakes, higher gets monotone.
Keep Style exaggeration at 0. Similarity too high copies noise from a poor sample. Speed 0.7 to 1.2, with quality loss at the ends.
Eleven v3 and v4 take tags such as `[sighs]` and ignore SSML breaks; use ellipses and line structure. Similarity, Speaker Boost and Speed do not apply to v3. Results differ each time, even with the same settings.

**Resolve Studio Speech Generator** (D): Timeline > AI Tools > Speech Generator. It needs a download of about 1.6 GB. Four built-in voices, English only when tested by others.
350 characters a run, so split at sentence ends. Raise **Variation** for more melody; 0 is closest to the reference voice. **Generation ID** is a take: note the good ones.
A custom voice uses 10 to 20 seconds of clean WAV. A reviewer found the second voice of each gender less robotic.

**Resolve Studio Voice Convert** (D): record the lines yourself, then right-click the clip > Voice Convert. Your timing, inflection and emotion stay.
Training needs about 10 minutes of clean speech. **Tight Matching to Source** follows your pitch exactly; with it off, **Pitch Variance** sets how lively it is. A reviewer preferred about 1.2 to 1.3. Your accent carries over.

**SSML voices** such as Azure (D): `<break time="400ms"/>`, `<prosody rate="95%" pitch="+2%">`, `<emphasis>`, `<phoneme>`. SSML gives hints, not orders, and newer voices ignore some tags.

**Mac `say`** (D): `-r` sets words a minute. For drafts only; see licence in section 7.

## 4. Re-time by meaning

Cut at the pauses and give each its own length. Starting values (J):

| Where | Pause |
|---|---|
| Comma inside one thought | 0.15-0.30 s |
| Between sentences | 0.35-0.60 s |
| After a question, before its answer | 0.6-1.0 s |
| Before a reveal, or a new idea | 0.7-1.2 s |

- No two neighbouring pauses the same. Let pictures and natural sound fill the longer ones.
- Keep breaths at natural points, 6 to 12 dB lower if they distract. Never paste one identical breath everywhere.
- Added "um" and breaths are not a cure: breaths did not raise overall naturalness in one test, and fillers made a speaker sound less certain (D).
- Fade every cut 5 to 10 ms. Change speed by no more than about 5% a phrase.
- Re-time **before** locking captions and picture, because the length changes.

## 5. Mix

Do each step only if you hear the problem. Compare at matched loudness.

1. **Level lines** with clip gain so neighbours match.
2. **High-pass** at 70 to 90 Hz. Cut 1 to 3 dB near 200 to 400 Hz if boomy.
3. **Compressor** 2.5:1 to 3:1, attack 20 ms, release 150 ms, 3 to 6 dB at most. Synthetic voices are already even, so often use less.
4. **De-ess** after it, in 4 to 9 kHz, a few dB on "s" only.
5. **Small room**: a short reverb, 0.2 to 0.4 s, 15 to 20 dB under the voice, low end removed. You should miss it when muted, not notice it when on. Drier for close narration, more for a voice that belongs in the scene.
6. **Room tone** under the whole narration, about -65 to -55 dBFS, without gaps. A real recording of a quiet room is best.
7. **No noise gate** on clean narration: it removes breaths and makes gaps dead. If one is needed, use a gentle expander.
8. **Music** about 15 LU under the voice. Then final loudness: see `video-editing-craft`, section 9.

Work at **48 kHz, 24-bit**. Converting a 22 kHz voice to 48 kHz does not add detail. Do not run Voice Isolation on a clean AI voice.

**In Resolve**: clip EQ and De-Esser on the voice track, Dynamics in the mixer, Fairlight FX > Reverb at a low wet level, room tone on its own track.
**Dialogue Matcher** (Studio) copies the tone and room of a real clip onto the narration, useful when both appear in one film.

## 6. Music and effects can sound fake too

- Music built from pure tones with every note equal and exactly on the grid sounds like a machine. Use a real recording, or vary loudness, timing and tone from note to note.
- Birds, wind or footsteps made from code are placeholders. Record the real place, or use a licensed recording. Never repeat one sound at equal gaps.
- Use fewer effects. Three real sounds beat ten synthetic ones (J).

## 7. Consent, labels and licences

- Clone or convert only a voice whose owner agreed. Blackmagic asks for permission and fair pay (D).
- YouTube says realistic content that makes a real person appear to say something they did not must be disclosed. It lists cloning **your own** voice for a voice-over as not needing it (D). Check each platform on upload day.
- Apple's macOS 10.12 licence allowed its system voices only for **personal, non-commercial** projects (D). The current version was not checked: read it before publishing one.
- For any other voice, check commercial use and whether it survives cancelling a plan.
- Do not claim a synthetic voice is a real person.

## 8. Finish

- [ ] `voice_check.py` run, and every LOOK fixed or explained
- [ ] Heard eyes closed, on headphones and on a phone speaker
- [ ] Someone who has not read the script heard it: ask "what did they say?" before "does it sound real?"
- [ ] Names, numbers and stress right
- [ ] Captions match the final timing
- [ ] Consent, licence and label settled

People are poor judges of short clips: in one small study they were right only 37.5% of the time (D). Aim for clear, warm and well timed, not for fooling anyone.
