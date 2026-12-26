#!/bin/sh
# Daily copy of the database. Keeps 14 days.
set -eu
db="${1:-/var/lib/simulator/simulator.db}"
dir="${2:-/var/backups/simulator}"
umask 077
mkdir -p "$dir"
# .backup is safe while people are playing; a plain cp might not be.
sqlite3 "$db" ".backup '$dir/simulator-$(date +%F).db'"
find "$dir" -name 'simulator-*.db' -mtime +14 -delete
