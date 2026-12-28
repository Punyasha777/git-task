#!/bin/bash

REPORT="$HOME/workspace/audit_logs/system_health_report.txt"

echo "====================================" > "$REPORT"
echo "       SYSTEM HEALTH REPORT" >> "$REPORT"
echo "====================================" >> "$REPORT"

echo "" >> "$REPORT"
echo "1. SYSTEM UPTIME" >> "$REPORT"
uptime -p >> "$REPORT"

echo "" >> "$REPORT"
echo "2. CPU CORE COUNT (LOGICAL)" >> "$REPORT"
nproc >> "$REPORT"

echo "" >> "$REPORT"
echo "3. MEMORY INFORMATION" >> "$REPORT"
grep -E 'MemTotal|MemAvailable|MemFree' /proc/meminfo >> "$REPORT"

echo "" >> "$REPORT"
echo "4. ACTIVE USER PROCESSES" >> "$REPORT"
ps -u "$USER" -o pid,comm,%mem --sort=-%mem >> "$REPORT"

echo "" >> "$REPORT"
echo "====================================" >> "$REPORT"
echo "Report generated successfully."
