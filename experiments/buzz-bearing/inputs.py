"""Screen #4066 and verify NOAA files outside the checkout."""
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
from pathlib import Path
import subprocess
import sys

SOURCE = Path(__file__).resolve().parents[1] / 'whale-buzzes'


def read(name):
    with (SOURCE / (name+'.csv')).open() as f:
        return list(csv.DictReader(f))


def roster():
    for r in read('buzzes'):
        if not ('Jordan' in r['place'] or 'Savannah' in r['place']):
            continue
        if r['counts'] != 'yes' or r['set_up'] or r['reader_one'] != r['reader_two']:
            continue
        if float(r['second_in_recording']) >= 65:
            yield r


def path(root, url):
    assert url.startswith('https://storage.googleapis.com/noaa-passive-bioacoustic/')
    return root / url.split('/')[-1]


def verified(p, meta):
    if not p.is_file() or p.stat().st_size != int(meta['bytes']):
        return False
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'md5').hexdigest() == meta['md5']


if __name__ == '__main__':
    root = Path(sys.argv[1])
    root.mkdir(exist_ok=True)
    files = {r['recording']: r for r in read('recordings')}
    urls = sorted({r['recording'] for r in roster()})
    print(len(urls), sum(int(files[u]['bytes']) for u in urls), flush=True)

    def fetch(url):
        p = path(root, url)
        if not verified(p, files[url]):
            q = p.with_suffix('.partial')
            subprocess.run(['curl', '-fsSL', '--max-time', '180', '--retry', '2',
                            '-o', str(q), url])
            if not verified(q, files[url]):
                return 'failed '+p.name
            q.replace(p)
        return 'ok'

    with ThreadPoolExecutor(5) as pool:
        for i, result in enumerate(pool.map(fetch, urls), 1):
            if result != 'ok' or i % 10 == 0 or i == len(urls):
                print(i, result, flush=True)
