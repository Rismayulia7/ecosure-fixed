# ECOSURE Portal — Security Fix Package

This package contains `app.py` patched to address the three prioritised findings
from the ISAS Final Assurance Report, plus supporting evidence.

## What changed (summary)

| Finding | Fix |
|---|---|
| TS-01 — Hardcoded HR password (`admin123` in source) | Password moved to `.streamlit/secrets.toml` as a salted PBKDF2 hash (`HR_ADMIN_PASSWORD_HASH`); login now hash-compares instead of plaintext-compares; added a 5-attempt session lockout. |
| TS-04 — Stored XSS via unvalidated `email` field | Added server-side email format validation at registration (`is_valid_email`); HTML-escaped all user-supplied values at both render sites (`html.escape`) as defence in depth. |
| TS-03 — Weak password hashing (unsalted SHA-256) | Replaced with salted PBKDF2-HMAC-SHA256, 210,000 iterations, using only the Python standard library. Backward-compatible with existing accounts' legacy hashes. |
| Bonus: CV upload size not enforced | Added a real server-side 10MB check matching the UI's existing claim. |
| Bonus: "Reset Data" had no confirmation | Added a Yes/Cancel confirmation step before the irreversible delete. |

## Setup required before running

1. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.
2. Run `python generate_hr_password_hash.py`, choose a new HR password, and
   paste the generated `HR_ADMIN_PASSWORD_HASH` line into `.streamlit/secrets.toml`.
3. Fill in your real `GEMINI_API_KEY`, `EMAIL_USER`, and `EMAIL_PASS` in the
   same file (same as before this fix).
4. **Important:** the previous HR password (`admin123`) no longer works. Share
   the new password only with authorised HR staff through a secure channel.
5. Install dependencies and run as usual:
   ```
   pip install -r requirements.txt
   streamlit run app.py
   ```

## Retesting checklist (for your own live screenshots)

To complete Task 5 with live, dynamic evidence (this sandboxed assessment
environment could not run Streamlit directly — see report Section 12 notes):

1. Try logging into the HR dashboard with the old password `admin123` → should
   now fail with "Invalid password".
2. Try registering a new applicant account with the email
   `<img src=x onerror=alert('XSS')>` → registration should be rejected with
   "Please enter a valid email address" before it ever reaches the database.
3. Log in as an existing applicant and confirm the "Welcome back" banner still
   displays a normal email correctly (no regression).
4. Confirm two accounts registered with the *same* password now have
   different-looking stored hash values if you inspect `ecosure.db` directly
   (proves salting).

See `EVIDENCE_verify_fixes_output.txt` for the executed proof already captured
for the parts of this fix that do not require the Streamlit UI itself.
