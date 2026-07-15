#!/bin/bash

# Ensure verifier output directory exists
mkdir -p /logs/verifier

# Run pytest and emit a CTRF JSON for the harness. Place CTRF under /logs/verifier
pytest /tests/test_outputs.py -rA --json-ctrf=/logs/verifier/ctrf.json
rc=$?

if [ $rc -eq 0 ]; then
  echo 1 > /logs/verifier/reward.txt
  exit 0
else
  echo 0 > /logs/verifier/reward.txt
  exit 1
fi
