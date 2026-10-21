#!/usr/bin/env bash
# RFC 3161 re-stamp. Repeatable, self-checking, and it states what it covers.
#
# WHAT A STAMP PROVES: these exact bytes existed at this time, per two independent
#   authorities in two jurisdictions with no stake in the work.
# WHAT IT DOES NOT PROVE: authorship, originality, or correctness. Say both halves.
#
# REPO-SCOPED is the strong form -- git-tracked files only, with commit and tree hashes
#   in the manifest header, so a stranger can regenerate the manifest from a clone and
#   check it without trusting this machine.
# DISK-SCOPED covers working directories in no repo: real evidence, but only checkable
#   by someone holding this disk. Labelled as the weaker form wherever it appears.
#
# ── FOUR DEFECTS THE FIRST VERSION HAD. All four cost a run; all four are fixed here. ──
# 1. SELF-DIRTYING. PROVENANCE/ lives INSIDE the PrimeFramework repo, so writing
#    artifacts here dirtied the worktree before the primeframework repo-scoped manifest
#    was taken -- the script made its own stamp impossible. => everything is staged in
#    /dev/shm and INSTALLED only at the end.
# 2. VARIABLE SHADOWING. A loop variable named `name` collided with the caller's `name`
#    through bash's dynamic scoping, and the DigiCert response was written under the
#    FreeTSA filename. The mislabel then "failed verification" and I nearly diagnosed a
#    FreeTSA certificate rotation that had never happened. => every local is prefixed and
#    declared on its own line, and the authority is now CHECKED, not assumed (defect 4).
# 3. `local a=1 b=$a` UNDER `set -u`. Bash declares every name in one `local` as
#    unset-local BEFORE running the assignments, so `b` reads the unset `a` and aborts.
#    => one `local` per line, always.
# 4. NO SELF-CHECK ON WHICH AUTHORITY ANSWERED. A file named resp-freetsa-* containing a
#    DigiCert token is a lie that verifies as a failure. => the policy OID is read back
#    and asserted against the expected authority. FreeTSA = tsa_policy1,
#    DigiCert = 2.16.840.1.114412.*  A stamp that cannot name its own signer is not a
#    receipt.
#
# ⛔ NO 2>/dev/null ANYWHERE. CO standing order 071430Z. A suppressed error is not a zero;
#    if a measurement could not be taken this says NOT MEASURED.
set -uo pipefail

PV_HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PV_DTG="$(date -u +%Y%m%dT%H%M%SZ)"
PV_STAGE="$(mktemp -d /dev/shm/stamp.XXXXXX)"     # RAM: /tmp is on the SSD here
PV_FREETSA="https://freetsa.org/tsr"
PV_DIGICERT="http://timestamp.digicert.com"
PV_RC=0
PV_SUMMARY=""

banner() { printf '\n== %s\n' "$*"; }
cleanup() { rm -rf "$PV_STAGE"; }
trap cleanup EXIT

# authority_of <tsr> -> prints FREETSA | DIGICERT | UNKNOWN:<oid>
authority_of() {
  local ao_tsr="$1"
  local ao_oid
  ao_oid="$(openssl ts -reply -in "$ao_tsr" -text | sed -n 's/^Policy OID: *//p' | head -1)"
  case "$ao_oid" in
    tsa_policy1|1.3.6.1.4.1.5255*) echo "FREETSA" ;;
    2.16.840.1.114412*)            echo "DIGICERT" ;;
    *)                             echo "UNKNOWN:${ao_oid:-none}" ;;
  esac
}

