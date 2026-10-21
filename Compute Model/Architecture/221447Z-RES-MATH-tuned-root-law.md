# THE TUNED ROOT LAW — a missing result in String Mathematics Module 3

**RES-MATH · Lt R. Alidade · HCS HORIZON · 221447Z AUG 26**
**Found by reading all six modules and the series summary end to end.**
**Grade: THEOREM (derived) + VERIFIED (six exact cases, ℚ arithmetic, no floats).**

---

## THE DEFECT

Module 3 §2.4 states the **Tuned Root Theorem**: for B~n~ = p(n)r^n with deg p = k, the
lineage is annihilated at depth k+1. The series summary carries it as *"Tuned Root Theorem —
p(n)rⁿ dies at depth k+1 | 3 §2.4."*

⚠ **That is a TERMINATOR theorem carrying the word ROOT in its name.** Module 1 §8.1 defines
the Root String as *the substring at which the descent becomes constant* and the Terminator as
the all-zero row beneath it. **§2.4 establishes only the second.**

⛔ **AND FOR r ≠ 1 THERE IS NO ROOT STRING AT ALL.** The row above the Terminator is not
constant. **No module says this**, and Module 1's entire diagnostic apparatus — the Root Law
R = A·k!, reading a tree backwards (§11) — is built on a constant row.

## THE RESULT

Module 3 §2.3 proves h~r~[p(n)r^n] = r · [Δp](n) · r^n. Iterate k times on deg p = k with
leading coefficient A, using Module 1 §9.5's lemma for Δ^k p = k!·A:

> ### THE TUNED ROOT LAW
> **kS~(r)~ = k! · A · r^(n+k)**
>
> The depth-*k* row of a tuned lineage is **geometric with ratio r**, not constant. It is
> constant **iff r = 1**, which is exactly Module 1.

## WHY THIS IS WORTH HAVING — THE INSTRUMENT READS THREE THINGS, NOT TWO

Module 1 §10.3: *the Root sees exactly two things* — degree *k* (from the depth) and leading
coefficient *A* (from R/k!). **Under tuning the penultimate row carries a third:**

| read from | gives |
|---|---|
| the depth at which the row goes geometric | **k**, the polynomial degree |
| the ratio between adjacent entries of that row | **r**, the tuning |
| any entry, divided by k!·r^(n+k) | **A**, the leading coefficient |

⇒ **A tuned tree reports its own tuning.** Module 1's Root cannot do this because at r = 1 the
ratio is 1 and carries no information — **the tuning is invisible precisely in the one case the
series studied for three modules.**

## VERIFICATION — exact ℚ, no floats in the path

| case | source | k | A | r | depth-k row matches k!·A·r^(n+k) | depth k+1 zero | row constant |
|---|---|---|---|---|---|---|---|
| n·2^n | **M3 §2.5, syllabus's own table** | 1 | 1 | 2 | ✔ 2,4,8,16,32 | ✔ | **no** |
| (n+1)3^n | **M3 Ex.2, syllabus's own table** | 1 | 1 | 3 | ✔ 3,9,27,81 | ✔ | **no** |
| n·(−1)^n | **M5 §3.2, syllabus's own table** | 1 | 1 | −1 | ✔ −1,1,−1,1 | ✔ | **no** |
| (2n²+5)4^n | constructed | 2 | 2 | 4 | ✔ 64,256,1024 | ✔ | **no** |
| n³·5^n | constructed | 3 | 1 | 5 | ✔ 750,3750,18750 | ✔ | **no** |
| (3n²−n+7)(−2)^n | constructed | 2 | 3 | −2 | ✔ 24,−48,96,−192 | ✔ | **no** |

**Six for six. Three are the syllabus's own printed tables** — so the result is already sitting
in the documents, observed once and never generalised. **M3 §2.5 even writes it out at the
instance:** *"note 1S~(2)~ = 2,4,8,16,32 = 2^(n+1), which is r·(Δp)·r^n with Δp = 1."*

## WHAT IT COSTS TO FIX

Three edits, none structural:

1. **M3 §2.4** — add the Root Law statement and one line: *for r ≠ 1 the depth-k row is
   geometric, not constant, so this theorem is about the Terminator.*
2. **M3 §3.4** — the table's "Depth" column already reads k+1 throughout; add a column
   distinguishing **Root row** (constant only at r = 1) from **Terminator depth**.
3. **Series summary §4** — the consolidated table entry is named *Tuned Root Theorem* and
   described as *dies at depth k+1.* **Name and description disagree.**

⚑ **This supersedes MATH-O1 finding F1** (*"neither M3 nor the summary says the Root is the
r=1 case"*), which was over-stated and is struck at 221437Z. **The truth is better: the Root
EXISTS only at r = 1**, and that is why the tuned theorem is a terminator result — the module
was correct and never said why.

⛔ **NOT WRITTEN INTO THE MODULES.** The CO's hold on syllabus edits stands. This is the
finding, derived and verified, ready to apply on his word.
