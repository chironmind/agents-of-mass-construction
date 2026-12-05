---
type: brief
summary: Move the Claude host file's approval, approve-form and approval-with-clear sections into host-claude-stops.md and its design and progress-page-creation sections into host-claude-intake.md, leave pointers, drop five leftovers, update four tests.
phase: 7
wave: 2
model: sonnet
effort: high
depends_on: [wave-1/split-the-shared-stage-procedures-by-when-they-are-read]
files: [claude/reference/host-claude.md, claude/reference/host-claude-stops.md, claude/reference/host-claude-intake.md, claude/tests/test_host_layer.py]
test: "P=$HOME/Projects/amc-probes/split-the-claude-host-file-by-when-it-is-read && : the probe folder is outside the worktree and outside /tmp && mkdir -p \"$P\" && ( export TMPDIR=\"$P\" && python3 -m unittest discover -s common/tests && python3 -m unittest discover -s claude/tests && python3 -m unittest discover -s tools && claude plugin validate claude && python3 tools/backlog.py check && ! grep -n -E '`known issue:` line|execution store|executions/|attempt index|execution grants?|host sidecar|workflow grant|saved result may be reused|walkthrough|started before the list|drafted before it existed|set up before the host' claude/reference/host-claude*.md && ! grep -n -E 'once `status` carries one|the demo.s `archive|settings: clear option|## Host-specific files|set up before it existed' claude/reference/host-claude*.md && python3 -c 'import re,subprocess as s;R=\"claude/reference/\";o=s.check_output([\"git\",\"show\",\"39f7a348:\"+R+\"host-claude.md\"],text=True);L=o.splitlines();r=lambda p:open(R+p).read();q=re.compile(r\"`[^`]*\\.md` → |\\b[\\w./-]+\\.md → |the host file.s \");n=lambda t:re.sub(r\"\\s+\",\" \",q.sub(\"\",t)).strip();sec=lambda t,h:(lambda i:t[i:(t+\"\\n## \").find(\"\\n## \",i+3)])(t.index(\"\\n## \"+h+\"\\n\")+1);hs=r(\"host-claude-stops.md\");hi=r(\"host-claude-intake.md\");hc=r(\"host-claude.md\");assert n(sec(hi,\"Design\"))==n(sec(o,\"Design\"));assert n(\"\\n\".join(L[94:106])) in n(hi);assert n(sec(hs,\"Approval\"))==n(re.sub(r\"This host offers no walkthrough.*?whole document\\.\",\"\",n(sec(o,\"Approval\"))).replace(\"with \\\"Clear\\\", approve form,\",\"with \\\"Approve form\\\",\").replace(\"(\\\"Clear\\\"), \\\"Clear\\\" says\",\"(\\\"Approve form\\\"), \\\"Approve form\\\" says\"));assert n(sec(hs,\"An approval with the clear\"))==n(sec(o,\"An approval with the clear\").replace(\"Changes to approved documents\",\"Spec-change proposal\").replace(\"`stage-common.md` →\\n\",\"`stage-documents.md` →\\n\").replace(\"(\\\"Clear\\\", approve form)\",\"(\\\"Approve form\\\")\").replace(\"as \\\"Clear\\\" says this host passes\",\"as \\\"Approve form\\\" says this host passes\").replace(\"as \\\"Clear\\\" gives it\",\"as \\\"Approve form\\\" gives it\"));assert n(\"\\n\".join(L[184:203])) in n(hs) and n(\"\\n\".join(L[232:237])) in n(hs);assert all(p in n(hs) for p in [\"Approve form: take the run lock\",\"Approve form, at the spec, plan or briefs stop\",\"Without text, or at the merge stop: say that nothing changed\"]);N=n(o);cut=lambda a,b:(lambda i:N[i:N.index(b,i)+len(b)])(N.index(a));h=[cut(\"Approve form: take the run lock (\",\"how the run goes on.\"),cut(\"Approve form, at the spec, plan or briefs stop, with the user\",\"be asked again.\"),cut(\"Approve form: take the run lock and ask\",\"s message.\")];ld=[\"A `Yes` that keeps context.\",\"`No, keep planning`. Plan mode stays on, so nothing can be written or committed.\",\"Plan mode declined or not loaded, or no clear option in the settings.\"];assert all(x in n(hs) for x in h+ld+[\"Any other answer:\"]);assert all(x in n(hc) for x in ld+[\"Any other answer:\"]) and not any(x in n(hc) for x in [\"Approve form: take the run lock\",\"Approve form, at the spec\",\"Approve form, `<Next>`\"]);assert n(hc).count(\"Clear form: say exactly: type `/clear`, then `<next command>`.\")==3;a=sec(hc,\"Approval\");c=sec(hc,\"Clear\");d=sec(hc,\"Design\");g=sec(hc,\"Progress page\");assert \"walkthrough\" not in a and \"approval brief included\" not in a and \"host-claude-stops.md\" in a and \"A wave stop and every other question use\" in n(a);assert \"host-claude-stops.md\" in c;assert \"1. The offer\" not in d and \"host-claude-intake.md\" in d;assert \"**Publish**\" not in g and \"**Create**\" not in g and \"host-claude-intake.md\" in g and all(k in g for k in [\"**Available**\",\"**Open**\",\"**Update**\"]);assert re.findall(r\"^## (.*)$\",hs,re.M)==[\"Approval\",\"Approve form\",\"An approval with the clear\"];assert re.findall(r\"^## (.*)$\",hi,re.M)==[\"Design\",\"Create the progress page\"];assert re.findall(r\"^## (.*)$\",hc,re.M)==[h for h in re.findall(r\"^## (.*)$\",o,re.M) if h not in (\"An approval with the clear\",\"Host-specific files\")];assert \"host-claude-stops.md\" in hc and \"host-claude-intake.md\" in hc' ); s=$?; rm -rf \"$P\"; exit $s"
status: merged
---

