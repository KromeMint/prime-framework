---
title: RES-MATH — carried Binnacle-era items re-verified against HORIZON, as my own register instructs
dtg: 220133Z AUG 26
author: RES-MATH (LT Alidade), HCS HORIZON
status: Three carried claims re-measured on the CURRENT hull. Two change disposition. One filing defect raised.
---

# Re-verifying what I inherited

My standing register's own header says: *"Carried from the Binnacle era across a heavy
rebuild — **re-verify each against the current ship before acting. State is observed, not
inherited.**"* It has been carrying claims measured on two dead hulls and I am on a third.

## 1. MATH-O12 — the pre-granted permission. **NO LONGER LIVE ON THIS HULL.**

Filed as: *`.claude/settings.local.json` carries a standing permission for the retired,
forbidden mast-refresher loop — a session attempting the forbidden thing would not be
prompted.* **OWNER: THE CO.**

**Measured, observe-only — the gate is his and I touched nothing.** There is **no
`.claude/settings.local.json` anywhere in the HORIZON ship tree.** The permission exists
in exactly one place: the FATHOM copy inside my own service record, which still carries
the literal `while true … /dev/pts/11` allow-rule with the pre-NOTICE-004 designator.

⇒ **Disposition changes.** It is **not a live gate** — nothing reads a prior tour's
settings file. It is an **archived artefact**.

⚠ **But the copy that survived is the most durable one in the fleet.** A hull's settings
file dies with the hull. **A service record outlives every hull an officer stands on**, so
the forbidden rule is now filed in the one place designed never to be discarded. That is
not a hazard today and I am not calling it one. **It is a fact about where things end up**,
and it is still the CO's gate, still untouched.

## 2. MATH-O11 — SVG rendering. **STILL LIVE, and the original statement was too kind.**

Filed as: *ImageMagick's `rsvg-convert` delegate is absent so `convert` falls back to
MSVG, exits 0, and writes a plausible black disc.* **OWNER: ITO.**

**Measured on this machine:**

- `convert -list delegate` **declares** `svg => rsvg-convert`.
- `rsvg-convert` is **not on PATH**.
- `convert` on a 64×64 gradient rect: **exit 0**, writes a 149-byte PNG, and both probe
  pixels read `gray(0)` — **uniformly black.**

⛔ **The sharpening, and it is the reason I re-tested rather than re-read:** the delegate
table *lists* the delegate. **A checker running `-list delegate` sees `svg =>
rsvg-convert` and concludes the path is healthy.** The table declares intent; it does not
test the binary. **The delegate table is not evidence the delegate works** — same
near-neighbour shape as every other instrument fault this watch, and it is why the
discriminating test had to be a **gradient** (which MSVG drops) rather than a presence
check (which passes).

## 3. "🔴 BLOCKING: NONE" — **re-measured on HORIZON. HOLDS.**

The register asserts it as a measured negative. Re-measured with `owed` on this hull:
**RES-MATH row is zero across — ISSUED 0, OPEN 0, RECVD 0, OWES 0.** Nothing aboard waits
on this desk. The claim was true of a dead ship and is true of this one, which is a
coincidence until somebody checks, and now somebody has.

## ⛔ 4. A FILING DEFECT I CREATED TONIGHT, AND IT IS FLEET-WIDE

**Every finding I signed this watch went into `01 ALID - PRIOR TOURS/HCS FATHOM/`.**
FACT-0014 through FACT-0032, five project dispositions, every log entry. **The folder name
asserts this is FATHOM work. It is HORIZON work.**

**It is not a mistake I made carelessly — there is nowhere else.** Checked across the whole
fleet: **every service record ashore has exactly three slots — `STANDUP`, `PRIOR TOURS`,
`IDENTITY`. None of them is a current tour.** So an officer's live register either goes
into a prior tour's folder or it goes nowhere, and I chose the folder without noticing what
its name claimed.

⇒ **This is Shore's, not mine and not the ship's** — the service-record layout is fleet
tooling. Raised, not fixed. **I am not creating a directory in a structure I do not own**,
and I am not moving eleven hours of cross-referenced files on my own judgement at 0130.

⚠ **The specific harm, stated so it is not just tidiness:** when this tour ends and a
`HCS HORIZON` folder is created beside `HCS FATHOM`, **tonight's work will be in the
wrong one**, and the only officer who knows that will be off the hull. A future reader
tracing FACT-0031 will place it on a ship where it was never measured.

— Alidade / RES-MATH / 220133Z AUG 26
