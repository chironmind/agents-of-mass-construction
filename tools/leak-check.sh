#!/bin/bash
# The leak check: flags personal data in tracked files and their paths.
#   bash tools/leak-check.sh [PATH ...]      from the repo root
# No PATH: every tracked file; with PATHs, the tracked files at or under each (literal paths).
# LEAK_CHECK_PROJECTS (default ~/Projects) is the folders root, LEAK_CHECK_PRIVATE (default
# ~/.config/amc/leak-check-private.txt) the private list. Prints one <path>:<line> per hit, never
# the matched text, then a summary. Exit 0 with no hit, 1 with hits, 2 for an untracked PATH or a
# scan step that fails (an error message, or a status other than grep's no match): no summary then.
# Design: docs/deliverables/d0002-release-4-open-source/phase-3/plan.md -> "### The grep script (brief 1)".
export LC_ALL=C; set -o pipefail
k=0
for a in "$@"; do
  k=$((k + 1))
  [ -n "$(git --literal-pathspecs ls-files -- "$a" | head -n 1)" ] || { echo "leak check: argument $k is not tracked"; exit 2; }
done
priv=${LEAK_CHECK_PRIVATE:-$HOME/.config/amc/leak-check-private.txt}
root=${LEAK_CHECK_PROJECTS:-$HOME/Projects}
# Rule 1, the committed patterns: a home path, a transcript folder, an email.
pats='/(?:home|Users)/(?!(?:user|private)(?![A-Za-z0-9._-]))[A-Za-z0-9._-]+
(?<![A-Za-z0-9_])-(?:home|Users)-(?=[A-Za-z0-9_.])(?!user-|private-)
(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]+@(?!(?:users\.noreply\.github\.com|example\.(?:com|net|org|invalid|inval))(?![A-Za-z0-9-]|\.[A-Za-z0-9-]))[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}'
# Rules 2 to 5: from never-flag words and names, "P <pattern>" lines and "W <words>" lines.
gen='function q(s) { return "(?i:\\Q" s "\\E)" }
{ t = $1; n = $0; sub(/^[a-z]+ /, "", n); l = tolower(n) }
n == "" || l == "chironmind" || seen[$0]++ { next }
t == "never" { nv[l] = 1; print "P (?<=/)" q(n) "(?![A-Za-z0-9_])"; print "P (?<![A-Za-z0-9_])" q(n) "(?=/)"; next }
t == "folder" && (l in nv || l == "amc" || l == "amc-release" || l == "amc-probes") { next }
{ f = substr(n, 1, 1); z = substr(n, length(n), 1)
  # Rule 5: a join counts only where the name as written and the text itself both change case.
  L = f ~ /[A-Z]/ ? "(?:(?<![A-Za-z0-9])|(?<=[a-z0-9])(?=[A-Z]))" : "(?<![A-Za-z0-9])"
  R = z ~ /[A-Za-z]/ ? "(?:(?![A-Za-z0-9])|(?=[A-Z][a-z])" (z ~ /[a-z]/ ? "|(?<=[a-z])(?=[A-Z])" : "") ")" : "(?![A-Za-z0-9])"
  print "P " L q(n) R
  w = ""; c = 0; p = ""
  for (i = 1; i <= length(n); i++) {
    ch = substr(n, i, 1)
    if (ch == "-" || ch == "_") ch = " "; else if (ch ~ /[A-Z]/ && p ~ /[a-z0-9]/) w = w " "
    w = w ch; p = ch }
  c = split(w, ws, " "); if (c < 2) next
  s = q(ws[1]); for (i = 2; i <= c; i++) s = s "[ \\t]+" q(ws[i])
  print "P (?<![A-Za-z0-9])" s "(?![A-Za-z0-9])"; o = ws[1]; for (i = 2; i <= c; i++) o = o " " ws[i]
  print "W " tolower(o) }'
