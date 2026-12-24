THE UPDATE SHELF — Captain Rick's Autonomous Password Generator

House update packages live here. A package is a .zip named like
update-1.1.zip holding:
  * update-manifest.json — {"program": "captain-ricks-password-generator",
    "version": "1.1", "files": {"path/in/program": "sha256-of-file", ...}}
  * the files themselves, at those paths.

Apply with:  python3 captain_ricks_password_generator.py --apply-updates
or the UPDATES button in the panel. Each package is verified
whole — program name and every file's SHA-256 — before anything
lands; a tampered package is refused whole. Applied packages
move to updates/applied/ and the version is noted in
updates/APPLIED.txt (program state only — never anything the
program generated; it generates nothing it keeps).

Updates come from the house only (AARPOTECH on GitHub) and are
free, like the program.