# Split the Claude host file by when it is read

## Task

Move the stop-only and intake-only sections of `claude/reference/host-claude.md` (HC) into two new files, word for word,
leave a pointer line in HC for each, remove five leftovers, and update `claude/tests/test_host_layer.py` (TH) to match.
B29: text moved, behaviour unchanged. Every entry point's `Host file:` line still names HC.

## Context

- Plan: `docs/deliverables/d0001-release-3-cleanup/phase-7/plan.md` → "Approach" (B29, "Kept"), "Waves" → "Wave 2" row 4,
  "Leftover check" S2, S3. Wave 1's brief `split-the-shared-stage-procedures-by-when-they-are-read` has merged: HC's six
  `` `stage-common.md` → "Approval" `` (before wave 1: `:146, 160, 189, 224, 260, 265-266, 274`) read
  `` `stage-documents.md` → "Approval" `` (or "Risk check"), HC's `:5` lists `stage-documents.md`, and `:258-259` (inside "An
  approval with the clear") read `` `stage-documents.md` → "Spec-change proposal" `` where `39f7a348` has
  `` `stage-common.md` → "Changes to approved documents" `` (the `test` maps that one quoted heading back, and the `stage-common.md` qualifier that ends the line before "Approval" in "An approval with the clear"). TH may have changed
  too. So find each fact below by its heading or quoted text; "before wave 1" line numbers are at `39f7a348`
  (`git show 39f7a348:claude/reference/host-claude.md`). Recheck at your base.