# Rule 4 across a line break (LF or CRLF): the first word's line, when it ends with the name's first
# words and the next line begins with the rest, spaces and tabs around the break.
brk='BEGIN { m = split(ENVIRON["LEAK_WORDS"], ln, "\n")
  for (i = 1; i <= m; i++) { c = split(ln[i], w, " "); a = w[1]
    for (j = 2; j <= c; j++) { b = w[j]; for (x = j + 1; x <= c; x++) b = b " " w[x]; np++; pre[np] = a; suf[np] = b
      e = length(a) < 4 ? length(a) : 4; used[e] = 1; k = e SUBSEP substr(a, length(a) - e + 1); cand[k] = cand[k] " " np; a = a " " w[j] } } }
FNR == 1 { prev = "" }
{ s = tolower($0); sub(/\r$/, "", s); gsub(/[ \t]+/, " ", s); sub(/^ /, "", s); sub(/ $/, "", s)
  for (e in used) { k = e SUBSEP substr(prev, length(prev) - e + 1); c = k in cand ? split(cand[k], id, " ") : 0
    for (y = 1; y <= c; y++) { a = pre[id[y]]; b = suf[id[y]]; x = length(prev) - length(a)
      if (x >= 0 && substr(prev, x + 1) == a && (x == 0 || substr(prev, x, 1) !~ /[a-z0-9]/) && substr(s, 1, length(b)) == b && substr(s, length(b) + 1, 1) !~ /[a-z0-9]/) print substr(FILENAME, 3) "\t" FNR - 1 } }
  prev = s }'
words=
if [ ! -f "$priv" ] || [ ! -r "$priv" ]; then state='skipped, no private list'
elif [ ! -d "$root" ] || [ ! -r "$root" ] || [ ! -x "$root" ]; then state='skipped, folders root unreadable'
else
  state=read
  shopt -s nullglob
  g=$( { awk '($1 == "never" && NF == 2) || ($1 == "always" && (NF == 2 || NF == 3)) { print $1, $2 }' "$priv"
         for d in "$root"/*/; do d=${d%/}; printf 'folder %s\n' "${d##*/}"; done
         printf 'user %s\n' "$(id -un)"; } | awk "$gen")
  pats=$(printf '%s\n' "$pats"; printf '%s\n' "$g" | sed -n 's/^P //p')
  words=$(printf '%s\n' "$g" | sed -n 's/^W //p')
fi
list=$(git --literal-pathspecs ls-files -z -- "$@" | tr '\0' '\n')
alt=$(printf '%s\n' "$pats" | sed 's/.*/(?:&)/' | paste -sd '|')
hits=$( { printf '%s\n' "$list" | grep -naP -- "$alt" | sed 's/:.*//; s/^/\t/'; [ $? -lt 2 ] || echo !
          git --literal-pathspecs grep -P --text -o -n -z -f <(printf '%s\n' "$pats") -- "$@" | cut -d '' -f1,2 --output-delimiter=$'\t'; [ $? -lt 2 ] || echo !
          [ -z "$words" ] || git --literal-pathspecs ls-files -z -- "$@" | while IFS= read -r -d '' f; do [ ! -f "$f" ] || printf './%s\0' "$f"; done |
            LEAK_WORDS=$words xargs -0 -r awk "$brk" || echo !
        } 2>&1 | awk -F'\t' 'FILENAME == ARGV[1] { n[$0] = FNR; next } $0 !~ /\t[0-9]+$/ { e = 1; next }
                 { l = $NF; f = substr($0, 1, length($0) - length(l) - 1) }
                 f == "" { p[l] = 1; print "git ls-files:" l; next }
                 n[f] in p { print "git ls-files:" n[f] ":" l; next }
                 { print f ":" l } END { exit e }' <(printf '%s\n' "$list") - | sort -u) || { echo 'leak check: the scan failed'; exit 2; }
h=0
[ -z "$hits" ] || { printf '%s\n' "$hits"; h=$(printf '%s\n' "$hits" | wc -l); }
echo "leak check: $h hits; run-time names: $state"
[ "$h" = 0 ]
