CODEALPHA TASK 2 - SOCIAL MEDIA PLATFORM

REQUIREMENTS
- Python 3.10 or newer
- VS Code
- Internet connection for installing Django

RUN IN VS CODE (Windows)
1. Extract this ZIP file.
2. Open the extracted folder "codealpha_social_media" in VS Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:
   py -m venv venv
5. Activate it:
   PowerShell: .\venv\Scripts\Activate.ps1
   If PowerShell blocks activation, run:
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   then activate again.
   Command Prompt: venv\Scripts\activate
6. Install Django:
   py -m pip install -r requirements.txt
7. Create database tables:
   py manage.py makemigrations network
   py manage.py migrate
8. Start the website:
   py manage.py runserver
9. Open this address in your browser:
   http://127.0.0.1:8000/

TEST THE FEATURES
- Click Sign up and create two different accounts.
- Log in, publish posts, like posts and add comments.
- Open the other account's profile and follow/unfollow it.
- Edit your profile bio and optional profile photo URL.
- Delete your own posts.

OPTIONAL ADMIN
Create an admin account:
   py manage.py createsuperuser
Open:
   http://127.0.0.1:8000/admin/

NOTES
- SQLite database file is created automatically as db.sqlite3 after migration.
- This is a local learning project. DEBUG is enabled and the secret key is for development only.
- Use Ctrl+C in the terminal to stop the development server.
