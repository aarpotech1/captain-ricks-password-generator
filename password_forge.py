"""PASSWORD FORGE — the heart of Captain Rick's Autonomous Password
Generator, an AARPOTECH program built at Captain Rick's word
(2026-12-23). Free password generator for all — guaranteed.

This module makes two things, and only two things:

  * PASSWORDS — strong ones, drawn with cryptographic technology:
    every choice in this file comes from Python's `secrets` module,
    which reads the operating system's own secure randomness. No
    seeded dice, no patterns, no `random` module anywhere.
  * NAMES — fresh gamer names and usernames, drawn the same secure
    way from word banks written for this program, in a handful of
    styles, several candidates per call so a person can pick one
    they like. A name made here is an idea, offered on the spot.
    Whether that name is still free on a given game or service is
    that service's to say — this forge never checks and never
    promises it.

THE SECURITY LAW, ABSOLUTE: this module STORES NOTHING, SENDS
NOTHING, LOGS NOTHING. It imports no file, network, socket, or
logging machinery at all. A password or a name exists in memory
only long enough to be handed back to the caller, and after that
it lives only where the caller puts it — on the screen, and then
in the person's own keeping (Muse's Secure Vault is where kept
passwords live; this forge MAKES them, it does not keep them).
"""

import math
import secrets
import string

# ------------------------------------------------------------------
# Character sets
# ------------------------------------------------------------------

LOWER = string.ascii_lowercase          # abcdefghijklmnopqrstuvwxyz
UPPER = string.ascii_uppercase          # ABCDEFGHIJKLMNOPQRSTUVWXYZ
DIGITS = string.digits                   # 0123456789
SYMBOLS = "!@#$%^&*()-_=+[]{};:,.<>?/"   # marks a person can type anywhere

# Look-alike characters people mix up when they read a password back:
# capital i, small L, one, capital o, zero, pipe, backtick, quotes.
AMBIGUOUS = "Il1O0|`'\""

# THE CAPTAIN'S LENGTH RULE (his settlement, Dec 23, 2026): passwords
# run UP TO 8 CHARACTERS LONG — never longer. The full set rides in
# the mix (symbols, numbers, and letters together), and the strength
# readout tells the truth about what eight characters measures:
# 8 characters drawn from the full 88-character pool is about
# 51.7 bits of entropy. The meter says so, plain.
MAX_LENGTH = 8
DEFAULT_LENGTH = 8


def build_pool(upper=True, lower=True, digits=True, symbols=True,
               exclude_ambiguous=False):
    """The set of characters a password may be drawn from, per the
    person's switches. Returns (pool, classes) where classes is the
    list of per-class strings that are switched on."""
    classes = []
    if lower:
        classes.append(LOWER)
    if upper:
        classes.append(UPPER)
    if digits:
        classes.append(DIGITS)
    if symbols:
        classes.append(SYMBOLS)
    if not classes:
        raise ValueError("switch on at least one kind of character")
    if exclude_ambiguous:
        classes = ["".join(ch for ch in cls if ch not in AMBIGUOUS)
                   for cls in classes]
        classes = [cls for cls in classes if cls]
        if not classes:
            raise ValueError("nothing left after removing look-alikes")
    return "".join(classes), classes


def entropy_bits(length, pool_size):
    """Honest strength estimate: each character drawn at random from
    a pool of N carries log2(N) bits, so a password of L characters
    carries about L * log2(N) bits. Returned as a float; callers
    round for display and say 'about'."""
    if length < 1 or pool_size < 2:
        return 0.0
    return length * math.log2(pool_size)


