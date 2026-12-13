"""Apply a reviewed text patch to the current static reading site."""
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time


def digest(data):
    return hashlib.sha256(data).hexdigest()


import base64
# GenRyuMin TW SemiBold, source SHA256 2fa4005d409a3a18b6e9829ee1c1a47b76f3bbb9095751dd4cce8fe69cefd848
font=base64.b64decode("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")
if digest(font)!="9870b6c0af54e693c2a01c5ac8b3b688187ebb0b024d098928024a0ee9ba5c29": raise ValueError("Font checksum")
stem="wang-genryu-"+digest(font)[:12]
css=('@font-face{font-family:GenRyuMin;src:url("/assets/fonts/'+stem+'.woff2") format("woff2");font-weight:400;font-style:normal;font-display:swap;unicode-range:U+6043,U+5BB0,U+5E9C,U+5F90}').encode()
link=('<link rel="stylesheet" href="/page-styles/'+stem+'.css"/>').encode()
def prepare(root, patch):
    edits={}
    for path,content in [('assets/fonts/'+stem+'.woff2',font),('page-styles/'+stem+'.css',css)]:
        f=root/path
        if f.resolve()!=f: raise ValueError(path)
        if not f.exists(): edits[path]=content
        elif f.read_bytes()!=content: raise ValueError(path)
    for name in ['read/wang/index.html','read/map/index.html','read/concept/nonattachment/index.html']:
        f=root/name
        if f.resolve()!=f: raise ValueError(name)
        b=f.read_bytes()
        if b.count(b'</head>')!=1 or '生而不有，为而不恃，长而不宰。'.encode() not in b:
            raise ValueError("Unexpected page "+name)
        if link not in b: edits[name]=b.replace(b'</head>',link+b'</head>')
    return edits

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
        host = select_origin(original)
        prefix = time.strftime('%Y%m%d-%H%M%S-wang-font-')
        release = Path(tempfile.mkdtemp(prefix=prefix, dir=str(original.parent)))
        subprocess.run(['cp', '-a', str(original) + '/.', str(release)], check=True)
        for name, data in edits.items():
            path = release / name
            path.write_bytes(data)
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
        print('Verified', len(edits), 'files in', release.name)


if __name__=='__main__':
    publish(Path('/var/www/triatao'),None)
