"""Compatibility wrapper for running demos from the repo root.

This repository vendors the actual Python package under
`segment_anything/segment_anything/`. When a demo is executed from the
`Grounded-Segment-Anything` root, Python sees the outer directory first and
creates a namespace package that does not expose the expected symbols.

Re-export the inner package so imports like
`from segment_anything import sam_model_registry, SamPredictor`
work both before and after installation.
"""

from .segment_anything import *  # noqa: F401,F403
