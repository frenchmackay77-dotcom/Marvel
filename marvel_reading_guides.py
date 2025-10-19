#!/usr/bin/env python3

"""
marvel_reading_guides.py

Single-file tool that:
 - Queries the Marvel Developer API.
 - Caches API responses and metadata to ~/.marvel_cache.
 - Builds reading guides by series, character, or story.
 - Orders issues canonically and supports per-series override lists.
 - Includes creators and short synopsis options.
 - Exports JSON, Markdown, EPUB (optional ebooklib).
 - Saves generated guides into the cache for browsing.
 - Small Flask UI with admin page to view and edit per-series overrides.
 - Minimal Streamlit UI option to browse saved guides.

Requirements:
 - Python 3.8+.
 - pip install requests python-dateutil.
 - Optional: pip install ebooklib Flask streamlit.
 
 Create config.py next to this script:
 PUBLIC_KEY = "your_public_key".
 PRIVATE_KEY = "your_private_key".
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
import requests
from datetime import datetime
from dateutil import parser as date_parser
from typing import Any, Dict, List, Optional, Tuple

# Optional UI deps

try:
    from flask import Flask, render_template_string, send_from_directory, abort
except Exception:
    Flask = None
    
# CONFIG: Import your keys from config.py

try:
    from Config import PUBLIC_KEY, PRIVATE_KEY
except Exception:
    PUBLIC_KEY = None
    PRIVATE_KEY = None
    
# Constants
