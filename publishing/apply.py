"""Apply a reviewed text patch to the current static reading site."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import os
import shutil
import stat
import sys
import tempfile
import time


def digest(data):
    return hashlib.sha256(data).hexdigest()


def validate_text(old, new):
    # Only the line-level formatting used in reading pages may change.
    def protected(text):
        text = re.sub(r'</?(?:span|strong|br)\s*/?>', '', text)
        return re.sub(r'[^<>"\x27\\`&=\r\x00]', '', text)

    if not old or protected(old) != protected(new):
        raise ValueError('Patch contains unsupported markup or quoting')


def prepare(root, patch):
    pending = {}
    if not patch or len(patch) > 250:
        raise ValueError('Invalid page count')
    for name, entry in patch.items():
        if not re.fullmatch(r'read/(?:[a-z0-9_-]+/)*index\.html|search-catalog\.js', name):
            raise ValueError('Invalid reading path')
        path = root / name
        if path.resolve(strict=True) != path or not path.is_file():
            raise ValueError('Expected a regular file')
        data = path.read_bytes()
        if digest(data) == entry['after']:
            continue
        if digest(data) != entry['before']:
            raise ValueError('Page changed since review: ' + name)
        text = data.decode('utf-8')
        for old, new in entry['replace']:
            validate_text(old, new)
            if old not in text:
                raise ValueError('Missing passage: ' + name)
            text = text.replace(old, new)
        if name == 'search-catalog.js':
            marker = 'export const searchCatalog = '
            source, sep, body = text.partition(marker)
            if not sep or not isinstance(json.loads(body.strip().rstrip(';')), list):
                raise ValueError('Unexpected search data')
            if not data.decode('utf-8').startswith(source + marker):
                raise ValueError('Search module header changed')
        updated = text.encode('utf-8')
        if digest(updated) != entry['after']:
            raise ValueError('Unexpected output: ' + name)
        pending[name] = updated
    return pending


def switch(base, target):
    with tempfile.TemporaryDirectory(dir=str(base)) as tmp:
        link = Path(tmp) / 'current'
        link.symlink_to(target)
        os.replace(str(link), str(base / 'current'))


def read_origin(host, name):
    path = re.sub(r'index\.html$', '', name)
    return subprocess.check_output([
        'curl', '-fsS', '--noproxy', '*', '--max-time', '12', '--resolve', host + ':443:127.0.0.1',
        'https://' + host + '/' + path
    ], stderr=subprocess.PIPE)


def select_origin(root):
    name = 'read/index.html'
    expected = (root / name).read_bytes()
    for host in ('triatao.com', 'philosophy.triatao.com', 'www.triatao.com'):
        try:
            if read_origin(host, name) == expected:
                print('Verified origin:', host)
                return host
        except subprocess.CalledProcessError:
            continue
    print('Local HTTPS unavailable. Checking active files and public HTTPS separately.')
    return None


def verify_origin(host, current, name, expected):
    if (current / name).read_bytes() != expected:
        raise RuntimeError('Active file check failed: ' + name)
    if host and read_origin(host, name) != expected:
        raise RuntimeError('Origin check failed: ' + name)


def publish(base, patch):
    with (base / '.deploy.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        current = base / 'current'
        original = current.resolve(strict=True)
        if not current.is_symlink() or original.parent != base / 'releases':
            raise RuntimeError('Unexpected main site layout')
        edits = prepare(original, patch)
        if not edits:
            print('Already applied')
            return
        v = os.statvfs(base)
        free = v.f_bavail * v.f_frsize
        dirs = sum(1 for _ in os.walk(original, followlinks=False))
        need = sum(map(len, edits.values())) + dirs * 16384 + 256 * 1024**2
        print('Available MiB:', free // 1024**2, 'free inodes:', v.f_favail, flush=True)
        if free < need or (v.f_files and v.f_favail < dirs + len(edits) + 1024):
            raise RuntimeError('Low disk space or inodes. Release not created')
        if free < max(2 * 1024**3, v.f_blocks * v.f_frsize // 10):
            print('::warning::Website disk space below reserve. Review old releases.', flush=True)
        host = select_origin(original)
        prefix = time.strftime('%Y%m%d-%H%M%S-reading-')
        release = Path(tempfile.mkdtemp(prefix=prefix, dir=str(original.parent)))
        try:
            subprocess.run(['cp', '-al', str(original) + '/.', str(release)], check=True)
            for name, data in edits.items():
                path = release / name
                # Never truncate an inode shared with a live or rollback release.
                with tempfile.NamedTemporaryFile(dir=str(path.parent), delete=False) as f:
                    f.write(data)
                    os.fchmod(f.fileno(), stat.S_IMODE(path.stat().st_mode) & 0o777)
                os.replace(f.name, path)
                for suffix in ('.br', '.gz'):
                    cached = Path(str(path) + suffix)
                    if cached.is_file():
                        cached.unlink()
            if prepare(release, patch) or current.resolve() != original:
                raise RuntimeError('Release changed while preparing')
            print('Previous release:', original.name, flush=True)
            switch(base, release)
            try:
                for name, data in edits.items():
                    verify_origin(host, current, name, data)
            except BaseException:
                switch(base, original)
                raise
        except BaseException:
            if current.resolve() == original:
                shutil.rmtree(release)
            raise
        print('Verified', len(edits), 'files in', release.name)


if __name__ == '__main__':
    payload = sys.stdin.buffer.read(2000001)
    if len(payload) > 2000000:
        raise ValueError('Patch too large')
    publish(Path('/var/www/triatao'), json.loads(payload))
