import os
import re
import sys
from collections import Counter, defaultdict, deque

if __name__ == "__main__":
    value = next(os.scandir(os.environ.get('MAKEFUN_INPUT_DIR', '/input')))
    sys.stdout = open(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output') + '/' + value.name[:-2] + 'out', 'w')
    for value in open(value.path).read().split(' ')[1:]:
        size = len(value.split('\n')[1]) + 1
        dist = [-(row in '.S') for row in value] + [0] * size
        queue = deque([value.find('E')])
        while queue:
            node = queue.popleft()
            for nxt in [node + 1, node - 1, node + size, node - size]:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[value.find('S')])