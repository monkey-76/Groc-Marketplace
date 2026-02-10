import csv
from project import validate, identify_user
from buyer import Buyer
from seller import Seller

# 1. Test the Regex Validation
def test_validate():
    assert validate("123") == True
    assert validate("1") == True
    assert validate("abc") == False
    assert validate("12a") == False
    assert validate("") == False
    assert validate(" ") == False

# 2. Test User Identification Logic
def test_identify_user(tmp_path):
    # We create a temporary CSV file for testing so we don't mess with your real data
    test_csv = tmp_path / "identifier.csv"
    with open(test_csv, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["id", "name", "type", "number"])
        writer.writeheader()
        writer.writerow({"id": "1", "name": "ali", "type": "buyer", "number": "123"})
        writer.writerow({"id": "2", "name": "sara", "type": "seller", "number": "456"})


    # Let's assume we have ID 1 as buyer and 2
    result_buyer = identify_user(1,test_csv)#uses temporary file named the same folder
    result_seller = identify_user(2,test_csv)
    result_none = identify_user(999,test_csv) # An ID that doesn't exist

    assert isinstance(result_buyer, Buyer)
    assert isinstance(result_seller, Seller)
    assert result_none is None

# 3. Test edge cases for ID input
def test_validate_edge_cases():
    # Testing zeros or very long IDs
    assert validate("000") == True
    assert validate("999999999") == True
    assert validate("-1") == False # ID shouldn't be negative based on my regex
