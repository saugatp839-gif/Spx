# Central Firebase Realtime Database storage for REXXGLORY.
# Firebase configuration is kept here so Railway variables are not required.
import json
import threading
import firebase_admin
from firebase_admin import credentials, db

# ---------------------------------------------------------------------------
# FIREBASE CONFIGURATION
# ---------------------------------------------------------------------------

# Realtime Database URL supplied by the project owner.
DATABASE_URL = "https://tempmail-57378-default-rtdb.firebaseio.com"

# Paste the COMPLETE Firebase Admin SDK service-account JSON between the
# triple quotes below. Keep the JSON exactly as downloaded from Firebase.
#
# Example format (replace with your real downloaded JSON):
# SERVICE_ACCOUNT_JSON = r'''{
#   "type": "service_account",
#   "project_id": "your-project-id",
#   "private_key_id": "...",
#   "private_key": "-----BEGIN PRIVATE KEY-----\\n...\\n-----END PRIVATE KEY-----\\n",
#   "client_email": "...",
#   "client_id": "...",
#   "token_uri": "https://oauth2.googleapis.com/token"
# }'''
#
# Do NOT paste the Firebase Web API key here. This must be the private
# service-account JSON from Firebase Console > Project settings >
# Service accounts > Generate new private key.
SERVICE_ACCOUNT_JSON = "{
  "type": "service_account",
  "project_id": "tempmail-57378",
  "private_key_id": "cf38d964b66ad2be3e3cbfe0fdf2bec1ee72f88a",
  "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvAIBADANBgkqhkiG9w0BAQEFAASCBKYwggSiAgEAAoIBAQDZW97ZLBNHLBwJ\n19QzyjxFEnI7aH0B3yLqcjVi1l1LYb+O2gI6YB1fCwa0PPmOArxkPP/hqTBIHK/Z\nFBTsYRstkKr7IkdFaTvgnUFN7IQWbJaB8lUY8NPTNXU76SFmxQ/eYCG3EyoLTJr5\nRBG/QVyNkX3l1ZIXamf7xxpHykufOgAdr6thbf653kt3YSyLZ24QNk7qIrsDngqk\nczUoGlpYrIfa5rDF2x98J3GzO4OW4FETN6gbDzmJ/6ofMMA0IvDcpNPI0+oR6+JL\n/3HmzPI8cO1VaLWj7dJaG9RqfYYsBaJAvj2CWy0/4OzhKPPWnHCjr1SJkmR956Ao\nimSglOpxAgMBAAECggEAAUxmsuZsAQ9W5YooBt0s6f63tvojUQkLtNnUzs/YA9TE\nJ67Ot5mOY1x2AEqi9QG4LWMd5jO0CaI+PK49h8H2vxlvpAtq4JPF20wlMTl5+oZQ\nidswPfNmWIsntaFpZStFMn9hhC31oNam0FljP8C8tE3Lsj1J36DvmRXx5r7jH8Le\nnYK2QmbrmYbzd735z7WqVBAtl5k/g5Wj34oUV1ncwPjzE0cgdDlyxCTgPOw+kthK\nLnpO5FQvCcqlAaWR5NK1k3M1yOLLcRwk7zgUvgX3l9EzOvlCu5t+wyLSA3Q9zqWA\nMtwU0Vvi+Tjw5X3GK450vEkUOjBQd6cTv20qkj+4pwKBgQD6hXpRc+HlzRmwg1qj\njkpiu6lANfb3BVksgYJEt3TAE3CxqGPkFPsLRX1OcRFvADaiQyqZWTjrs2J0fY2a\nLQfWPrqW+e9Of6Sht6M2OmEerTPDAA6xiZDMiGKFHZSPGWZA5ehRt6990K1Dmbao\nUi2CdvD9Q+5zLbpb+bB5PxKYYwKBgQDeHLw0QSDbfjn7mnqRCoiVzn+NDTSFAHT0\n58trF0HQptuu0J8XqMP3tW1nEXXvQhKdovBfGMF3YHdqaAtrFWyUdtI3g6SjewI8\nvtp1zU5TNcpgKob/8F1vVmkcHf1kWLcFkuM1uI4K6I4l4/FfPrYDmG46+r3/EQv7\nmSpZniFIGwKBgAorCL/tmCmfnX9QlYk16UcAnuoARrnX+bqYtxTa7V4ua9CKKSPE\nxju64k8gv7hlpdIIL95xhKHscf6QagLr+Pl1KlWeZ1wkSiZWMcWtsOtx1DwB8Ja8\nIqhqkLUecj0spr3Tlw5aCkFtCttHjeZfD4HQGg/thewe2wWIqOUC7lpJAoGAJl4+\nYKRzgZcPexgXXiC8sWwnen0yels22OuFpy0wUFPSlSMyqEqd95dem7RXdAos3xA7\nh6HmIbIHTtlER64+wHK6I57Y/OiN3WJ2qGzbv+IF4JDYGzQxX79EjvfbQs9UZmEW\nYLxNxTKhA4iZtINHu91EBWo1Ee+m60JtH2gChcsCgYBs69THbjNlmHIIDoQ37LtO\nfaTVnb9AMIEhwci73S0I56rDGU+IuwuG8e3qd40J9c1jqtjBCs9hAZf49HTejruw\n9Owq/ehJmOTRY88OxcAYOK9o4H8pfnql/vZ1t80CKwvAytjoV9fWbwqqR4Air+5O\nGA4wOytGyTeYMvOvJrEQ8w==\n-----END PRIVATE KEY-----\n",
  "client_email": "firebase-adminsdk-fbsvc@tempmail-57378.iam.gserviceaccount.com",
  "client_id": "111042300804897132696",
  "auth_uri": "https://accounts.google.com/o/oauth2/auth",
  "token_uri": "https://oauth2.googleapis.com/token",
  "auth_provider_x509_cert_url": "https://www.googleapis.com/oauth2/v1/certs",
  "client_x509_cert_url": "https://www.googleapis.com/robot/v1/metadata/x509/firebase-adminsdk-fbsvc%40tempmail-57378.iam.gserviceaccount.com",
  "universe_domain": "googleapis.com"
}"  

