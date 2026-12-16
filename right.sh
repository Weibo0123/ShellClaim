#!/bin/bash
# A tiny bot: whatever happens, always answer MOVE RIGHT
while read -r line; do
    echo "got: $line" >&2
    echo "MOVE RIGHT"
done