#!/usr/bin/env bash
# RFC 3161 re-stamp. Repeatable, and it states what it covers.
#
# WHY IT IS A SCRIPT. The 13 SEP stamp was taken by hand. Hand procedures rot: the
# boost-sector verifier was taken by hand into /tmp and was gone by October. A stamp
# nobody can re-take is a one-off, not a floor.
#
# WHAT A STAMP PROVES: these exact bytes existed at this time, per two independent
# authorities in two jurisdictions with no stake in the work.
# WHAT IT DOES NOT PROVE: authorship, originality, or correctness. Say both halves.
#
# REPO-SCOPED is the strong form: git-tracked files only, with commit + tree hashes in
# the manifest header, so a stranger can regenerate the manifest from a clone and check
# it without trusting this machine. DISK-SCOPED covers working directories that are in
# no repo -- real evidence, but only checkable by someone holding this disk.
#
# ⛔ NO 2>/dev/null ANYWHERE IN HERE. CO standing order 071430Z. A suppressed error is
#    not a zero; if a measurement could not be taken this must say so.
set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DTG="$(date -u +%Y%m%dT%H%M%SZ)"
FREETSA="https://freetsa.org/tsr"
DIGICERT="http://timestamp.digicert.com"
rc_all=0

banner() { printf '\n\033[1m── %s\033[0m\n' "$*"; }

# ── stamp <label> <manifest-path> ────────────────────────────────────────────────────
stamp() {
  local label="$1" man="$2" base tsq root
  base="$(basename "$man" .txt)"
  root="$(sha256sum "$man" | cut -d' ' -f1)"
  printf '%s  %s\n' "$root" "$(basename "$man")" > "$HERE/root-$base.sha256"
  echo "  manifest  $(basename "$man")  ($(wc -l < "$man") lines)"
  echo "  root      $root"

  tsq="$HERE/req-$base.tsq"
  if ! openssl ts -query -data "$man" -sha256 -cert -out "$tsq"; then
    echo "  ⛔ NOT MEASURED: could not build the timestamp query"; rc_all=1; return 1
  fi
  echo "  query     $(stat -c %s "$tsq") bytes  <- this is ALL that leaves the machine"

  local ok=0
  for pair in "freetsa:$FREETSA" "digicert:$DIGICERT"; do
    local name="${pair%%:*}" url="${pair#*:}" tsr="$HERE/resp-$name-$base.tsr"
    if curl -sS -m 60 -H "Content-Type: application/timestamp-query" \
            --data-binary "@$tsq" "$url" -o "$tsr"; then
      if openssl ts -reply -in "$tsr" -text | grep -q "Status: Granted"; then
        local t; t="$(openssl ts -reply -in "$tsr" -text | grep '^Time stamp:' | cut -d: -f2-)"
        echo "  ✔ $name GRANTED  ${t# }"
        ok=$((ok+1))
      else
        echo "  ⛔ $name did NOT grant:"; openssl ts -reply -in "$tsr" -text | head -5; rc_all=1
      fi
    else
      echo "  ⛔ NOT MEASURED: $name unreachable (curl rc $?)"; rc_all=1
    fi
  done
  [ "$ok" -ge 1 ] || { echo "  ⛔ NO authority granted for $label"; rc_all=1; return 1; }

  # ── verification, with a NEGATIVE CONTROL. A verifier that accepts anything proves
  #    nothing, so the failure is part of the evidence.
  if [ -f "$HERE/freetsa-cacert.pem" ] && [ -f "$HERE/resp-freetsa-$base.tsr" ]; then
    if openssl ts -verify -in "$HERE/resp-freetsa-$base.tsr" -queryfile "$tsq" \
         -CAfile "$HERE/freetsa-cacert.pem" -untrusted "$HERE/freetsa-tsa.crt" \
         | grep -q "Verification: OK"; then
      echo "  ✔ freetsa token VERIFIES against its own query"
    else
      echo "  ⛔ freetsa token FAILED verification"; rc_all=1
    fi
    local wrong; wrong="$(mktemp /dev/shm/negctl.XXXXXX)"
    printf 'this is not the manifest\n' > "$wrong"
    openssl ts -query -data "$wrong" -sha256 -cert -out "$wrong.tsq"
    if openssl ts -verify -in "$HERE/resp-freetsa-$base.tsr" -queryfile "$wrong.tsq" \
         -CAfile "$HERE/freetsa-cacert.pem" -untrusted "$HERE/freetsa-tsa.crt" \
         | grep -q "Verification: OK"; then
      echo "  ⛔⛔ NEGATIVE CONTROL FAILED TO FIRE — the verifier accepts wrong data"; rc_all=1
    else
      echo "  ⛑ negative control FIRED (wrong data -> imprint mismatch)"
    fi
    rm -f "$wrong" "$wrong.tsq"
  else
    echo "  ⚠ NOT MEASURED: freetsa CA/TSA certs absent, cannot verify locally"
  fi
}

