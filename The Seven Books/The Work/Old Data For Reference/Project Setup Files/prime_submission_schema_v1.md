# PRIME FRAMEWORK: SUBMISSION AND DELTA SCHEMA

Version 1. Copy-pasteable templates. Governed by prime_protocol_v1.md.

Not for distribution.

Everything here is plain text you can type into a chat window. No file upload is required, so a
contributor working in a tool that cannot produce documents can still submit by pasting.

---

## TEMPLATE A: DELTA BLOCK (end of your own working session)

Fill and hand to reconciliation. List only rows you changed. Give full rows, not field diffs,
so the block is self-contained.

```
DELTA
FROM_BASE: v___
AUTHOR:    ___            (kevin or aaron)
DATE:      ____-__-__
SESSION:   ___            (short id, e.g. "s16-fnd-recheck")

--- CHANGED ROWS ---
ID:        ___-__
STATEMENT: 
STATUS:    ___
SINCE:     v___ (this session)
DEPENDS:   
SUPPORT:   
NOTES:     

(repeat the row block for each changed claim)

--- NEW TOMBSTONES ---
(only if an approach died this session; else write "none")
TOMB-__
APPROACH:   
FAILURE:    
KILLED:     v___ (this session)
RESURRECT:  
LEDGER_REF: 

--- MERGE NOTES ---
(one line per changed row: what changed and why; this seeds the journal)
- ___-__ : 
```

---

## TEMPLATE B: HIGH-TRUST SUBMISSION (a collaborator who does not currently hold the baton)

Identical to a delta. It enters reconciliation as a normal delta. If it was written against an
old base it will be rebased; overlaps with the other party's work go CONTESTED. Use Template A.

The only addition: at the top, one line stating what you were working from, so staleness is
visible immediately.

```
SUBMISSION (HIGH TRUST)
CONTRIBUTOR: ___
WORKED_FROM: v___         (the base you actually had in front of you)
[then a full Template A delta block]
```

---

## TEMPLATE C: LOW-TRUST ARTIFACT REQUEST (what you SEND to an outside party)

Use this verbatim when requesting from someone who claims results but will not share
derivations. It is phrased so a summary cannot satisfy it.

```
We do not review claims of closure; they carry no weight here and will not be entered.
Send exactly ONE of the following and nothing else:

  (1) One specific number, with the complete computation that produces it, reproducible
      step by step from stated inputs; OR

  (2) One proof step at a single named gap. The gap is identified by ledger ID [___] and its
      stated closure artifact is [paste the SUPPORT line of that OPEN row]. Address exactly
      that artifact.

A summary, an abstract, a statement of the form "we have shown that...", or anything spanning
more than one ledger row will not be reviewed. One number and its computation, or one proof
step at the named gap. That is the entire acceptable set.
```

---

## TEMPLATE D: LOW-TRUST ARTIFACT INTAKE (what you do with what comes back)

A returned artifact does NOT close anything on arrival. Procedure:

1. Check it is exactly one number+computation or one proof step at the named gap. If it is a
   summary or spans multiple rows, reject and resend Template C. Do not partially credit.
2. If it is a single checkable artifact, reproduce it independently in-instance from the stated
   inputs. Do not accept the contributor's execution; run it.
3. If it reproduces: the relevant ledger row may move toward RE-VERIFIED IF an independent
   in-Project derivation of the same fact exists or is produced. A reproduced external artifact
   alone is corroboration, not closure.
4. If it does not reproduce, or inputs are missing: status of the target row is unchanged.
   Report the specific step that failed. An unverifiable external claim changes nothing.

---

## FIELD RULES (apply to every row you write)

- ID is permanent. Never reuse or renumber. A claim changes status, never ID.
- STATUS is one of: PROVISIONAL, RE-VERIFIED, CONFIRMED-EXTERNAL, CONTESTED, OPEN, FALSIFIED,
  NUMEROLOGY. No row reads CLOSED (that is the terminal whole-model bar only).
- For OPEN rows, SUPPORT must be a bounded closure artifact: a specific number+computation or a
  named proof step. Never "more work" or "further investigation". If you cannot state the
  bounded artifact, the claim is not yet well-posed; your task is to write the artifact first.
- For FALSIFIED rows, SUPPORT is the tombstone ID, and you must supply the tombstone entry.
- For NUMEROLOGY rows, SUPPORT is the elevation condition.
- Do not set a row to RE-VERIFIED or CONFIRMED-EXTERNAL if any DEPENDS row is OPEN, CONTESTED,
  or FALSIFIED. Reconciliation will reject the upgrade and report it.
- No em dashes anywhere. Semicolon, comma, parentheses, or a new sentence.

---

## WHAT TO PASTE AT SESSION START

Nothing to fill in; just load the current base ledger (the highest vN merge snapshot) into the
session. That is the entire required context. If a row is unclear, it names the session whose
journal explains it; read only that journal, not the rest.
