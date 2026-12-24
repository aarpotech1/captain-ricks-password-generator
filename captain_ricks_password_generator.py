"""CAPTAIN RICK'S AUTONOMOUS PASSWORD GENERATOR — an AARPOTECH
program, named and built at Captain Rick's word (2026-12-23).
Free password generator for all — guaranteed.

WHY IT EXISTS, in the Captain's purpose: there are people who
need help with passwords. This program is for them — so a person
can have a password of their own, and a name of their own, made
with the cryptographic technology AARPOTECH provides, without
sitting all day trying to invent one. Simple words, big buttons,
no jargon walls. FREE, for everybody, with no limit on how many
passwords or names a person makes.

WHAT IT MAKES
  * PASSWORDS — up to 8 characters long (the Captain's rule), the
    full set in the mix: symbols, numbers, and letters together,
    drawn with Python's `secrets` module — the operating system's
    own cryptographic randomness. No patterns, no seeded dice.
  * NAMES — fresh gamer names and usernames in four styles,
    several candidates per tap, so a person picks one they like.
    Candidates only: whether a name is free on a given game or
    service is that service's to say. This program never checks
    and never promises it.
  * THE PAIR — one tap makes the set for a new account: a fresh
    name plus a strong password to go with it.

THE SECURITY LAW, ABSOLUTE: this program STORES NOTHING, SENDS
NOTHING, LOGS NOTHING. A password or name it makes lives only on
your screen until you copy it away. The panel server below binds
to this machine only (127.0.0.1), serves the panel, answers the
update button, and keeps no log of anything — its request logger
is switched off on purpose. Kept passwords live in Muse's Secure
Vault; this program MAKES them, it does not keep them.

Run it:
  python3 captain_ricks_password_generator.py            panel
  python3 captain_ricks_password_generator.py --password [--length 8] [--count 5]
  python3 captain_ricks_password_generator.py --names [--style star] [--count 6]
  python3 captain_ricks_password_generator.py --pair
  python3 captain_ricks_password_generator.py --apply-updates
  python3 captain_ricks_password_generator.py --self-test
"""

import argparse
import hashlib
import json
import sys
import zipfile
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import password_forge as forge

HERE = Path(__file__).resolve().parent
PANEL = "password-generator-panel.html"
PORT = 8741
PROGRAM = "captain-ricks-password-generator"
VERSION = "1.0"


# ------------------------------------------------------------------
# Update packages — the house system. Packages live on the shelf in
# updates/; each carries a manifest with a SHA-256 for every file.
# A package is verified whole before one byte of it lands; a
# tampered package is refused whole. Applying an update writes
# program files only — never anything this program generated.
# ------------------------------------------------------------------

def apply_update_packages(shelf=None):
    shelf = Path(shelf) if shelf else HERE / "updates"
    applied_dir = shelf / "applied"
    results = []
    if not shelf.is_dir():
        return results
    for package in sorted(shelf.glob("*.zip")):
        try:
            with zipfile.ZipFile(package) as zf:
                manifest = json.loads(zf.read("update-manifest.json"))
                if manifest.get("program") != PROGRAM:
                    results.append((package.name, "REFUSED — not for this program"))
                    continue
                bad = []
                for rel, want in manifest["files"].items():
                    if rel.startswith("/") or ".." in Path(rel).parts:
                        bad.append(rel)
                        continue
                    try:
                        data = zf.read(rel)
                    except KeyError:
                        bad.append(rel)
                        continue
                    if hashlib.sha256(data).hexdigest() != want:
                        bad.append(rel)
                if bad:
                    results.append((package.name,
                                    f"REFUSED — checksum failed: {', '.join(bad)}"))
                    continue
                for rel in manifest["files"]:
                    target = HERE / rel
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(zf.read(rel))
            applied_dir.mkdir(exist_ok=True)
            package.rename(applied_dir / package.name)
            note = shelf / "APPLIED.txt"
            with note.open("a", encoding="utf-8") as fh:
                fh.write(f"{manifest.get('version', '?')} applied from {package.name}\n")
            results.append((package.name,
                            f"APPLIED — version {manifest.get('version', '?')}"))
        except Exception as exc:  # a broken package is refused, never half-applied
            results.append((package.name, f"REFUSED — {exc}"))
    return results


# ------------------------------------------------------------------
# Panel server — this machine only, and silent: the request logger
# is off because this program logs nothing, ever.
# ------------------------------------------------------------------

class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, *args):  # no logs. That is the law.
        pass

    def do_POST(self):
        if self.path == "/api/apply-updates":
            results = apply_update_packages()
            body = json.dumps({"results": results}).encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        else:
            self.send_response(404)
            self.end_headers()


def serve():
    handler = lambda *a, **kw: QuietHandler(*a, directory=str(HERE), **kw)
    with ThreadingHTTPServer(("127.0.0.1", PORT), handler) as httpd:
        print(f"Captain Rick's Autonomous Password Generator — panel on this machine only:")
        print(f"  http://127.0.0.1:{PORT}/{PANEL}")
        print("Nothing you make is saved, sent, or logged. Close the window when you're done.")
        httpd.serve_forever()