# ── repo-scoped manifest ─────────────────────────────────────────────────────────────
repo_manifest() {
  local repo="$1" name="$2" man="$HERE/manifest-$name-$DTG.txt"
  banner "REPO-SCOPED: $name"
  local dirty; dirty="$(git -C "$repo" status --porcelain | wc -l)"
  if [ "$dirty" -ne 0 ]; then
    echo "  ⛔ WORKTREE NOT CLEAN ($dirty items). A repo-scoped stamp over a dirty tree"
    echo "     attests bytes a clone will not reproduce. Refusing."; rc_all=1; return 1
  fi
  {
    echo "# repo:   $name"
    echo "# commit: $(git -C "$repo" rev-parse HEAD)"
    echo "# tree:   $(git -C "$repo" rev-parse 'HEAD^{tree}')"
    echo "# files:  $(git -C "$repo" ls-files | wc -l) git-tracked, worktree CLEAN, generated $DTG"
    ( cd "$repo" && git ls-files -z | sort -z | xargs -0 sha256sum )
  } > "$man"
  echo "  commit    $(git -C "$repo" rev-parse HEAD | cut -c1-12)   tree $(git -C "$repo" rev-parse 'HEAD^{tree}' | cut -c1-12)"
  stamp "$name" "$man"
}

# ── disk-scoped manifest (not in any repo) ───────────────────────────────────────────
disk_manifest() {
  local name="$1"; shift
  local man="$HERE/manifest-$name-$DTG.txt"
  banner "DISK-SCOPED: $name  (not in any repo — checkable only from this disk)"
  {
    echo "# scope:  $name  (working directories, NOT git-tracked)"
    echo "# paths:  $*"
    echo "# note:   only verifiable by someone holding this disk. Repo-scoped stamps are stronger."
    echo "# files:  generated $DTG"
    for d in "$@"; do
      ( cd "$(dirname "$d")" && find "$(basename "$d")" -type f -not -path "*/.venv/*" \
          -not -path "*/__pycache__/*" -not -path "*/.Xil/*" -print0 | sort -z \
          | xargs -0 sha256sum )
    done
  } > "$man"
  stamp "$name" "$man"
}

cd "$HERE"
repo_manifest /home/huckleberry/icosian-lattice-computer   "icosian"
repo_manifest /home/huckleberry/PrimeFramework             "primeframework"
disk_manifest "desktop-evidence" \
  /home/huckleberry/Desktop/KV260-scan15 \
  /home/huckleberry/Desktop/coresident_sim \
  /home/huckleberry/Desktop/coresident_audit

banner "RESULT"
if [ "$rc_all" -eq 0 ]; then
  echo "  All stamps taken and verified, negative controls fired."
else
  echo "  ⛔ One or more steps did NOT complete. Read the lines above; do not assume a floor."
fi
exit "$rc_all"
