"""Vercel serverless entrypoint.

Vercel's @vercel/python runtime imports `app` from this module. We add the
backend folder to the path and re-export the existing FastAPI app unchanged.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "backend"))

from app import app  # noqa: E402,F401
