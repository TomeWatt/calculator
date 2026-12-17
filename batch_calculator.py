"""Complete this function for the SCCM4910 coursework.

Place this file beside your existing lab calculator.py. The runner and
file handling are supplied; write your own processing logic and tests.
"""

from calculator import add, subtract, multiply, divide


def process_calculation(operation, a_text, b_text):
    """Return (status, result, error_code) for one calculation.
    
    Inputs are strings. Trim whitespace and use the four imported lab functions.
    Success: ("OK", numeric_result, "").
    The error_code is empty on success because there is no error to report.
    Error: ("ERROR", "", error_code).

    Check errors in order: UNKNOWN_OPERATION, INVALID_NUMBER, DIVISION_BY_ZERO.
    See the brief for the full contract. You may add small helper functions.
    """

    status = ""
    result = 0.0
    error_code = ""

    operation = operation.strip()
    if operation != "add" and operation != "subtract" and operation != "divide" and operation != "multiply":
        status = "ERROR"
        error_code = "UNKNOWN_OPERATON"
        return (status, "", error_code)

    try:
        num_a = float(a_text.strip())
        num_b = float(b_text.strip())
    except ValueError:
        status = "ERROR"
        error_code = "INVALID_NUMBER"
        return (status, "", error_code)
    else:
        status = "OK"

    if operation == "add":
        result = add(num_a, num_b)
    elif operation == "subtract":
        result = subtract(num_a, num_b)
    elif operation == "multiply":
        result = multiply(num_a, num_b)
    elif operation == "divide":
        if num_b == 0:
            status = "ERROR"
            error_code = "DIVISION_BY_ZERO"
            return (status, "", error_code)
        else:
            result = divide(num_a, num_b)

    status = "OK"
    return (status, result, error_code)
    raise NotImplementedError("Complete process_calculation for the coursework")
