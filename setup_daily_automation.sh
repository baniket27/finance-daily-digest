#!/bin/bash
set -e

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON_BIN="$DIR/venv/bin/python3"
SCRIPT="$DIR/fin_digest.py"
LOG_FILE="$DIR/output/cron.log"

CRON_JOB="0 8 * * * cd $DIR && $PYTHON_BIN $SCRIPT send >> $LOG_FILE 2>&1"

# Check if cron job is already installed
if crontab -l 2>/dev/null | grep -Fq "$SCRIPT"; then
    echo "Daily 8:00 AM automation is already installed in crontab!"
else
    (crontab -l 2>/dev/null; echo "$CRON_JOB") | crontab -
    echo "Successfully installed daily 8:00 AM automation in crontab!"
fi

echo "Cron schedule:"
crontab -l | grep -F "$SCRIPT"
echo "Logs will be written to: $LOG_FILE"