# Paste the complete service-account JSON here as a Python triple-quoted string.

# ---------------------------------------------------------------------------

_ROOT = None
_LOCK = threading.RLock()

def initialize():
    global _ROOT
    with _LOCK:
        if _ROOT is not None:
            return _ROOT

        database_url = DATABASE_URL.strip()
        if not database_url.startswith("https://") or (
            "firebaseio.com" not in database_url
            and "firebasedatabase.app" not in database_url
        ):
            raise RuntimeError("DATABASE_URL in firebase_store.py must be a valid Firebase Realtime Database URL")

        existing = firebase_admin._apps.get("[DEFAULT]")
        if existing:
            app = existing
            configured_url = app.options.get("databaseURL")
            if configured_url and configured_url.rstrip("/") != database_url.rstrip("/"):
                raise RuntimeError("Firebase Admin is already initialized with a different database URL")
        else:
            raw = SERVICE_ACCOUNT_JSON.strip()
            if not raw:
                raise RuntimeError(
                    "Firebase service account is missing. Open firebase_store.py and paste "
                    "the complete Firebase Admin service-account JSON into SERVICE_ACCOUNT_JSON."
                )
            try:
                info = json.loads(raw)
            except Exception as exc:
                raise RuntimeError(
                    "SERVICE_ACCOUNT_JSON in firebase_store.py is not valid JSON. "
                    "Paste the complete original service-account JSON."
                ) from exc
            try:
                cred = credentials.Certificate(info)
            except Exception as exc:
                raise RuntimeError(
                    "The JSON in SERVICE_ACCOUNT_JSON is not a valid Firebase service-account credential."
                ) from exc
            app = firebase_admin.initialize_app(cred, {"databaseURL": database_url})

        _ROOT = db.reference("/", app=app)
        return _ROOT

def _ref(path=""):
    initialize()
    clean = str(path or "").strip("/")
    return db.reference("/" + clean if clean else "/", app=firebase_admin.get_app())

def get(path, default=None):
    value = _ref(path).get()
    return default if value is None else value

def set(path, value):
    _ref(path).set(value)
    return value

def update(path, values):
    _ref(path).update(values)
    return True

def delete(path):
    _ref(path).delete()
    return True

def push(path, value):
    return _ref(path).push(value).key

def transaction(path, updater):
    return _ref(path).transaction(updater)

def increment(path, amount=1, minimum=None):
    def change(current):
        value = (current or 0) + amount
        return max(minimum, value) if minimum is not None else value
    return transaction(path, change)

def list_children(path):
    value = get(path, {})
    return value if isinstance(value, dict) else {}

def health_check():
    # A read confirms that credentials, URL and database rules permit access.
    _ref(".info/connected").get()
    return True
