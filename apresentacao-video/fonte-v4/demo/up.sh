#!/bin/bash
cd /tmp/claude-0/s/621088317575/scratchpad/demo2
nohup python3 server.py > server.log 2>&1 &
echo $! > server.pid
sleep 10
head -3 server.log
python3 seed.py 2>&1 | tail -3
python3 rank.py
