#!/bin/bash
TARGET="192.168.71.117"
ATTACKER="10.13.71.50"

echo "=========================================="
echo "  RECON — $TARGET"
echo "=========================================="

echo ""
echo "[*] Nmap service scan..."
nmap -sC -sV -p 22,80,5000 $TARGET

echo ""
echo "=========================================="
echo "[*] Port 80 — HTTP Response"
echo "=========================================="
curl -s -I http://$TARGET/
echo "---"
curl -s http://$TARGET/ | head -80

echo ""
echo "=========================================="
echo "[*] Port 5000 — Web Service Response"
echo "=========================================="
curl -s -I http://$TARGET:5000/
echo "---"
curl -s http://$TARGET:5000/ | head -80

echo ""
echo "=========================================="
echo "[*] Robots.txt"
echo "=========================================="
echo "--- port 80 ---"
curl -s http://$TARGET/robots.txt
echo ""
echo "--- port 5000 ---"
curl -s http://$TARGET:5000/robots.txt

echo ""
echo "=========================================="
echo "[*] Common endpoints (authURL hunting)"
echo "=========================================="
for port in 80 5000; do
  for path in / /login /login.php /auth /auth.php /callback /api/auth /index.php /reserve /reserve.php; do
    code=$(curl -s -o /dev/null -w "%{http_code}" "http://$TARGET:$port$path")
    if [ "$code" != "000" ] && [ "$code" != "404" ]; then
      echo "[+] http://$TARGET:$port$path  => $code"
    fi
  done
done

echo ""
echo "=========================================="
echo "[*] Gobuster — port 80"
echo "=========================================="
gobuster dir -u http://$TARGET -w /usr/share/wordlists/dirb/common.txt -x php,html,txt -t 50 -q 2>/dev/null

echo ""
echo "=========================================="
echo "[*] Gobuster — port 5000"
echo "=========================================="
gobuster dir -u http://$TARGET:5000 -w /usr/share/wordlists/dirb/common.txt -x php,html,txt,py -t 50 -q 2>/dev/null

echo ""
echo "[*] Recon done. Paste output back for next steps."
