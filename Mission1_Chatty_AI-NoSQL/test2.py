import requests

url = "http://192.168.58.164:3000"

# Step 1: Try different login methods
print("=== LOGIN ATTEMPTS ===")

# Method 1: username + password
r = requests.post(url + "/api/v1/login",
    json={"user": "test", "password": "!QAZ2wsx"})
print(f"[1] JSON login: {r.status_code} {r.text[:300]}")

# Method 2: form data
r = requests.post(url + "/api/v1/login",
    data={"user": "test", "password": "!QAZ2wsx"})
print(f"[2] Form login: {r.status_code} {r.text[:300]}")

# Method 3: email login
r = requests.post(url + "/api/v1/login",
    json={"user": "test@test.com", "password": "!QAZ2wsx"})
print(f"[3] Email login: {r.status_code} {r.text[:300]}")

# Step 2: Check public endpoints
print("\n=== PUBLIC ENDPOINTS ===")

r = requests.get(url + "/api/v1/info")
print(f"[4] /api/v1/info: {r.text[:300]}")

r = requests.get(url + "/api/v1/settings.public")
print(f"[5] settings.public: {r.status_code}")

r = requests.post(url + "/api/v1/login",
    json={"user": "admin", "password": "admin"})
print(f"[6] admin/admin: {r.status_code} {r.text[:300]}")

r = requests.post(url + "/api/v1/login",
    json={"user": "admin", "password": "password"})
print(f"[7] admin/password: {r.status_code} {r.text[:300]}")

# Step 3: Try forgot password without auth
print("\n=== FORGOT PASSWORD ===")
reset_msg = (
    '{"message":"{\\"msg\\":\\"method\\",'
    '\\"method\\":\\"sendForgotPasswordEmail\\",'
    '\\"params\\":[\\"admin@chatty.offsec\\"]}"}'
)
r = requests.post(url + "/api/v1/method.call/sendForgotPasswordEmail",
    headers={"Content-Type": "application/json"},
    data=reset_msg)
print(f"[8] sendForgotPassword: {r.status_code} {r.text[:300]}")

# Step 4: Try direct forgot password endpoint
r = requests.post(url + "/api/v1/users.forgotPassword",
    json={"email": "admin@chatty.offsec"})
print(f"[9] users.forgotPassword: {r.status_code} {r.text[:300]}")
