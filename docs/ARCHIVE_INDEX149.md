# JuniorStock legacy compliance census 149 (2026-12-31)
Guard v4 rc0 pack122 close 2bb4f6a1aab32d37. Live head 0fe4d3ad.
Local clone census (behind live, dirty): 305 files 618,730B.
SVD 23 files/37 hits pre-modernize (live top surfaces trit adapters stage148);
CDN 1 index (live zero-CDN stage148); sim/mock 26 files/45 hits mostly
engine/*_loop stubs; call-layer strings 12 files/12 hits (descriptive bound:
no ACCUMULATE/AVOID/tax calls ship); Fable/Chronus 0 in local py census
(live renames done); Apache 1 = stale local LICENSE placeholder, live MIT
since start; personal 0; 0.0.0.0 3 (Dockerfile/docs/tech sheet, never bind);
plain api_key 0. Duplicates: only empty __init__ x4.
Bloat: quant 261KB (42%), quant/calibration 10 files, engine 16 *_loop
stubs, bots/execution/strategies legacy. Archived copies + sha256 manifest:
JuniorAssets archive/juniorstock149/ (30 files,
209784B). Originals never deleted; pointer
modules in JuniorStock docs/ARCHIVE_INDEX149.md.
Disposition: calibration/loops = archive-bloat, not modern arch surface;
modern surface = engine/sovereign_engine, profit_oracle_tracking,
arch_registry, trit_manifold (MIT, descriptive, flags false).