def _shuffle(chars):
    """Fisher-Yates shuffle driven by secrets.randbelow — the same
    secure randomness as everything else in this forge."""
    for i in range(len(chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        chars[i], chars[j] = chars[j], chars[i]
    return chars


def generate_password(length=DEFAULT_LENGTH, upper=True, lower=True,
                      digits=True, symbols=True, exclude_ambiguous=False):
    """One strong password. Every enabled kind of character is
    guaranteed to appear at least once when the length allows it;
    every position is drawn with `secrets`. Length runs 1 up to
    MAX_LENGTH (8) — the Captain's rule."""
    if length < 1:
        raise ValueError("length must be at least 1")
    if length > MAX_LENGTH:
        raise ValueError(
            f"this program makes passwords up to {MAX_LENGTH} characters long")
    pool, classes = build_pool(upper, lower, digits, symbols,
                               exclude_ambiguous)
    chars = []
    if length >= len(classes):
        for cls in classes:
            chars.append(secrets.choice(cls))
    while len(chars) < length:
        chars.append(secrets.choice(pool))
    return "".join(_shuffle(chars))


def generate_passwords(count=1, **options):
    """A batch of passwords — as many as a person needs. There is no
    cap in this program; the caller decides the count."""
    if count < 1:
        raise ValueError("count must be at least 1")
    return [generate_password(**options) for _ in range(count)]


def password_report(length=DEFAULT_LENGTH, upper=True, lower=True,
                    digits=True, symbols=True, exclude_ambiguous=False):
    """The honest numbers for a set of switches: pool size and the
    estimated entropy of one password made with them."""
    if length > MAX_LENGTH:
        length = MAX_LENGTH
    pool, _classes = build_pool(upper, lower, digits, symbols,
                                exclude_ambiguous)
    return {"pool_size": len(pool),
            "entropy_bits": entropy_bits(length, len(pool))}


# ------------------------------------------------------------------
# Name banks — written for this program, AARPOTECH's own words.
# ------------------------------------------------------------------

_STAR_FIRST = ["Nova", "Comet", "Astro", "Rocket", "Captain", "Major",
               "Orbit", "Lunar", "Solar", "Vega", "Orion", "Cosmo",
               "Meteor", "Nebula", "Zenith", "Apollo", "Astro", "Pulsar",
               "Quasar", "Stellar"]
_STAR_SECOND = ["Rider", "Voyager", "Runner", "Pilot", "Ranger", "Fox",
                "Hawk", "Drifter", "Walker", "Seeker", "Guard", "Wing",
                "Blaze", "Storm", "Comet", "Arrow"]

_SHADOW_FIRST = ["Ghost", "Silent", "Night", "Shadow", "Mist", "Echo",
                 "Raven", "Wolf", "Phantom", "Velvet", "Onyx", "Cinder",
                 "Sable", "Umbra", "Whisper", "Viper"]
_SHADOW_SECOND = ["Step", "Fang", "Wing", "Claw", "Veil", "Strike",
                  "Prowl", "Gaze", "Howl", "Edge", "Maw", "Shroud"]

_ROAD_FIRST = ["Dusty", "Iron", "Rusty", "Rebel", "Coyote", "Blaze",
               "Diesel", "Chrome", "Gravel", "Maverick", "Bandit",
               "Tumbleweed", "Copper", "Rowdy", "Nomad", "Grit"]
_ROAD_SECOND = ["Rider", "Wheel", "Boots", "Highway", "Saddle", "Engine",
                "Trail", "King", "Queen", "Jack", "Spur", "Hollis"]

_FRIENDLY_FIRST = ["Lucky", "Happy", "Peppy", "Jolly", "Buddy", "Cookie",
                   "Pickles", "Bubbles", "Waffles", "Pepper", "Buttons",
                   "Noodle", "Muffin", "Zippy", "Sunnyday", "Doodle"]
_FRIENDLY_SECOND = ["Paws", "Smiles", "Gamer", "Player", "Winner", "Pal",
                    "Buddy", "Champ", "Star", "Joy", "Games", "Quest"]

NAME_STYLES = {
    "star": ("Star Captain", _STAR_FIRST, _STAR_SECOND),
    "shadow": ("Shadow", _SHADOW_FIRST, _SHADOW_SECOND),
    "road": ("Road & Wild", _ROAD_FIRST, _ROAD_SECOND),
    "friendly": ("Friendly", _FRIENDLY_FIRST, _FRIENDLY_SECOND),
}


def _name_in_style(style_key):
    _label, firsts, seconds = NAME_STYLES[style_key]
    first = secrets.choice(firsts)
    second = secrets.choice(seconds)
    form = secrets.randbelow(4)
    if form == 0:
        return f"{first}{second}"
    if form == 1:
        return f"{first}{second}{secrets.randbelow(90) + 10}"
    if form == 2:
        return f"{first.lower()}_{second.lower()}"
    return f"{first}{secrets.randbelow(900) + 100}"


def generate_names(style="any", count=6):
    """Several fresh name candidates in one style (or a mix when
    style is 'any'), so a person can pick one they like. Candidates
    only — this forge does not check any game or service, and never
    claims a name is free or taken there."""
    if count < 1:
        raise ValueError("count must be at least 1")
    if style != "any" and style not in NAME_STYLES:
        raise ValueError(f"unknown style: {style}")
    names = []
    seen = set()
    tries = 0
    while len(names) < count and tries < count * 40:
        tries += 1
        key = style if style != "any" else secrets.choice(list(NAME_STYLES))
        candidate = _name_in_style(key)
        if candidate not in seen:
            seen.add(candidate)
            names.append(candidate)
    return names


def generate_pair(style="any", **password_options):
    """The set for a new account in one call: one fresh name plus
    one strong password to go with it. You're all set."""
    name = generate_names(style=style, count=1)[0]
    password = generate_password(**password_options)
    report = password_report(
        length=password_options.get("length", DEFAULT_LENGTH),
        upper=password_options.get("upper", True),
        lower=password_options.get("lower", True),
        digits=password_options.get("digits", True),
        symbols=password_options.get("symbols", True),
        exclude_ambiguous=password_options.get("exclude_ambiguous", False))
    return {"name": name, "password": password,
            "entropy_bits": report["entropy_bits"]}