# stamp <label> <staged-manifest>
stamp() {
  local st_label="$1"
  local st_man="$2"
  local st_base
  st_base="$(basename "$st_man" .txt)"
  local st_root
  st_root="$(sha256sum "$st_man" | cut -d' ' -f1)"
  printf '%s  %s\n' "$st_root" "$(basename "$st_man")" > "$PV_STAGE/root-$st_base.sha256"
  echo "  manifest  $(basename "$st_man")  ($(wc -l < "$st_man") lines)"
  echo "  root      $st_root"

  local st_tsq="$PV_STAGE/req-$st_base.tsq"
  if ! openssl ts -query -data "$st_man" -sha256 -cert -out "$st_tsq"; then
    echo "  ⛔ NOT MEASURED: could not build the timestamp query"; PV_RC=1; return 1
  fi
  echo "  query     $(stat -c %s "$st_tsq") bytes  <- ALL that leaves the machine (a digest + nonce)"

  local st_granted=0
  local st_entry
  for st_entry in "freetsa|$PV_FREETSA|FREETSA" "digicert|$PV_DIGICERT|DIGICERT"; do
    local st_tag="${st_entry%%|*}"
    local st_rest="${st_entry#*|}"
    local st_url="${st_rest%%|*}"
    local st_want="${st_rest##*|}"
    local st_tsr="$PV_STAGE/resp-$st_tag-$st_base.tsr"

    if ! curl -sS -m 60 -H "Content-Type: application/timestamp-query" \
              --data-binary "@$st_tsq" "$st_url" -o "$st_tsr"; then
      echo "  ⛔ NOT MEASURED: $st_tag unreachable"; PV_RC=1; continue
    fi
    if ! openssl ts -reply -in "$st_tsr" -text | grep -q "Status: Granted"; then
      echo "  ⛔ $st_tag did NOT grant:"
      openssl ts -reply -in "$st_tsr" -text | head -4
      PV_RC=1; continue
    fi
    # DEFECT 4: does the token actually come from the authority this filename claims?
    local st_got
    st_got="$(authority_of "$st_tsr")"
    if [ "$st_got" != "$st_want" ]; then
      echo "  ⛔⛔ MISLABEL: resp-$st_tag-* contains a $st_got token, expected $st_want"
      PV_RC=1; continue
    fi
    local st_time
    st_time="$(openssl ts -reply -in "$st_tsr" -text | sed -n 's/^Time stamp: *//p' | head -1)"
    echo "  ✔ $st_tag GRANTED  $st_time  [signer confirmed $st_got, $(stat -c %s "$st_tsr") B]"
    st_granted=$((st_granted+1))
  done

  if [ "$st_granted" -lt 2 ]; then
    echo "  ⛔ only $st_granted/2 authorities granted for $st_label"; PV_RC=1
  fi

  # ── verify FreeTSA locally, WITH a negative control. DigiCert's root is not stored
  #    here, so its token is attested by Status+OID and verifiable by anyone with
  #    DigiCert's public chain -- stated, not glossed.
  local st_ft="$PV_STAGE/resp-freetsa-$st_base.tsr"
  if [ -f "$st_ft" ] && [ -f "$PV_HERE/freetsa-cacert.pem" ]; then
    if openssl ts -verify -in "$st_ft" -queryfile "$st_tsq" \
         -CAfile "$PV_HERE/freetsa-cacert.pem" -untrusted "$PV_HERE/freetsa-tsa.crt" \
         | grep -q "Verification: OK"; then
      echo "  ✔ freetsa token VERIFIES against its own query"
    else
      echo "  ⛔ freetsa token FAILED verification"; PV_RC=1
    fi
    local st_bad="$PV_STAGE/negctl-$st_base"
    printf 'this is not the manifest\n' > "$st_bad"
    openssl ts -query -data "$st_bad" -sha256 -cert -out "$st_bad.tsq"
    if openssl ts -verify -in "$st_ft" -queryfile "$st_bad.tsq" \
         -CAfile "$PV_HERE/freetsa-cacert.pem" -untrusted "$PV_HERE/freetsa-tsa.crt" \
         | grep -q "Verification: OK"; then
      echo "  ⛔⛔ NEGATIVE CONTROL DID NOT FIRE — the verifier accepts wrong data"; PV_RC=1
    else
      echo "  ⛑ negative control FIRED (wrong data -> imprint mismatch)"
    fi
  else
    echo "  ⚠ NOT MEASURED: freetsa token or CA cert absent; cannot verify locally"
    PV_RC=1
  fi
  PV_SUMMARY+="  $st_label  root $st_root"$'\n'
}

