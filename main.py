from _heapq import heappop, heappush
from os import listdir
from sys import stdin, stdout


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    i = 1
    out = []
    append_out = out.append
    for _ in range(nums[0]):
        n, m, s = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        hubs = nums[i:i + s]
        i += s
        adj = [[] for _ in range(n)]
        # Encode each road as one int: target in the high bits, length
        # (at most 1_000_000 < 2**20) in the low 20 bits.
        for _ in range(m):
            adj[nums[i]].append((nums[i + 1] << 20) | nums[i + 2])
            i += 3
        dist = [-1] * n
        # Heap entries are also single ints: distance shifted past the
        # node index (n <= 5000 < 2**13), so comparisons stay cheap.
        heap = []
        for h in hubs:
            dist[h] = 0
            heappush(heap, h)
        total = 0
        reached = 0
        pop = heappop
        push = heappush
        while heap:
            code = pop(heap)
            u = code & 8191
            d = code >> 13
            if d != dist[u]:
                continue
            reached += 1
            total += d
            for e in adj[u]:
                v = e >> 20
                nd = d + (e & 1048575)
                dv = dist[v]
                if dv < 0 or nd < dv:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        append_out(f"{reached} {total}")
    return "\n".join(out) + "\n"


def main():
    try:
        name = listdir("/input")[0]
    except Exception:
        stdout.write(solve(stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as f:
        result = solve(f.read())
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as f:
        f.write(result)


main()
