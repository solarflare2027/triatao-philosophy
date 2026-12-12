#!/bin/bash
# Replace only the restricted reading-site identity. Keep the Mac login intact.
set -euo pipefail
umask 077
cd "$(dirname "$0")"
host=${1:?Missing deployment host}
known="$HOME/.ssh/triatao_known_hosts"
mac="$HOME/.ssh/triatao_mac_ed25519"
key="$HOME/.ssh/triatao_reading_actions"
opts=(-o BatchMode=yes -o IdentitiesOnly=yes -o StrictHostKeyChecking=yes -o "UserKnownHostsFile=$known" -o ConnectTimeout=15)
pin=$(ssh-keygen -F "$host" -f "$known" | awk '!/^#/ && $2 ~ /^(ssh-|ecdsa-)/ {print $2,$3}')
test -n "$pin"
work=$(mktemp -d "$HOME/.ssh/reading.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
ssh-keygen -q -t ed25519 -N '' -C triatao-reading-actions -f "$work/new"
pub=$(awk '{print $2}' "$work/new.pub")
[[ "$pub" =~ ^[a-zA-Z0-9+/=]+$ ]]
ssh "${opts[@]}" -i "$mac" "triatao-deploy@$host" python3 - "$pub" <<'PY'
import fcntl, os, pathlib, sys, tempfile
folder = pathlib.Path.home() / '.ssh'
auth = folder / 'authorized_keys'
receiver = folder / 'triatao-reading.py'
if not receiver.is_file() or not auth.is_file() or auth.is_symlink():
    raise SystemExit('Check the existing reading setup')
prefix = 'restrict,command="/usr/bin/python3 ' + str(receiver) + '" ssh-ed25519 '
suffix = ' triatao-reading-actions'
with (folder / '.reading.lock').open('a') as lock:
    fcntl.flock(lock, fcntl.LOCK_EX)
    entries = auth.read_bytes().splitlines(keepends=True)
    managed = [s for s in entries if s.startswith(prefix.encode()) and s.rstrip().endswith(suffix.encode())]
    if not managed:
        raise SystemExit('No managed key found')
    keep = [s for s in entries if s not in managed]
    data = b''.join(keep)
    if data and not data.endswith(b'\n'):
        data += b'\n'
    data += (prefix + sys.argv[1] + suffix + '\n').encode()
    with tempfile.NamedTemporaryFile(dir=str(folder), delete=False) as out:
        out.write(data)
    os.replace(out.name, auth)
    if any(s.strip() in auth.read_bytes() for s in managed):
        raise SystemExit('Rotation check failed')
print('旧发布密钥已撤销。')
PY
mv -f "$work/new" "$key"
mv -f "$work/new.pub" "$key.pub"
ssh "${opts[@]}" -i "$key" "triatao-deploy@$host" publish < reading.json
{
  printf '%s\n' "$host"
  cat "$key"
  printf '%s\n' "$pin" | awk -v host="$host" '{print host,$0}'
} | pbcopy
echo '新配置已复制。请直接粘贴到 GitHub Secret。'
