# Greedy Disk Transfer (Unit 3 Individual Project)

A greedy algorithm for moving n media files (sizes s1..sn MB) onto m disks
(capacities t1..tm MB) so that used disks are filled as fully as possible and
unused disks can be returned for a refund.

## Files

- `Unit3_Individual_Project.docx`: APA 7 paper covering Part 1 (commented
  pseudocode), Part 2 (optimality and Big-O), and Part 3 (brute-force complexity).
- `disk_packing.py`: Python version of the greedy algorithm, a brute-force
  search for comparison, and timing tests.

## Algorithm

Best-Fit Decreasing with a final downsize pass:

1. Sort files largest to smallest.
2. Put each file on the open disk with the least free space that still fits it;
   if none fits, open the largest unused disk.
3. Move each used disk's files to the smallest unused disk that can hold them.

- Greedy: `O(n log n + n·m + m²)`, not guaranteed optimal.
- Brute force: `O(mⁿ · (n + m))`, always optimal.

## Run

```bash
python3 disk_packing.py
```

The Python code numbers disks from 0 and uses `-1` for a file that fits on no
disk. The paper's pseudocode numbers from 1 and uses `0`.
