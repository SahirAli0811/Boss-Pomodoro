from __future__ import annotations

import json
import random 
from dataclasses import dataclass
from pathlib import path 
from typing import Any

@dataclass(frozen=True)
class Boss:
    name: str
    title: str
    max_hp: int
    art_idle: str 
    art_hit: str
    art_defeated: str

BOSSES: list[Boss]=[
    Boss(
        name="Your MOM",
        title="Devourer of Unfinished Tasks",
        max_hp=250,
        art_idle=(
            "      /\\___/\\      \n"
            "     (  o   o  )     \n"
            "    ==(  =^=  )==    \n"     
            "   /   )     (   \\   \n"      #got this from free emoji from text site 
            "  /___/       \\___\\  \n"
            "     /|  |||  |\\     "
        ),
        art_hit=(
            "      /\\___/\\   *! \n"
            "     (  >   <  )  // \n"
            "    ==(  =O=  )==    \n"
            "   /   ) ~ ~ (   \\   \n"
            "  /___/       \\___\\  \n"
            "     /|  |||  |\\     "
        ),
        art_defeated=(
            "      .  ___  .      \n"
            "     (  x   x  )     \n"
            "    ==(  ___  )==    \n"
            "       ~ ~ ~ ~       \n"
            "    [ VANQUISHED ]   \n"
            "                     "
        ),
    ),
    Boss(
        name="3 Headed Ninja Turtle",
        title="Weaver of Infinite Feeds",
        max_hp=250,
        art_idle=(
            "    (o_o) (o_o) (o_o)\n"
            "      \\     |     /  \n"
            "     .-'---'---'-.   \n"
            "    /  [=======]  \\  \n"
            "   |   |  ___  |   | \n"
            "   '---'       '---' "
        ),
        art_hit=(
            "    (>_<) (X_X) (>_<)\n"
            "      \\  *  |  *  /  \n"
            "     .-'---'---'-.   \n"
            "    /  [//===//]  \\  \n"
            "   |   |  ___  |   | \n"
            "   '---'       '---' "
        ),
        art_defeated=(
            "    (x_x) (x_x) (x_x)\n"
            "      .     .     .  \n"
            "     .-'-------'-.   \n"
            "    [ FEED CLOSED ]  \n"
            "                     \n"
            "                     "
        ),
    ),
    Boss(
        name="Cloud",
        title="Segfault Sentinel of Deep Code",
        max_hp=250,
        art_idle=(
            "      .---------.    \n"
            "     |  [0x000]  |   \n"
            "    /|  O     O  |\\  \n"
            "   / |   =====   | \\ \n"
            "     |___________|   \n"
            "      ||       ||    "
        ),
        art_hit=(
            "      .---------. !  \n"
            "     |  [ERR!!]  |   \n"
            "    /|  >     <  |\\  \n"
            "   / |   ~~~~~   | \\ \n"
            "     |___________|   \n"
            "      ||       ||    "
        ),
        art_defeated=(
            "      .---------.    \n"
            "     |  [0x200]  |   \n"
            "     |  x     x  |   \n"
            "     |   -----   |   \n"
            "    [ PATCHED OK ]   \n"
            "                     "
        ),
    ),
    Boss(
        name="Creepy Cloud",
        title="Lord of Claude Code and Waster of Water",
        max_hp=300,
        art_idle=(
            "        .-***-.      \n"
            "       / (O) (O)\\    \n"
            "      |    /_\\   |   \n"
            "     /|  |_____| |\\  \n"
            "    / |   /   \\  | \\ \n"
            "      '---'   '---'  "
        ),
        art_hit=(
            "        .-***-.  *   \n"
            "       / (>) (<)\\    \n"
            "      |    /_\\   |   \n"
            "     /|  |~~~~~| |\\  \n"
            "    / |   /   \\  | \\ \n"
            "      '---'   '---'  "
        ),
        art_defeated=(
            "        .-----.      \n"
            "       / (x) (x)\\    \n"
            "      |    ___   |   \n"
            "    [ MVP SHIPPED ]  \n"
            "                     \n"
            "                     "
        ),
    ),
]