# PROVENANCE — Icosian Lattice Computer / Prime Framework

**What this proves:** that the exact bytes listed in each manifest existed at the attested
time, per two independent timestamp authorities in two jurisdictions who have no stake in
this work and could not have colluded with it.

**What it does not prove:** authorship, originality, or correctness. It proves *existence at
a time* — the one thing a later claimant cannot manufacture.

## Five stamps. Cite the last one; keep them all.

    04:39:35 UTC  74302ce  work existed. NOT independently reproducible.
    20:07:55 UTC  1a2f5d2  `make reproduce` passes from a clean checkout.
    20:52:38 UTC  0c1595e  + N=8 SIMD on silicon: C^15 = -I across 8 engines.
  -- 11 SEP 2026 --
    21:26:56 UTC  f323683  + programmable machines on silicon: a compiled String
                           executed exactly, and two CPUs running loaded programs.
  -- 13 SEP 2026 --
    01:34:27 UTC  4e5462a  + co-resident capstone, structural backprop, and scaling to
                           144 plates / 17,280 nodes. REPO-SCOPED: this one is
                           reproducible from a clone by anyone.

### The repo-scoped stamp (13 SEP) — verify it without trusting this machine

    git clone https://github.com/KromeMint/icosian-lattice-computer
    cd icosian-lattice-computer && git checkout 4e5462ab65f83d092fe655a2cb0839e701de318b
    git rev-parse HEAD^{tree}          # expect 39454f4485aeda72323b96c5052be88be6020879
    git ls-files -z | sort -z | xargs -0 sha256sum > /tmp/m.txt

Then prepend the four `#` header lines from `manifest-repo-20260913T013419Z.txt` and the sha256 of the
whole file is `bae1094f349a00c527676916cb2641c450f933ca68112d5fe7a1a821d4b399a3`, which is what the two tokens attest.

⚑ **Why this stamp differs from the four before it.** Those covered working directories on one
machine — real evidence, but only checkable by someone holding that disk. This one covers the
**344 git-tracked files and nothing else**, with the commit and tree hashes written into the
manifest header. A stranger can regenerate it from a clone. That moves the claim from *"these
bytes existed here"* to *"these bytes existed, and you can confirm it yourself."*


Each is a floor, not a ceiling, and floors are cheap. An earlier stamp still proves the work
existed earlier; a later one covers more and covers a version a stranger can actually run.

## Current stamp

    1,004 files  ->  manifest-20260911T212604Z.txt  ->  SHA-256 root  ->  RFC 3161 tokens x2

    root      50a81cd79ce064e875018bcedf16c1391c557af54e22439a5ffe0db003001053
    git HEAD  f3236837ba561d11d4259e165dd2f17e918e8fd8
    verdicts  two_buffer: 29 exact closures in Z[phi], 1024/1024 ILA samples,
                          validity masks the closing edge, r=2 control -> 0
                          WNS +0.754 ns @ 213.356 MHz -> fmax ~254 MHz, 0 DSP, 5.3% LUT
              perm_cpu:   loaded program -> antipode in 15 ticks, halt at state 0
                          1024/1024 samples, fmax ~320.6 MHz, 0 DSP, 1.3% LUT
              reg_cpu:    factorial(5) = 120 exact on chip, 1024/1024 samples
                          fmax ~94.5 MHz -- MISSES the 150 MHz constraint on 2,096
                          of 11,851 endpoints, reported as a miss, not re-constrained

Covered: the git repo, `Desktop/KV260-scan15`, and `PrimeFramework/Compute Model`.

⚠ **Coverage differs from the 10 SEP stamp and the difference is deliberate.** That manifest
carried 1,239 entries including **498 Vivado `.Xil` scratch files and 25 git internals**. `.Xil`
is per-build temporary state that changes on every run, so stamping it adds noise and makes the
manifest unverifiable later. Excluding it, real content went **up**: `PrimeFramework/Compute Model`
282 -> 288 files. Nothing was dropped.

⚠ **Correction to an earlier claim in this file:** previous versions said `Corpus To Be
Consolidated` was covered. **No such directory exists on this machine, and the 10 SEP manifest has
no entries for it either** — that line was wrong when it was written, not broken since.

| authority | jurisdiction | stamped |
|---|---|---|
| FreeTSA | Germany | Sep 11 21:26:56 2026 GMT |
| DigiCert | United States | Sep 11 21:26:56 2026 GMT |

Both authorities attested **the same second**, independently, in two jurisdictions.

## Verify it yourself

    sha256sum manifest-20260911T212604Z.txt   # expect 50a81cd79ce064e875018bcedf16c1391c557af54e22439a5ffe0db003001053

    openssl ts -verify -in resp-freetsa-20260911T212604Z.tsr -queryfile req-20260911T212604Z.tsq \
      -CAfile freetsa-cacert.pem -untrusted freetsa-tsa.crt
    openssl ts -verify -in resp-digicert-20260911T212604Z.tsr -queryfile req-20260911T212604Z.tsq \
      -CApath /etc/ssl/certs

    sha256sum -c manifest-20260911T212604Z.txt --ignore-missing | grep -v ': OK'

⚠ **Two of the 1,004 entries will not verify, and the reason is recorded here rather than left
for you to find.** `Desktop/KV260-scan15/runs/coresident-both/build_cob.log` and `vivado.log`
were **open and being appended to by a running Vivado build at the moment they were hashed**, so
their recorded digests are of a file state that lasted milliseconds. Both have since gone static
at a larger size. Everything else verifies. The lesson generalises: **a manifest must not cover a
file something is still writing.** Future stamps should exclude live run folders, or be taken
when no build is running.

**Controlled both directions at creation, and measured correctly:** the correct request verifies
**rc 0** on both authorities; a deliberately different request returns **rc 1** on both. (The exit
code must be read from `openssl` directly -- piping it through `tail` reports the pipe's status and
silently turns a failed control into an apparent pass.) A verifier that accepted anything would prove nothing, so
that failure is part of the evidence.

⚠ `post_route_n8.dcp` is committed in **two parts** — 112,051,705 bytes, over GitHub's
104,857,600 single-file limit, and gzip -9 only reaches 106,320,164 because a `.dcp` is
already a deflate container. Its full-file SHA-256 is at
`silicon/evidence/checkpoints/post_route_n8.dcp.sha256`; `make dcp` rejoins and verifies.

## Privacy

Only a 32-byte digest and a nonce left this machine — each request is **69 bytes** and decodes
to the hash and nothing else. No filenames, no paths, no content.

## Care

Keep this directory with the work and back it up with it. Tokens are worthless without the
manifest; the manifest is worthless without the files. Re-stamp after significant new work.
