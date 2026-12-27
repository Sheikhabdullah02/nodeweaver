"""Time the same calculation on any number of processes: pi, by adding up 40 million thin slices."""
import argparse
import math

import numpy as np

BLOCK = 1_000_000  # slices held in memory at once


def slices(start, stop, total):
    """Add slices start to stop, a block at a time."""
    width, area = 1 / total, 0.0
    for first in range(start, stop, BLOCK):
        x = (np.arange(first, min(first + BLOCK, stop)) + 0.5) * width
        area += np.sum(4 / (1 + x * x)) * width
    return area


def share(rank, size, total):
    """First and last slice for one process. Together they cover every slice, even when it does not divide evenly."""
    return total * rank // size, total * (rank + 1) // size


def main():
    from mpi4py import MPI  # here, so the sums can be tested without MPI

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--slices", type=int, default=40_000_000)
    parser.add_argument("--repeat", type=int, default=5)
    args = parser.parse_args()

    comm = MPI.COMM_WORLD
    rank, size = comm.Get_rank(), comm.Get_size()
    mine = share(rank, size, args.slices)

    best = math.inf
    for _ in range(args.repeat):
        comm.Barrier()
        start = MPI.Wtime()
        pi = comm.reduce(slices(*mine, args.slices), op=MPI.SUM)
        # The run is only as fast as its slowest process.
        best = min(best, comm.allreduce(MPI.Wtime() - start, op=MPI.MAX))

    nodes = comm.gather(MPI.Get_processor_name())
    if rank == 0:
        assert abs(pi - math.pi) < 1e-9, pi
        print(f"{size} processes on {len(set(nodes))} machines: {best:.4f} s")


if __name__ == "__main__":
    main()
