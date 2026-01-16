import re

def validate_indian_registration_number(reg_number: str) -> bool:
    """
    Validates Indian Vehicle Registration Number.
    Formats accepted: 
    - Standard: TN37AB1234 (State 2, District 2, Series 0-3, Number 4)
    - Bharat Series: 22BH1234AA (Year 2, BH, Number 4, Series 2) - Approximation
    
    This function returns True if valid, False otherwise.
    """
    if not reg_number:
        return False
        
    # Normalize: Uppercase and remove spaces
    reg_number = reg_number.upper().replace(" ", "")
    
    # Standard Pattern: 
    # ^[A-Z]{2} : State Code (e.g., TN, KA, DL)
    # [0-9]{2}  : District Code (e.g., 01, 37)
    # [A-Z]{0,3}: Series (e.g., A, AB, ABC - optional)
    # [0-9]{4}$ : Unique Number (e.g., 1234)
    standard_pattern = r"^[A-Z]{2}[0-9]{2}[A-Z]{0,3}[0-9]{4}$"
    
    # Bharat Series Pattern (Simplified):
    # ^[0-9]{2} : Year (e.g., 22)
    # BH        : Bharat Series
    # [0-9]{4}  : Number
    # [A-Z]{1,2}$: Series
    bh_pattern = r"^[0-9]{2}BH[0-9]{4}[A-Z]{1,2}$"

    if re.match(standard_pattern, reg_number) or re.match(bh_pattern, reg_number):
        return True
    
    return False

def sanitize_input(input_str: str) -> str:
    """
    Basic sanitization to remove potential harmful characters.
    """
    if not input_str:
        return ""
    # Allow alphanumeric, spaces, hyphens
    return re.sub(r'[^a-zA-Z0-9\s-]', '', input_str).strip()
