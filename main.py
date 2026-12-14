import bisect, glob
for line in list(open(max(glob.glob('/input/*')))) [2: :2]:
    rows = []
    for token in line.split() : rows[bisect.bisect(rows, int(token) - 1): bisect.bisect(rows, int(token) - 1) + 1] = int(token),
    print(len(rows), file = open('out'.join(max(glob.glob('/input/*')).split('in')), 'a'))