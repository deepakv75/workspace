#!/bin/bash
source variables.sh

# specify the process name to search for
process_name="[g]eth"

# get the process ID using ps and grep
pids=$(ps aux | grep "$process_name" | awk '{print $2}')

# check if the process ID was found
if [ ! -z "$pids" ]; then
  # iterate over the process IDs and kill each one
  for pid in $pids; do
    kill "$pid"
    echo "Process stopped: $process_name (pid: $pid)"
  done
fi

sleep 5

# specify the process name to search for
process_name="[b]ootnode"

# get the process ID using ps and grep
pids=$(ps aux | grep "$process_name" | awk '{print $2}')

# check if the process ID was found
if [ ! -z "$pids" ]; then
  # iterate over the process IDs and kill each one
  for pid in $pids; do
    kill "$pid"
    echo "Process stopped: $process_name (pid: $pid)"
  done
fi

# Delete complete network
rm -rf $NETWORK
