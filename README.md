# Nodeweaver: an MPI cluster on Azure virtual machines

A small computing cluster made of three Azure virtual machines, and a test of how much faster it really is.

![Measured speedup against perfect speedup](speedup.png)

Read the [case study](https://sheikhabdullah-dev.github.io/work/nodeweaver/).

## What it found

| Processes | Machines | Time | Faster by | Efficiency |
|---|---|---|---|---|
| 1 | 1 | 1.63 s | 1.00× | 100% |
| 2 | 1 | 1.39 s | 1.17× | 59% |
| 4 | 2 | 0.71 s | 2.30× | 57% |
| 6 | 3 | 0.47 s | 3.44× | 57% |

The interesting part is where the speed is lost. **A second process on the same machine added only 17%, but each extra machine added almost its full share.** So the network was not holding it back. The likely reason is that the two processors in a small cloud machine are often two halves of one physical core. I did not test that.

For this kind of work, three machines with one process each would probably do nearly as well as six processes.

## How it works

- One head node starts the job and shares it with two workers over a private network, using MPI.
- Each process adds up its own slices of the area that equals pi. The head node combines them.
- The time is that of the slowest process, and the best of five runs.

## Try it on one computer

```bash
pip install -r requirements.txt
```

```bash
mpirun -np 2 python3 benchmark.py
```

`python3 plot.py` redraws the chart from the saved Azure times. To test the sums and how the work is shared out:

```bash
python3 -m unittest
```

## Build the cluster

1. Create three Ubuntu 24.04 machines in one Azure virtual network, named `head-node`, `worker-node-1` and `worker-node-2`.
2. Copy this folder to the head node.
3. Set up all three:

```bash
./setup.sh azureuser worker-node-1 worker-node-2
```

4. Run the test:

```bash
mpirun -f hosts -np 6 python3 benchmark.py
```

Delete the machines afterwards, because Azure charges while they exist.

## Limits

- The Azure times came from an earlier version of the test that was not kept. `benchmark.py` is a rewrite, so its times will differ.
- The rewrite ran on one computer. `setup.sh` has not been run on Azure.
- Every process works alone until the end, which is the easiest case for a cluster. Work that shares data often would slow down more.
