#!/usr/bin/env bash
# Run on the head node. Installs MPI on every machine and lets the head node sign in to the workers.
# Usage: ./setup.sh azureuser worker-node-1 worker-node-2
set -euo pipefail
[ $# -ge 2 ] || { echo "Usage: $0 USER WORKER..." >&2; exit 1; }
user=$1; shift
install="sudo apt-get update -q && sudo apt-get install -y -q mpich python3-mpi4py python3-numpy"

[ -f ~/.ssh/id_ed25519 ] || ssh-keygen -q -t ed25519 -N "" -f ~/.ssh/id_ed25519
bash -c "$install"
printf '%s:2\n' "$(hostname)" "$@" > hosts
for worker in "$@"; do
    ssh-copy-id "$user@$worker"
    ssh "$user@$worker" "$install"
    scp benchmark.py "$user@$worker:"
done
echo "Ready. Machines and process slots:"; cat hosts
