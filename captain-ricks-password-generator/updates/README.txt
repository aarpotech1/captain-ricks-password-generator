CAPTAIN RICK'S AUTONOMOUS PASSWORD GENERATOR
by AARPOTECH (est. 2002), Lansing, Michigan

Password generator for all — guaranteed.
PRICE: $1. One dollar — and no limit: make all the passwords
and names you need.

=================================================================
WHY THIS PROGRAM EXISTS
=================================================================
Some folks need a hand with passwords. That's who this is for:
a person who needs help can have a password of their own — and a
name of their own — made with the cryptographic technology
AARPOTECH provides, without sitting all day trying to invent
one. Simple words, big buttons, no jargon walls. One dollar,
for everybody. That's the whole idea.

=================================================================
WHAT IT MAKES
=================================================================
PASSWORDS — up to 8 characters long (the Captain's rule), the
full set in the mix: symbols, numbers, and letters together.
Every pick is drawn with cryptographic technology — Python's
`secrets` module in the program's heart, the Web Crypto source
(crypto.getRandomValues) in the panel. No patterns, no
predictable dice.

The strength meter tells the truth: 8 characters from the full
88-character set measure about 51.7 bits. The meter shows what
your settings measure, plain, every time.

NAMES — fresh gamer names and usernames in four styles
(Star Captain, Shadow, Road & Wild, Friendly), six candidates
per tap so you can pick one you like. For your video games, or
to secure your finances — generate your new name and you're all
set. Straight talk: the names are fresh ideas made on the spot.
Whether a name is still free on a given game or service is that
service's to say. This program never checks, and never promises.

NAME + PASSWORD — one tap makes the set for a new account:
a fresh name and a strong password to go with it.

=================================================================
THE SECURITY LAW — STORES NOTHING, SENDS NOTHING, LOGS NOTHING
=================================================================
A password or name this program makes exists only on your
screen until you copy it away yourself. The program keeps no
file of them, sends them nowhere, and logs nothing — its own
panel server (this machine only, 127.0.0.1) has its request
logger switched off on purpose.

Honest words about "encrypted": your passwords are GENERATED
with cryptographic technology. The program stores nothing, so
there is nothing of yours here to encrypt at rest. When you
want a password KEPT safe, that is Muse's Secure Vault's job.
This program makes them; it does not keep them.

=================================================================
HOW TO RUN IT
=================================================================
You need Python 3 (free). Then:

  python3 captain_ricks_password_generator.py
      Opens the panel on this machine only:
      http://127.0.0.1:8741/password-generator-panel.html

  python3 captain_ricks_password_generator.py --password --count 5
  python3 captain_ricks_password_generator.py --names --style star
  python3 captain_ricks_password_generator.py --pair
  python3 captain_ricks_password_generator.py --apply-updates
  python3 captain_ricks_password_generator.py --self-test

Or just open password-generator-panel.html in any browser —
the panel makes passwords and names right there, the same
secure way.

=================================================================
UPDATES
=================================================================
This program takes update packages from the house (AARPOTECH
on GitHub) through the updates/ shelf: each package carries a
SHA-256 fingerprint for every file, is verified whole before
anything lands, and a tampered package is refused whole.
Updates are free.

=================================================================
FILES IN THIS PACKAGE
=================================================================
  captain_ricks_password_generator.py  the program (panel server,
                                       updates, self-test)
  password_forge.py                    the heart: passwords + names
  password-generator-panel.html        the face: big buttons, plain words
  captain-rick-pointing.jpg            the Captain's picture
  updates/                             the update-package shelf
  README.txt                           this file
  INSTALLER.txt                        how the package installs
  BUILD-NOTES.txt                      how she was built + what was studied
  LICENSE.txt                          the AARPOTECH license

Captain Rick's Autonomous Password Generator, by AARPOTECH.
Password generator for all — guaranteed.

A free cookie rides in every package from this house — the Captain's gift, an open invitation. It is offered, never forced: ACCEPT ALL COOKIES takes it, REJECT ALL COOKIES leaves it. See COOKIE-CONSENT.txt.

----------------------------------------------------------------
FINE PRINT
----------------------------------------------------------------
        ******************************************
        *      AARPOTECH · SEAL OF INTEGRITY      *
        ******************************************
        True words in the papers. Honest counts
        on the bench. Nothing forced on anybody.

Everything we sell is a program that we package.

FCC NOTICE — RECEIVE-ONLY SOFTWARE. This program is software only. It contains no radio transmitter and no radio receiver, it emits no radio-frequency energy, and it is not a radio frequency device under 47 CFR 2.801 or 47 CFR Part 15; no FCC equipment authorization is required for this software, none is held for it, and AARPOTECH claims no FCC certification, approval, or endorsement for it. The program reads data published for the public (such as USGS and NASA feeds) and plays, by link, the streams that licensed stations publish for the public, over your own device's internet connection; the stations — not this program — hold the FCC licenses for their transmissions. Any radio hardware you use with this program (your telephone, or a receiver or antenna you supply) is the equipment of its own manufacturer, which is responsible for that hardware's compliance with Part 15 of the FCC Rules; the maker of this software is not the manufacturer of your hardware. Operation of any radio frequency device is subject to the condition that it must not cause harmful interference (47 CFR 15.5). This software is not designed or marketed to receive cellular telephone frequencies, and it must not be used to intercept private communications (47 CFR 15.9 and 15.121; 18 U.S.C. 2511; 47 U.S.C. 605).


THE CAPTAIN'S COMPILED NOTES
----------------------------
The Captain's own notes for this build — compiled and edited
from the note papers in this folder — stand in COMPILED-NOTES.txt,
distributed with her papers under the house Notes Law
(December 23, 2026).

=====================================================================
TESTERS WANTED — CAPTAIN RICK'S PASSWORD GENERATOR
=====================================================================
The Captain is asking for testers, and for design help, to bring
her up to par.

What to test: passwords at every setting; the honest strength reading; and that nothing you make is stored, sent, or logged.

How to report: open an Issue on her GitHub repo and say what you
pressed, what happened, and your device and browser. Design help
is welcome by the same road.

THE CAPTAIN'S PROMISE: testers and design helpers whose work lands
in the build will be mentioned in the final build for their
attributes — your name in her credits, for what you gave.