repo_manifest() {
  local rm_repo="$1"
  local rm_name="$2"
  local rm_man="$PV_STAGE/manifest-$rm_name-$PV_DTG.txt"
  banner "REPO-SCOPED: $rm_name"
  local rm_dirty
  rm_dirty="$(git -C "$rm_repo" status --porcelain | wc -l)"
  if [ "$rm_dirty" -ne 0 ]; then
    echo "  ⛔ WORKTREE NOT CLEAN ($rm_dirty items) — a repo-scoped stamp over a dirty tree"
    echo "     attests bytes a clone cannot reproduce. Refusing."
    git -C "$rm_repo" status --porcelain | sed 's/^/       /' | head -8
    PV_RC=1; return 1
  fi
  {
    echo "# repo:   $rm_name"
    echo "# commit: $(git -C "$rm_repo" rev-parse HEAD)"
    echo "# tree:   $(git -C "$rm_repo" rev-parse 'HEAD^{tree}')"
    echo "# files:  $(git -C "$rm_repo" ls-files | wc -l) git-tracked, worktree CLEAN, generated $PV_DTG"
    ( cd "$rm_repo" && git ls-files -z | sort -z | xargs -0 sha256sum )
  } > "$rm_man"
  echo "  commit    $(git -C "$rm_repo" rev-parse HEAD | cut -c1-12)  tree $(git -C "$rm_repo" rev-parse 'HEAD^{tree}' | cut -c1-12)"
  stamp "$rm_name" "$rm_man"
}

disk_manifest() {
  local dm_name="$1"; shift
  local dm_man="$PV_STAGE/manifest-$dm_name-$PV_DTG.txt"
  banner "DISK-SCOPED: $dm_name  (in no repo — checkable only from this disk)"
  {
    echo "# scope:  $dm_name  (working directories, NOT git-tracked)"
    echo "# paths:  $*"
    echo "# note:   verifiable only by someone holding this disk; repo-scoped stamps are stronger."
    echo "# files:  generated $PV_DTG"
    local dm_d
    for dm_d in "$@"; do
      ( cd "$(dirname "$dm_d")" && find "$(basename "$dm_d")" -type f \
          -not -path "*/.venv/*" -not -path "*/__pycache__/*" -not -path "*/.Xil/*" \
          -print0 | sort -z | xargs -0 sha256sum )
    done
  } > "$dm_man"
  stamp "$dm_name" "$dm_man"
}

repo_manifest /home/huckleberry/icosian-lattice-computer "icosian"
repo_manifest /home/huckleberry/PrimeFramework           "primeframework"
disk_manifest "desktop-evidence" \
  /home/huckleberry/Desktop/KV260-scan15 \
  /home/huckleberry/Desktop/coresident_sim \
  /home/huckleberry/Desktop/coresident_audit

banner "INSTALL (staged artifacts -> PROVENANCE/, only now that every stamp is taken)"
pv_installed=0
for pv_f in "$PV_STAGE"/manifest-*.txt "$PV_STAGE"/req-*.tsq "$PV_STAGE"/resp-*.tsr "$PV_STAGE"/root-*.sha256; do
  [ -e "$pv_f" ] || continue
  cp -p "$pv_f" "$PV_HERE/" && pv_installed=$((pv_installed+1))
done
echo "  installed $pv_installed artifacts into PROVENANCE/"

banner "RESULT"
printf '%s' "$PV_SUMMARY"
if [ "$PV_RC" -eq 0 ]; then
  echo "  All stamps taken, both authorities confirmed by policy OID, negative controls fired."
  echo "  NEXT: commit the new PROVENANCE/ artifacts, then append a row to this README."
else
  echo "  ⛔ One or more steps did NOT complete. Read the lines above. Do not assume a floor."
fi
exit "$PV_RC"
