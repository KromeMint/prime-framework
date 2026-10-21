# PRIME FRAMEWORK: WORKING PROTOCOL

Version 1. Governs the ledger, delta blocks, tombstones, and inbound submissions.
This document is identical in both working Projects. It is the rulebook, not the state.
The state lives in the ledger.

Not for distribution.

---

## 0. WHY THIS EXISTS

The project previously carried state in append-only session journals. Reading a journal
to reconstruct current state meant re-deriving state every session and inheriting every
contradiction the journals accumulated. Dead lines of inquiry were indexed by the session
that killed them, not by the idea, so they got re-proposed and re-refuted at cost.

This protocol separates three jobs the journals were doing at once:

- **The Ledger** holds current status of every claim. One canonical file. Overwritten each
  reconciliation, never appended. Reading it twice tells you the same thing. It is the only
  document anyone must read to start work.
- **The Journals** (unchanged, .docx) are pure audit trail: what changed in a session and
  why. Read only when the ledger points you to one for reasoning. Never read to assemble state.
- **The Tombstones** record dead approaches, indexed by approach, with a resurrection
  condition. Consulted before proposing anything, to prevent rework.

Correctness is not the ledger's job. The ledger records what the project asserts, on what
basis, resting on what, and what would change it. Correctness comes from re-check.

---

## 1. FILE NAMING

Version counter `N` is a monotonic integer and is the source of truth. The date is metadata
(two syncs can happen in one day; the counter disambiguates).

- Full ledger snapshot: `prime_ledger_v{N}_{YYYY-MM-DD}_{author}.md`
- Delta block: `prime_delta_v{N}to{N+1}_{YYYY-MM-DD}_{author}.md`
- Tombstone registry: `prime_tombstones_v{N}_{YYYY-MM-DD}.md`
- Journal (docx, per session): `prime_journal_{session-id}_{YYYY-MM-DD}_{author}.docx`

`author` is a short tag: `kevin`, `aaron`, or `merge` for a reconciled snapshot.

A delta stamped `from vN` that is applied against a base whose version is not vN is **stale**
and must be rebased before it can apply. This is the core guardrail. Dates cannot provide it;
the counter can.

---

## 2. THE BATON

The baton is not "who holds the file." It is **which version is base**.

- At any moment there is exactly one canonical base version, the highest `merge` snapshot.
- Both parties start a session from the current base.
- Each party works and, at session end, emits a delta stamped with the base they started from.
- Reconciliation consumes base + both deltas and produces the next `merge` snapshot.
  That new snapshot is the base for both parties' next session.

Serial work is just the case where one delta is empty. No separate serial protocol is needed.

---

## 3. SECTIONS

Sections are an organizational index for navigation and for the common case where the two
parties are working apart. They are **not** the safety mechanism. The version counter and
CONTESTED handling are the safety mechanism, because the work split is organic and both
parties will sometimes touch the same claim.

- `FND` Foundations: axioms, lattice/Hilbert reconstruction, information measure, K=C.
- `GEO` Geometry and Sectors: 600-cell, H4/E8, two-sector structure, G2/SU(3) chain.
- `PART` Particle Content: category-to-Standard-Model mapping, generations, Higgs, Yukawa.
- `MET` Metric and Gravity: emergent metric, registration density, curvature.
- `REG` Physical Regimes: matter, plasma, lensing, lattice-as-medium.
- `XC` Cross-cutting: BC constant, Z-object, observer structure, scale derivations.

A claim ID is `{SECTION}-{n}`, e.g. `FND-3`, `GEO-7`. IDs are permanent. A claim never
changes ID; it changes status.

---

## 4. STATUS VALUES

The terminal bar for the whole framework, quoted verbatim so no one re-mints closure casually:

> True closure is reached only when the entire model is complete from informational potential
> through energy/mass through universal scale, coherent without gaps or assumptions, internally
> congruent, externally provable, and verified against known observations.

Until that bar is met for the whole, individual claims carry one of:

