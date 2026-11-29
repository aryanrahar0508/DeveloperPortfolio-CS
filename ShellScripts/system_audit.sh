echo "=========================================="
echo "       SYSTEM AUDIT REPORT & LOG          "
echo "=========================================="
echo "Generated on: $(date)"
echo "Current User: $(whoami)"
echo "------------------------------------------"
echo "[+] Checking Disk Storage Capacity..."
df -h
echo "------------------------------------------"
echo "[+] Checking Memory & RAM Availability..."
free -h
echo "------------------------------------------"