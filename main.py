import os, bisect
output = os.listdir('/input')[0]
for line in list(open('/input/' + output))[2::2]:
    rows = []
    for token in line.split():
        start = bisect.bisect_left(rows, int(token))
        rows[start:start + 1] = [int(token)]
    print(len(rows), file=open('/output/' + output[:-2] + 'out', 'a'))