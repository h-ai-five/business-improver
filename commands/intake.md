---
description: Create or update a business profile by interviewing the owner
argument-hint: [business name]
---

Create or update a business profile for: $ARGUMENTS

1. **Pick the business.**
   - If a name is given, make a slug: lowercase, spaces and punctuation to hyphens (e.g. "Acme Bakery GmbH" → `acme-bakery-gmbh`). The slug may contain only `a-z`, `0-9` and `-` (never `/`, `\` or `..`). If `businesses/<slug>/` already exists for a different business name, append `-2`, `-3`, … instead of reusing it.
   - If no name is given, list the folders under `businesses/` in the current folder and ask which one to update, or ask for the name of a new business.

2. **Load or create the profile** at `businesses/<slug>/profile.md` (relative to the current folder, never inside the plugin).
   - If it exists: show a short summary of it, then ask what has changed and which `unknown` fields the owner can now fill. Update only those. If the profile lacks a section or field from the template below, add it as `unknown` and ask about it too.
   - If not: create the folder and copy this template exactly, setting `business:` to the name:

@${CLAUDE_PLUGIN_ROOT}/templates/profile.md

3. **Interview section by section,** in template order. Ask 2–3 questions per turn, in plain language. Ask for numbers as ranges if the owner is unsure. Write `unknown` when the owner does not know. Never guess or invent a value.

4. **Save after every section** (update `updated:` to today's date), so an interrupted intake keeps its progress.

5. **Finish** with a 5-line summary of the business and the biggest gaps (`unknown` fields that matter most), then suggest `/business-improver:improve <slug>`.
