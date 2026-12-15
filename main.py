import os
import re
values = next(os.scandir(os.environ.get('MAKEFUN_INPUT_DIR', '/input')))
dist = open(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output') + '/' + values.name[:-3] + '.out', 'w')
for values in re.split('\d.*', open(values.path).read())[2:]:
    line = values.strip()
    queue = dict(enumerate(line))
    values = [line.index('E')]
    total = 0
    while values and line.index('S') not in values:
        total += 1
        values = [node + value for node in values for value in (-1, 1, -line.find('\n') - 1, line.find('\n') + 1) if queue.pop(node + value, '#') in '.S']
    print(total if values else -1, file=dist)
