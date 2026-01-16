import sys
import os

# Add the project root to sys.path
sys.path.append(os.getcwd())

try:
    print("Importing backend.auth.auth...")
    from backend.auth import auth
    
    print("Checking CryptContext schemes...")
    schemes = auth.pwd_context.schemes()
    print(f"Schemes: {schemes}")
    
    if "bcrypt" in schemes:
        print("FAIL: bcrypt is still in schemes!")
        sys.exit(1)
        
    if "pbkdf2_sha256" not in schemes:
        print("FAIL: pbkdf2_sha256 is not in schemes!")
        sys.exit(1)

    print("Testing password hash...")
    pw_hash = auth.pwd_context.hash("testpassword")
    print(f"Hash: {pw_hash}")
    
    if not pw_hash.startswith("$pbkdf2-sha256$"):
        print("FAIL: Hash does not start with $pbkdf2-sha256$")
        sys.exit(1)
        
    print("Testing password verify...")
    if not auth.verify_password("testpassword", pw_hash):
        print("FAIL: Password verification failed!")
        sys.exit(1)
        
    print("Importing backend.main...")
    from backend import main
    print("backend.main imported successfully.")
    
    print("SUCCESS: Verification passed.")

except Exception as e:
    print(f"ERROR: {e}")
    sys.exit(1)
