import requests

url = "http://192.168.58.164:3000"
path = "/api/v1/method.call/getPasswordPolicy"

# Test 1: random token (should fail)
p1 = (
    '{"message":"{\\"msg\\":\\"method\\",'
    '\\"method\\":\\"getPasswordPolicy\\",'
    '\\"params\\":[{\\"token\\":{\\"$regex\\":'
    '\\"^ZZZZZ\\"}}]}"}'
)

# Test 2: match-all regex
p2 = (
    '{"message":"{\\"msg\\":\\"method\\",'
    '\\"method\\":\\"getPasswordPolicy\\",'
    '\\"params\\":[{\\"token\\":{\\"$regex\\":'
    '\\"^.+\\"}}]}"}'
)

r1 = requests.post(url + path,
    headers={"Content-Type": "application/json"},
    data=p1)
print("=== NO MATCH ===")
print(r1.status_code)
print(r1.text[:500])

r2 = requests.post(url + path,
    headers={"Content-Type": "application/json"},
    data=p2)
print("\n=== MATCH ALL ===")
print(r2.status_code)
print(r2.text[:500])
