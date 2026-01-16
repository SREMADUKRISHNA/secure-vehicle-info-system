import argparse
import sys
import os
import requests
import json
import datetime

# Add project root to sys.path to allow imports
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
sys.path.insert(0, project_root)

try:
    from backend.utils.validators import validate_indian_registration_number
except ImportError:
    # Fallback if import fails (though it shouldn't with correct path)
    import re
    def validate_indian_registration_number(reg_number):
        standard_pattern = r"^[A-Z]{2}[0-9]{2}[A-Z]{0,3}[0-9]{4}$"
        bh_pattern = r"^[0-9]{2}BH[0-9]{4}[A-Z]{1,2}$"
        reg_number = reg_number.upper().replace(" ", "")
        return bool(re.match(standard_pattern, reg_number) or re.match(bh_pattern, reg_number))

AUDIT_LOG_PATH = os.path.join(project_root, "logs", "audit", "audit.log")

def log_audit(action, resource, status, metadata=None):
    """
    Logs CLI actions to the central audit log.
    """
    log_entry = {
        "timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "officer_id": "CLI_USER",
        "action": action,
        "resource": resource,
        "status": status,
        "metadata": metadata or {}
    }
    
    try:
        os.makedirs(os.path.dirname(AUDIT_LOG_PATH), exist_ok=True)
        with open(AUDIT_LOG_PATH, "a") as f:
            f.write(json.dumps(log_entry) + "\n")
    except Exception as e:
        print(f"Warning: Failed to write to audit log: {e}", file=sys.stderr)

def main():
    parser = argparse.ArgumentParser(description="Secure Vehicle Information Retrieval System CLI")
    parser.add_argument("vehicle_number", help="Indian Vehicle Registration Number (e.g., TN37AB1234)")
    args = parser.parse_args()

    reg_number = args.vehicle_number.upper().replace(" ", "")

    # 1. Validate Format
    if not validate_indian_registration_number(reg_number):
        print("Error: Invalid vehicle number format.")
        print("Expected format: XX00XX0000 (e.g., TN37AB1234)")
        log_audit("VEHICLE_SEARCH", reg_number, "INVALID_FORMAT")
        sys.exit(1)

    # 2. Call Backend
    api_url = f"http://127.0.0.1:8000/vehicle/{reg_number}"
    
    try:
        log_audit("VEHICLE_SEARCH", reg_number, "ATTEMPT")
        response = requests.get(api_url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            
            # 3. Display Output
            print("\n" + "="*40)
            print(" VEHICLE INFORMATION REPORT")
            print("="*40)
            print(f" {'Vehicle Number':<20} : {data.get('registration_number')}")
            print(f" {'Vehicle Type':<20} : {data.get('vehicle_type')}")
            print(f" {'Registration Status':<20} : {data.get('registration_status')}")
            print(f" {'RTO':<20} : {data.get('rto_name')}")
            print(f" {'Registration Year':<20} : {data.get('registration_year')}")
            print(f" {'Owner Name':<20} : {data.get('masked_owner_name')}")
            print("="*40 + "\n")
            
            log_audit("VEHICLE_SEARCH", reg_number, "SUCCESS", {"rto": data.get("rto_name")})
            
        elif response.status_code == 404:
            print(f"\nError: Vehicle '{reg_number}' not found in the registry.\n")
            log_audit("VEHICLE_SEARCH", reg_number, "NOT_FOUND")
            sys.exit(1)
        else:
            print(f"\nError: Server returned status {response.status_code}")
            log_audit("VEHICLE_SEARCH", reg_number, "SERVER_ERROR", {"status_code": response.status_code})
            sys.exit(1)

    except requests.exceptions.ConnectionError:
        print("\nError: Connection failed. Ensure the local backend server is running.")
        print("Hint: Run 'uvicorn backend.main:app --reload' in a separate terminal.")
        log_audit("VEHICLE_SEARCH", reg_number, "CONNECTION_ERROR")
        sys.exit(1)
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        log_audit("VEHICLE_SEARCH", reg_number, "ERROR", {"error": str(e)})
        sys.exit(1)

if __name__ == "__main__":
    main()