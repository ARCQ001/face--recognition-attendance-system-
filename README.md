# face--recognition-attendance-system-

## Database setup

The app connects to a local MySQL database named `face_recogniser` as the `root` user. The MySQL password is not stored in the code; set it in the `DB_PASSWORD` environment variable before running the app.

**Windows (PowerShell):**
```powershell
$env:DB_PASSWORD="your_mysql_password"
python main.py
```

**Linux / macOS:**
```bash
export DB_PASSWORD="your_mysql_password"
python main.py
```