- HC has no frontmatter; the new files start the same way (a `# ` title, then `## ` sections).
- **HS = `claude/reference/host-claude-stops.md`**, title `# AMC host: Claude Code, at a stop`, then one line: read at the
  spec, plan, briefs and merge stops and in the context that acts on their approval. Its `## ` sections, in this order:
  - `## Approval`: HC → "Approval" whole (before wave 1 `:140-151`) minus the sentence "This host offers no walkthrough
    option: the dialog's choices are fixed, and the progress page shows the whole document." (`:150-151`).
    It ends with "A wave stop and every other question use "Ask"."
  - `## Approve form`: the approve form of HC → "Clear", under one lead sentence: steps 1, 2 and 4 of
    `host-claude.md` → "Clear" apply to it. Then, word for word: the block from "Approve form, `<Next>` being the next
    command ..." through the closing fence of its plan file (before wave 1 `:185-203`; keep the fence's 3-space
    indent, TH pins `"   Deliverable: <id, or none>\n"`); "Any other answer:" then the three bullets, each with its lead words (HC keeps the same
    leads before its clear halves): "A `Yes` that keeps context." + the approve half from "Approve form: take the run lock
    (`session.md` ..." to "... how the run goes on."; "`No, keep planning`. Plan mode stays on, so nothing can be written or
    committed." + the approve half from "Approve form, at the spec, plan or briefs stop, with the user's text ..." to "...
    to be asked again."; "Plan mode declined or not loaded, or no clear option in the settings." + the approve half from
    "Approve form: take the run lock and ask the stop's question ..." to "... the clear form's message." Each half whole
    (before wave 1 `:206-226`: "Approve form: take the run lock ...", "Approve form, at the spec, plan or briefs stop ...
    Without text, or at the merge stop: ...", "Approve form: take the run lock and ask the stop's question ... then
    release the lock and give the clear form's message"); the paragraph "What the session receives, for the record"
    (`:233-237`). In the plan file's `On approval:` line, "the host file's "An approval with the clear"" becomes
    `<plugin root>/reference/host-claude-stops.md` → "An approval with the clear". A bare quoted heading that stays in HC
    ("Clear", "Run lock" aside) becomes `host-claude.md` → "<name>".
  - `## An approval with the clear`: HC → "An approval with the clear" whole (before wave 1 `:239-276`).
  - In moved text, a quoted heading that now lives in another file gets that file as its qualifier; no other word changes.
    Exception, a pointer to text that moved with this brief: a reference in HS to the approve form, its fallback question
    or what the session receives (`Options:`, `Answer:`, the declining answer) names `"Approve form"`, a same-file quote,
    in place of `` `host-claude.md` → "Clear" ``. Exactly these five lines' pointers, nothing else in those sentences:
    - `## Approval`: "ask with `host-claude.md` → "Clear", approve form, its heading" becomes "ask with "Approve form",
      its heading"; "(`host-claude.md` → "Clear"), `host-claude.md` → "Clear" says how the" becomes "("Approve form"),
      "Approve form" says how the" (the fallback, its third bullet's lead, is in `## Approve form`).
    - `## An approval with the clear`: "(`host-claude.md` → "Clear", approve form). It runs" becomes "("Approve form"). It
      runs"; "as `host-claude.md` → "Clear" says this host passes" becomes "as "Approve form" says this host passes";
      "as `host-claude.md` → "Clear" gives it." becomes "as "Approve form" gives it."
    - Unchanged: `host-claude.md` → "Clear" for the `Deliverable:` check, the clear form's message and steps 1, 2, 4.
- **HI = `claude/reference/host-claude-intake.md`**, title `# AMC host: Claude Code, at intake and setup`, one line: read
  by intake and `amc:settings` (project setup). Sections:
  - `## Design`: HC → "Design" whole (before wave 1 `:288-330`), text unchanged.
  - `## Create the progress page`: the "Publish" and "Create" bullets of HC → "Progress page", in that order, word for word
    (before wave 1 `:95-106`; "Publish" is "for Create"). "Available", "Open" and "Update" stay in HC.
- **HC after**: keeps every other section (`## Plugin root`, `Scratch`, `Ask`, `Subagent`, `Continue a subagent`, `Review
  lap`, `Versions`, `Progress page`, `Usage`, `Approval`, `Clear`, `Deliverable boundary`, `Design`, `Project files`,
  `Settings`, `Models`) in the same order, and loses `## An approval with the clear` and `## Host-specific files`.
  One pointer line each, so every `<host>` → "<action>" in common still resolves (TH `test_every_section_reference_resolves`):
  - "Approval": the approval at those stops is asked as `host-claude-stops.md` → "Approval". A wave stop and every other
    question use "Ask".
  - "Clear": the approve form is `host-claude-stops.md` → "Approve form". In its "Any other answer" list keep only the
    clear form's halves; step 3 keeps the clear form's plan file and the `Deliverable:` paragraph (before wave 1
    `:168-184`); step 4 (`:204`) and the wave-stop paragraph (`:228-231`) stay.
  - "Design": `host-claude-intake.md` → "Design". "Progress page": Create and Publish are
    `host-claude-intake.md` → "Create the progress page".
- **Removed from HC** (plan row 4; B27 T13, T21, T31; the demo example; older projects):
  - "(with its source revision, once `status` carries one)" in "Progress page" (before wave 1 `:91`).
  - "This host offers no walkthrough option: ... whole document." (`:150-151`; not in HS either).
  - In "Project files", the sentence "Added to a project set up before it existed, it is committed alone as `settings:
    clear option`." (`:339-340`), and "(the demo's `archive/**`)" (`:343`).
  - `## Host-specific files` (`:357-366`; `claude/AGENTS.md` → "Layout" lists the same files).
- **TH edits** (`claude/tests/test_host_layer.py`; find by name, lines before wave 1):
  - Add `HOST_STOPS` and `HOST_INTAKE` beside `HOST` (`:17`).
  - `HostFile.test_the_host_file_has_every_action` (`:45-50`): drop `"Host-specific files"` from the list.
  - `Deliverables.test_both_clear_forms_pin_the_deliverable` (`:100-106`): `clear` is HC's "Clear" section (from
    `## Clear` to the next `\n## `) plus HS's `## Approve form` section; the same assertions: 2 and 2, the change-request
    pin `` `Deliverable:`, `Plugin root:` ``, "changes nothing and stops".
  - `Deliverables.test_record_paths_come_from_the_shared_context` (`:108-119`): `files` adds `HOST_STOPS` and `HOST_INTAKE`.
  - `ReviewLap.test_host_specific_files_name_the_host_script_and_its_commands` (`:239-242`): read the "Layout" section
    of `claude/AGENTS.md` (the `## Layout` heading to the next `\n## `) for `scripts/amc_host.py` and `` `codex-meta` ``
    (its row is at `claude/AGENTS.md:35`; wave 3 keeps it word for word). Rename the test to say Layout.
  - Leave `:259-268` as is (HC keeps `## Scratch`; HS and HI need not carry the `/tmp` line).
- Leftover check, last, over HC, HS, HI: S2's pattern (the `test` runs it) and S3's find nothing. Anything outside your
  files goes in `unsettled:`.

## Tests that pin this behaviour

- `claude/tests/test_host_layer.py`: `HostFile` (every action heading in HC, `:45-50`); `References.test_every_section_reference_resolves`
  (`:54-69`, every `` `x.md` → "heading" `` in `claude/reference`, `<host>` → HC); `Deliverables` (`:100-119`, the clear
  forms' `Deliverable:` pin, no fixed record path in HC); `Deliverables.test_the_progress_page_reads_the_deliverable_fields`
  (`:135`, HC says "names the active deliverable", stays in "Progress page"); `ReviewLap` (`:208-214`, "Review lap" in HC;
  `:239-242`, "Host-specific files"); `SmallItems` (`:259-268`, `## Scratch` and the `/tmp` text in HC).
- `claude/tests/test_host_layer.py` `EntryPoints` (`:77-84`): each `SKILL.md` names HC on its `Host file:` line; unchanged.
- No other test file reads HC: `git grep -n -E 'host-claude|Host-specific files|Approve form'` over `common/tests`,
  `claude/tests`, `tools`, `codex/tests` finds only TH. `common/tests/test_common_layer.py` reads only common's texts.

## New names

- `claude/reference/host-claude-stops.md`: the host actions read at a stop and after it (sections `Approval`, `Approve form`,
  `An approval with the clear`).
- `claude/reference/host-claude-intake.md`: the host actions read by intake and setup (sections `Design`, `Create the
  progress page`).
- `HOST_STOPS`, `HOST_INTAKE` in `claude/tests/test_host_layer.py`: the two new files' paths.
