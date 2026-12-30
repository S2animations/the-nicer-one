"""Shared Kokoro helpers for THE NICER ONE.

Two local fixes for this machine's packages (all free, no downloads):

1. espeakng-loader 0.2.4 on macOS arm64: its bundled espeak-ng data path is
   broken (the dylib looks for phontab under a build-machine path and exits 1).
   misaki's espeak fallback calls espeakng_loader.get_data_path(), so we patch
   it to the Homebrew espeak-ng-data directory (espeak-ng 1.52.0, local).
2. torch 2.16.0 no longer exports torch.jit.script / torch.jit.trace, which
   spacy_curated_transformers (loaded by spacy) touches at import time. We
   re-attach the same functions from torch.jit._script / torch.jit._trace.
"""
import os
from pathlib import Path

_CANDIDATES = (
    os.environ.get("KOKORO_ESPEAK_DATA"),
    "/opt/homebrew/share/espeak-ng-data",
    "/usr/local/share/espeak-ng-data",
    "/usr/share/espeak-ng-data",
)


def use_system_espeak_data():
    """Point espeakng_loader at a usable espeak-ng-data dir. Call before importing kokoro/misaki."""
    import espeakng_loader

    for p in _CANDIDATES:
        if p and (Path(p) / "phontab").exists():
            espeakng_loader.get_data_path = lambda: p
            return p
    raise RuntimeError(
        "No usable espeak-ng-data (phontab) found. Install espeak-ng or set KOKORO_ESPEAK_DATA."
    )


def patch_torch_jit():
    """Re-attach torch.jit.script / trace if this torch build does not export them."""
    import torch
    import torch.jit

    if not hasattr(torch.jit, "script"):
        import torch.jit._script as _js
        torch.jit.script = _js.script
    if not hasattr(torch.jit, "trace"):
        import torch.jit._trace as _jt
        torch.jit.trace = _jt.trace


def make_pipeline(lang_code="a"):
    use_system_espeak_data()
    patch_torch_jit()
    from kokoro import KPipeline
    return KPipeline(lang_code=lang_code, repo_id="hexgrad/Kokoro-82M")