# ------------------------------------------------------------------
# Self-test — the program checks its own work and says so in counts.
# ------------------------------------------------------------------

def self_test():
    checks = []

    def check(label, ok):
        checks.append((label, bool(ok)))

    pw = forge.generate_password()
    check("default password is 8 characters", len(pw) == 8)
    check("default password carries letters, numbers, and symbols",
          any(c.islower() for c in pw) and any(c.isupper() for c in pw)
          and any(c.isdigit() for c in pw)
          and any(c in forge.SYMBOLS for c in pw))
    check("digits-only switch honored",
          forge.generate_password(symbols=False, upper=False, lower=False).isdigit())
    check("no-symbols switch honored",
          all(c not in forge.SYMBOLS
              for c in forge.generate_passwords(50, symbols=False)))
    check("look-alike switch honored",
          all(c not in forge.AMBIGUOUS
              for c in forge.generate_passwords(50, exclude_ambiguous=True)))
    check("lengths honored 1..8",
          all(len(forge.generate_password(length=n)) == n for n in range(1, 9)))
    try:
        forge.generate_password(length=9)
        check("9 characters refused (the Captain's cap)", False)
    except ValueError:
        check("9 characters refused (the Captain's cap)", True)
    rep = forge.password_report()
    check("entropy math: 8 chars from the full 88-char pool ≈ 51.7 bits",
          rep["pool_size"] == 88 and abs(rep["entropy_bits"] - 51.68) < 0.1)
    batch = forge.generate_passwords(25)
    check("batch of 25 made, all 8 long, all different",
          len(batch) == 25 and len(set(batch)) == 25
          and all(len(p) == 8 for p in batch))
    names = forge.generate_names("any", 6)
    check("6 name candidates, all different",
          len(names) == 6 and len(set(names)) == 6)
    for style in forge.NAME_STYLES:
        got = forge.generate_names(style, 4)
        check(f"style '{style}' makes 4 names", len(got) == 4)
    pair = forge.generate_pair()
    check("paired set: a name and an 8-character password",
          bool(pair["name"]) and len(pair["password"]) == 8)
    failed = [label for label, ok in checks if not ok]
    for label, ok in checks:
        print(f"  {'PASS' if ok else 'FAIL'}  {label}")
    print(f"SELF-TEST: {len(checks) - len(failed)}/{len(checks)} passed")
    return 1 if failed else 0


def main(argv=None):
    ap = argparse.ArgumentParser(
        prog="captain-ricks-password-generator",
        description="Captain Rick's Autonomous Password Generator — "
                    "free password generator for all — guaranteed.")
    ap.add_argument("--password", action="store_true", help="make password(s)")
    ap.add_argument("--names", action="store_true", help="make name candidates")
    ap.add_argument("--pair", action="store_true", help="make a name + password set")
    ap.add_argument("--length", type=int, default=forge.DEFAULT_LENGTH,
                    help=f"password length, 1 to {forge.MAX_LENGTH} (default 8)")
    ap.add_argument("--count", type=int, default=1,
                    help="how many to make (names default to 6)")
    ap.add_argument("--style", default="any",
                    choices=["any", *forge.NAME_STYLES],
                    help="name style (default: any)")
    ap.add_argument("--no-symbols", action="store_true")
    ap.add_argument("--no-upper", action="store_true")
    ap.add_argument("--no-lower", action="store_true")
    ap.add_argument("--no-digits", action="store_true")
    ap.add_argument("--no-lookalikes", action="store_true",
                    help="leave out look-alike characters (O/0, l/1)")
    ap.add_argument("--apply-updates", action="store_true",
                    help="apply update packages from the updates/ shelf")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args(argv)

    opts = dict(length=args.length, upper=not args.no_upper,
                lower=not args.no_lower, digits=not args.no_digits,
                symbols=not args.no_symbols,
                exclude_ambiguous=args.no_lookalikes)
    try:
        if args.self_test:
            return self_test()
        if args.apply_updates:
            results = apply_update_packages()
            if not results:
                print("No update packages on the shelf.")
            for name, what in results:
                print(f"  {name}: {what}")
            return 0
        if args.password:
            for pw in forge.generate_passwords(args.count, **opts):
                print(pw)
            return 0
        if args.names:
            count = args.count if args.count != 1 else 6
            for name in forge.generate_names(args.style, count):
                print(name)
            return 0
        if args.pair:
            pair = forge.generate_pair(args.style, **opts)
            print(f"Name:     {pair['name']}")
            print(f"Password: {pair['password']}  (about {pair['entropy_bits']:.0f} bits)")
            return 0
    except ValueError as exc:
        print(f"Can't do that: {exc}", file=sys.stderr)
        return 2
    serve()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