- **PROVISIONAL**: derived or asserted once, in its own context, not independently re-checked.
  Everything starts here. A single instance's derivation earns PROVISIONAL, never more.
- **RE-VERIFIED**: a PROVISIONAL claim that survived an independent re-check performed in a
  *different* instance/session from the one that produced it. This is the hardening tier. It is
  the highest status any individual claim can hold before terminal closure.
- **CONFIRMED-EXTERNAL**: proved or established in standard mathematics/physics outside the
  framework and cited (e.g. Uhlhorn-Wigner, Gleason, Elser-Sloane). Not a framework result;
  a load-bearing external fact.
- **CONTESTED**: two records disagree and it is not adjudicated, OR both parties edited the
  same claim ID in one cycle. Names the conflict inline. Should be rare and should itch.
- **OPEN**: required for the chain, not yet established. Carries a closure artifact (see 5).
- **FALSIFIED**: shown false or dead. Moves to the tombstones; the ledger row points to the
  tombstone ID and is not deleted (deletion loses the anti-rework value).
- **NUMEROLOGY**: a real numerical/geometric correspondence with no derivable path yet.
  Recorded without promotion; carries an elevation condition.

No individual claim reads CLOSED. CLOSED is reserved for the terminal whole-model bar above.

---

## 5. LEDGER ROW SCHEMA

Every row has these fields, in this order. Plain text, hand-typeable (Aaron may produce a
delta by typing in a chat window; nothing here requires file upload).

```
ID:        {SECTION}-{n}
STATEMENT: one line, what is claimed
STATUS:    one of the section-4 values
SINCE:     the version + session that set the CURRENT status (provenance)
DEPENDS:   comma-separated claim IDs this rests on, or "none"
SUPPORT:   if PROVISIONAL/RE-VERIFIED/CONFIRMED-EXTERNAL: where the proof/cite lives
           if OPEN: the CLOSURE ARTIFACT, i.e. the smallest concrete object that would
                    close it (a specific number with its computation, or a named proof step).
                    Never "more work"; always a bounded deliverable.
           if CONTESTED: both positions, one line each, tagged with author
           if FALSIFIED: the tombstone ID
           if NUMEROLOGY: the elevation condition
NOTES:     optional, one line
```

**Integrity rules on the ledger, checked at every reconciliation:**

1. **Dependency closure.** A claim may not hold RE-VERIFIED or CONFIRMED-EXTERNAL while any
   claim in its DEPENDS reads OPEN, CONTESTED, or FALSIFIED. A PROVISIONAL claim may depend on
   OPEN claims (that is how in-progress chains look), but the reader can see the weak link.
   This does not enforce honesty; it localizes dishonesty to one checkable cell.

2. **Two-tier closure.** First derivation is PROVISIONAL. RE-VERIFIED requires an independent
   re-check in a different instance/session. The re-check must be recorded (which session,
   what was checked).

3. **Falsified is never deleted.** It becomes a ledger pointer to a tombstone. The row stays so
   the dead claim's ID is never silently reused and the death is visible.

---

## 6. DELTA BLOCK FORMAT

A delta lists only the rows that changed, plus its stamp. Full rows for changed claims (not
diffs of fields), so a delta is self-contained and applies without needing the reader to
reconstruct prior field values.

```
DELTA
FROM_BASE: v{N}
AUTHOR:    {kevin|aaron}
DATE:      {YYYY-MM-DD}
SESSION:   {short session id}

--- CHANGED ROWS ---
[full schema row]
[full schema row]
...

--- NEW TOMBSTONES ---
[tombstone entries, if any, see section 8]

--- MERGE NOTES ---
one line per changed row: what changed and why (this seeds the journal)
```

---

## 7. RECONCILIATION

Performed by whichever Claude instance is handed base + both deltas. Mechanical where possible,
flags conflicts where not.

Procedure:

1. **Stale check.** For each delta, confirm FROM_BASE equals the current base version. If a
   delta is stale (from an older base), rebase it: re-apply its changed rows against current
   base, and for any row it changed that has *also* changed in current base since its
   FROM_BASE, mark that row CONTESTED rather than applying blindly.

2. **Apply non-overlapping.** Any claim ID changed in exactly one delta applies directly.

3. **Flag overlapping.** Any claim ID changed in both deltas becomes CONTESTED, with both
   authors' versions recorded inline, unless the two versions are byte-identical (then apply once).

4. **Integrity pass.** Run the three section-5 integrity rules. Any violation becomes a
   CONTESTED or is reported in the merge report for human adjudication. Specifically: if a
   delta sets a claim to RE-VERIFIED/CONFIRMED-EXTERNAL but a dependency is not in an allowed
   state, do not apply the upgrade; report it.

5. **Emit.** Produce `prime_ledger_v{N+1}_{date}_merge.md`, an updated tombstone registry if any
   deltas added tombstones, and a **merge report**: what merged clean, what went CONTESTED and
   why, what integrity violations were caught. The merge report is short and is the human's
   only required read to know the state of the sync.

The human adjudicates CONTESTED rows in the next cycle. Adjudication is itself a delta.

---

## 8. TOMBSTONE ENTRY FORMAT

Indexed by approach, not by session. This is the anti-rework device; it only works if the
index is the idea, so that a future proposal of the same approach hits the tombstone.

```
TOMB-{n}
APPROACH:   the idea, stated so a future re-proposal of it would match on a keyword search
FAILURE:    the exact reason it died. Prefer an identity or a specific computation over prose.
KILLED:     version + session where it was falsified
RESURRECT:  the specific condition under which this approach could be revisited. If none is
            plausible, say "none identified" so a reviver must first supply one.
LEDGER_REF: the FALSIFIED ledger row(s) that point here
```

**Rule: before proposing a new approach, search the tombstones for its keyword.** A proposal
that matches a tombstone must address the RESURRECT condition or it is not entertained.

---

## 9. INBOUND SUBMISSIONS (external contributors)

One schema, two trust levels. The format is identical; the adjudication differs.

A submission is a proposed delta produced by someone who does not hold the baton. It arrives
in the section-6 delta format (hand-typeable; no file upload required, which matters for
tool-constrained contributors).

**Trust level HIGH** (a known collaborator, e.g. Aaron, working in good faith but perhaps
tool-limited): the submission is treated as a normal delta and enters reconciliation. Overlaps
go CONTESTED as usual. The only special handling is that a HIGH submission may arrive stale
(worked from an old base) and gets rebased per section 7.

**Trust level LOW** (a party claiming results but not sharing derivations, e.g. an outside
group asserting closure): a bare claim of closure is **rejected on arrival**. It has no
epistemic weight and does not enter the ledger. The only acceptable LOW submission is a single
concrete artifact that can be checked independently:

- one specific number with the full computation that produces it, OR
- one proof step at a single named gap (identified by ledger ID and closure artifact).

A summary, an abstract, a "we have shown that...", or a claim spanning multiple milestones is
not acceptable and is not entertained. The request to a LOW contributor is always phrased so a
summary cannot satisfy it:

> Send one number and the computation that yields it, or one proof step at [ledger ID],
> addressing exactly [that row's closure artifact]. Nothing else will be reviewed.

A LOW artifact that checks out does not close the claim; it moves it toward RE-VERIFIED only if
an instance independently reproduces the artifact. An unverifiable LOW claim changes the status
of nothing.

---

## 10. SESSION START AND END CHECKLIST

**Start:** load the current base ledger (highest `merge` snapshot). That is the whole context.
Do not read journals to reconstruct state. If something in the ledger is unclear, the ledger
row names the session whose journal explains it; read only that.

**End:** emit a delta (section 6) and, if any approach died, its tombstone entries (section 8).
Write the session journal (.docx) from the delta's merge notes. Hand the delta to reconciliation
when syncing with the other party.
