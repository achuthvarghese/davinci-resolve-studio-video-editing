# Working rules for this repository

This repository holds skills, prompts, tools and research for editing video with Claude and DaVinci Resolve Studio.

## Branches
- `main`: skills, plugin files, tools and their documentation.
- `research`: everything on `main`, plus all research, sources, keywords and test renders in `research/`.
- Change skills and tools on `main` first, then merge `main` into `research`. Do not merge `research` into `main`.

## This repository is public
Never commit credentials, email addresses, phone numbers, real travel plans, recorded GPS tracks, original footage or photos,
other people's videos, Resolve project files, or paths that contain a person's user name. Use `/path/to/venv` in examples.

## Commits
- Never put a link to a Claude session in a commit message, pull request or file.

## Skills
- One folder per skill in `skills/`, with a `SKILL.md` that starts with `name` and `description`.
- Copies saved in a Claude account do not update by themselves when a file here changes.
- Say what is documented, what was tested and what is judgement. Do not claim something was tested in Resolve if it was not.
- Raise `version` in `.claude-plugin/plugin.json` when skills or tools change, then run `claude plugin validate .`.

## Which skill for which job

| Job | Skill |
|---|---|
| Plan, cut, pace, storyboard, sound, travel video | `video-editing-craft` |
| Clip, Short, explainer, animation style | `clip-style-library` |
| Insta360 or iPhone files, copying, 360 | `camera-footage-prep` |
| Work in Resolve | `resolve-edit-automation` |
| Colour | `video-colour-grading` |
| Titles, captions, moving text | `shorts-typography-motion` |
| Narration, AI voice, robotic or harsh sound | `natural-voice-sound` |
| Python graphics, route maps, footage checks | `python-motion-graphics` |
| Resolution, codec, export, loudness | `video-formats-delivery` |
| LUT, contrast and person-mask scripts | `shorts-color-depth-grading` |
| Measure a reference video | `reference-style-study` |

## One topic, one place
- `research/` is sorted by topic in numbered folders. Before adding a note, find the topic in `research/README.md` and add to the list that is there.
- When a new item is similar to one already listed, even under another name, put both in one row with the other name beside it. Do not make a second heading.
- Never drop a point when merging. Record moves in `research/13-evidence/moved-sections.md`.
- Private files go in `private/`, which git ignores.

## Editing rules
- Look at every clip and find its purpose first, then choose the style. Never carry over the last video's style by habit.
- Never move, change or delete original photos and videos. Write output to `renders/`.
- Write a short style brief before cutting, and test it on 10 to 15 seconds.
- Update `README.md` when a skill or tool is added.
