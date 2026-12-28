
#!/bin/bash

# =====================================
# SYSTEM HEALTH REPORT
# Task 4: Hack the Hardware
# =====================================

REPORT="system_health_report.txt"

echo "=====================================" > "$REPORT"
echo "       SYSTEM HEALTH REPORT" >> "$REPORT"
echo "=====================================" >> "$REPORT"

# System uptime
echo "" >> "$REPORT"
echo "SYSTEM UPTIME:" >> "$REPORT"
uptime -p >> "$REPORT"

# CPU core count
echo "" >> "$REPORT"
echo "CPU CORE COUNT:" >> "$REPORT"
nproc >> "$REPORT"

# Memory information
echo "" >> "$REPORT"
echo "MEMORY USAGE:" >> "$REPORT"
grep -E 'MemTotal|MemAvailable|MemFree' /proc/meminfo >> "$REPORT"

# Active user processes
echo "" >> "$REPORT"
echo "ACTIVE USER PROCESSES:" >> "$REPORT"
ps -u "$(whoami)" -o pid,comm,%mem --sort=-%mem >> "$REPORT"

echo "" >> "$REPORT"
echo "Report generated successfully."
