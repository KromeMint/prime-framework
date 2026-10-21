# PRIME FRAMEWORK: NEW PROJECT SETUP

Version 1. One-time setup card for each of the two mirror Projects (Kevin's and Aaron's).

Not for distribution.

---

## WHAT GOES IN EACH PROJECT

Both Projects are identical except for whose chats live in them. Each contains:

1. **System prompt**: the thin mathematician persona (provided separately; disposition-heavy,
   no baked-in framework state). The persona carries HOW to work; the ledger carries WHAT is
   currently true. This split is deliberate: the ledger is the only thing that can go stale, so
   it is the only thing that must be maintained.

2. **prime_protocol_v1.md**: the rulebook. Identical in both Projects.

3. **prime_submission_schema_v1.md**: the copy-pasteable templates. Identical in both.

4. **The current base ledger** (highest vN merge snapshot). Starts as
   prime_ledger_v1_2026-07-03_merge.md.

5. **The current tombstone registry** (highest vN). Starts as
   prime_tombstones_v1_2026-07-03.md.

6. **Archive** (optional, low priority to load): the legacy .docx journals (master handoff,
   S11, S12, S12 handoff, M13, M14, M15, and the v1-v8 files). These are audit trail only. A
   fresh instance does NOT read these to come up to speed; it reads the ledger. They are kept so
   that when a ledger row cites a session, the reasoning can be retrieved.

---

## HOW A FRESH INSTANCE COMES UP TO SPEED

The whole point of this structure is that this is cheap. The procedure is:

1. Read the current base ledger. That is the state of the project. Done.
2. Do NOT read the legacy journals to reconstruct state. They contain contradictions (the same
   milestone marked CLOSED and OPEN in different documents) that the ledger has already
   adjudicated. Reading them re-imports the drift the ledger exists to eliminate.
3. If a specific row is unclear, it names the session whose journal explains it. Read only that
   one journal, for reasoning, not for state.
4. Check the tombstones before proposing any approach.

A correct "come up to speed" is one ledger read, not sixteen document reads. If an instance
finds itself re-deriving the current state from the journals, the structure has failed and the
instance should stop and just read the ledger.

---

## STARTING STATE (as of v1)

Everything is PROVISIONAL or OPEN by deliberate decision. No individual claim is CLOSED; that
label is reserved for the terminal whole-model bar. Prior "CLOSED" labels in the journals were
minted on first derivation and are not carried; claims earn RE-VERIFIED only by independent
re-check inside the new Project.

The honest consequence, stated plainly so it is not a surprise: the new Project opens with a
visibly shorter "settled" column than the journals appeared to show. Several milestones that
read CLOSED in M13/M14 (M19 particle mapping, M21 projection matrix, M22 metric, M24 couplings)
are OPEN here, because they inherited from a superseded simultaneous-closure chain and have no
independent grounding. This is the point, not a regression. What is real is still real; it is
just labeled at the strength it has actually earned.

The solid provisional core (axiom chain to K=C, BC, I(p,q), the two-sector geometry, the G2
external chain) is intact and carried. The dead lines (tree Yukawa, the 2pi/I coupling ansatz,
the fixed-point simultaneous closure, quartz-from-archons) are tombstoned so they are not
re-attempted.

---

## THE FIRST FEW SESSIONS, SUGGESTED

Not binding, but this order banks cheap wins and hardens the core before building outward:

1. Close XC-9 and XC-10 (the two M20 Q1 citation gaps). Pure write-up, no new math. Moves the
   I(p,q) uniqueness result (XC-1) from provisional-with-gaps to provisional-clean.
2. Re-derive GEO-8 (Hopf fiber direction + color basis) independently. Highest-value re-check;
   it is the one salvageable M14 result and it unblocks GEO-7. If it survives, it earns
   RE-VERIFIED; if it fails, M15's SL(2,3) discussion loses its footing and we learn that early.
3. Write the A4/S4-physical-scale claim as a well-posed ledger row with a bounded closure
   artifact. It currently has no ID because no one has posed it as a checkable claim; posing it
   is the first task. This is the highest-value structural target behind the sin^2(theta_W) gap.
4. Reproduce GEO-2 (600-cell spectrum) once in-Project to earn RE-VERIFIED on the A5 anchor.

MET-1 (the M21 projection matrix) is the primary structural gap and gates most physical claims,
but it is expensive and should follow the cheap hardening above, not precede it.

---

## MAINTENANCE DISCIPLINE (the failure mode to avoid)

A stale ledger that claims to be authoritative is worse than an obviously fragmentary set of
journals, because it is trusted. The structure only works if:

- Every session ends with a delta (even a one-row delta). No silent state changes.
- Reconciliation actually runs the integrity checks (dependency closure, two-tier closure,
  no-deletion of falsified). It is not a rubber stamp.
- CONTESTED is used honestly when the two parties collide, and adjudicated promptly. A CONTESTED
  row left standing for many cycles is drift wearing a label.
- No row moves to RE-VERIFIED without a re-check in a different instance than the one that
  produced it. First derivation is PROVISIONAL, always.

If these slip, the ledger stops being the single source of truth and the project is back to
re-deriving state from journals at cost. The entire value is in the discipline, not the format.
