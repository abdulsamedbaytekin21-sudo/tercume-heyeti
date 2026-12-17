import pyarrow.parquet as pq, os, sys, re, collections
src, out, tcol, gcol = sys.argv[1:5]
t = pq.read_table(src).to_pylist(); n = collections.Counter()
for i, r in enumerate(t):
    g = re.sub(r'[^\w-]+', '_', str(r[gcol]))[:40]
    d = os.path.join(out, g); os.makedirs(d, exist_ok=True)
    open(f'{d}/{i:05d}.png', 'wb').write(r['image']['bytes'])
    open(f'{d}/{i:05d}.gt.txt', 'w', encoding='utf-8').write((r[tcol] or '').strip()); n[g] += 1
print(dict(n))
