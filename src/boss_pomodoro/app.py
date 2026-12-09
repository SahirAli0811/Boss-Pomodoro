from __future__ import annotations

import argparse
import random
from pathlib import Path

from textual.app import App,ComposeResult
from textual.binding import Binding
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import Button, Footer, Header, ProgressBar, RichLog, Static

try:
    from boss_pomo