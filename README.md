# Voting System using Block-Chain

This is a Django-based web application that demonstrates a simple voting platform built on a blockchain. Users can authenticate (OTP), vote for parties, and an admin can manage the system and mine vote blocks.

This README focuses on getting the project running on Windows (PowerShell) and how to configure email sending for OTPs.

## Quick start (Windows + PowerShell)

1. Open PowerShell and change to the project root (the folder that contains `manage.py`):

   ```powershell
   cd "C:\Users\<your-user>\OneDrive\Desktop\voting-system 1\voting-system"
   ```

2. (Recommended) Activate the virtual environment that lives in the repository (if present):

   ```powershell
   & "..\venv\Scripts\Activate.ps1"
   ```

   If activation fails due to execution policy, run PowerShell as Administrator and allow RemoteSigned for the current user once:

   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

3. Install dependencies (if you haven't already):

   ```powershell
   & "..\venv\Scripts\python.exe" -m pip install -r "..\requirements.txt"
   ```

4. Run database migrations:

   ```powershell
   & "..\venv\Scripts\python.exe" manage.py makemigrations
   & "..\venv\Scripts\python.exe" manage.py migrate
   ```

5. Create a Django superuser (for admin access):

   ```powershell
   & "..\venv\Scripts\python.exe" manage.py createsuperuser
   ```

6. Configure email for OTPs (recommended for real testing)

   This project reads email settings from environment variables. You can use Gmail with an App Password (recommended) or any SMTP provider.

   - Create a Gmail App Password (if using Gmail): enable 2-Step Verification in your Google account, then create an App Password for Mail and copy the 16-character password (remove spaces).

   - Set the environment variables for the session (immediate):

     ```powershell
     $env:EMAIL_ADDRESS = "your@gmail.com"
     $env:EMAIL_PASSWORD = "your_16_char_app_password"
     ```

   - To persist these values for future sessions (Windows):

     ```powershell
     setx EMAIL_ADDRESS "your@gmail.com"
     setx EMAIL_PASSWORD "your_16_char_app_password"
     ```

   The project `Election/settings.py` uses these environment variables to configure SMTP with Gmail (SSL on port 465). If you prefer TLS on 587, change the settings accordingly.

7. Start the dev server:

   ```powershell
   & "..\venv\Scripts\python.exe" manage.py runserver
   ```

   Open the app at http://127.0.0.1:8000/ and the admin at http://127.0.0.1:8000/admin/.

## Development shortcuts and tests

- Quick SMTP test from the project folder (replace recipient@example.com):

  ```powershell
  & "..\venv\Scripts\python.exe" manage.py shell -c "import os; from django.core.mail import send_mail; print(send_mail('Test','Body', os.environ['EMAIL_ADDRESS'], ['recipient@example.com'], fail_silently=False))"
  ```

- If you get SMTP authentication errors with Gmail (`5.7.8 BadCredentials`), verify that:
  - You enabled 2-step verification and created an App Password, and used the 16-char app password (no spaces).
  - The `EMAIL_ADDRESS` env var matches the Google account address used to create the App Password.
  - If Gmail blocks the sign-in, try https://accounts.google.com/DisplayUnlockCaptcha and re-run the test.

## Admin UX notes

- The project provides a role-selection landing page (`main_home`) to enter as Voter or Admin.
- If your browser seems to bypass the admin login (opening `/admin/` directly), clear cookies or open an Incognito window — lingering session cookies can keep you logged in during development.
- To force logout for all users, run:

  ```powershell
  & "..\venv\Scripts\python.exe" manage.py shell -c "from django.contrib.sessions.models import Session; Session.objects.all().delete(); print('Sessions deleted')"
  ```

## Troubleshooting

- "ModuleNotFoundError: No module named 'Crypto'": install `pycryptodome` in the venv.
- If PowerShell complains about unexpected tokens when running commands with spaces, use the call operator `&` and quote paths, e.g.: `& "..\venv\Scripts\python.exe" manage.py runserver`.
- If you see Django system check warnings about `DEFAULT_AUTO_FIELD`, it's informational for model primary keys and not blocking in development.

## Project structure (important files)

- `manage.py` — Django management script
- `Election/settings.py` — project settings (email config uses env vars)
- `home/` — main app with views, templates, static files, and models
- `home/templates/` — HTML templates (main_home, home, admin_home, etc.)
- `home/static/` — CSS and JS used by the UI

## Next steps / Suggestions

- Move email credentials out of source and into environment variables or a secrets manager for production.
- Set `DEBUG = False` and configure `ALLOWED_HOSTS` and HTTPS-related settings before deploying.
- Consider using a transactional email provider (SendGrid, Mailgun, SES) for higher deliverability in production.

If you want, I can also commit and push these README changes for you or further adapt the README with screenshots and examples — tell me what you'd like next.



