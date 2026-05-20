# 1. List: Ordered, mutable sequence for browsers
browsers = ["chromium", "firefox", "webkit"]
browsers.append("edge")

# 2. Tuple: Immutable sequence for fixed environment credentials
admin_credentials = ("admin_user", "SecurePass123!")

# 3. Set: Unordered collection of unique items to filter duplicate test cases
raw_test_cases = ["TC01", "TC02", "TC01", "TC03", "TC02"]
unique_test_cases = set(raw_test_cases)

# 4. Dictionary: Key-value pairs for environment configs and API response objects
env_config = {
    "staging": {"url": "https://example.com", "timeout": 5000},
    "prod": {"url": "https://example.com", "timeout": 30000}
}

api_response = {
    "status_code": 200,
    "body": {"id": 101, "token": "ABC789XYZ"},
    "headers": {"Content-Type": "application/json"}
}
