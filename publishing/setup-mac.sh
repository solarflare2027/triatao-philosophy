#!/bin/bash
# Run locally on the Mac that already has production SSH access.
set -euo pipefail
umask 077
cd "$(dirname "$0")"
host=${1:?Provide the existing deployment host}
user=triatao-deploy
known="$HOME/.ssh/triatao_known_hosts"
identity="$HOME/.ssh/triatao_mac_ed25519"
key="$HOME/.ssh/triatao_reading_actions"
remote=("$user@$host")
options=(-o IdentitiesOnly=yes -o BatchMode=yes -o StrictHostKeyChecking=yes -o "UserKnownHostsFile=$known" -o ConnectTimeout=12)
test -r "$identity" && test -r "$known" || { echo '找不到原有主站连接文件'; exit 1; }
pin=$(ssh-keygen -F "$host" -f "$known" | awk '!/^#/ && $2 ~ /^(ssh-|ecdsa-)/ {print $2,$3}')
test -n "$pin"
ssh "${options[@]}" -i "$identity" "${remote[@]}" 'test -L /var/www/triatao/current && test -f /var/www/triatao/current/read/index.html && command -v python3'
if [[ ! -e "$key" ]]; then
  ssh-keygen -q -t ed25519 -N '' -C 'triatao-reading-actions' -f "$key"
fi
pub=$(ssh-keygen -y -f "$key" | awk '{print $2}')
[[ "$pub" =~ ^[a-zA-Z0-9+/=]+$ ]]
# Install the restricted receiver using the original local identity.
ssh "${options[@]}" -i "$identity" "${remote[@]}" "python3 -c '
import fcntl, os, pathlib, sys, tempfile
folder = pathlib.Path.home() / \".ssh\"
target = folder / \"triatao-reading.py\"
data = sys.stdin.buffer.read()
compile(data, str(target), \"exec\")
with tempfile.NamedTemporaryFile(dir=str(folder), delete=False) as f:
    f.write(data)
os.replace(f.name, str(target))
line = \"restrict,command=\\\"/usr/bin/python3 \" + str(target) + \"\\\" ssh-ed25519 $pub triatao-reading-actions\"
with (folder / \"authorized_keys\").open(\"a+\") as out:
    fcntl.flock(out, fcntl.LOCK_EX)
    out.seek(0)
    entries = out.read().splitlines()
    if line not in entries:
        out.write(\"\\n\" + line + \"\\n\")
'" < apply.py
ssh "${options[@]}" -i "$key" "${remote[@]}" publish < reading.json
# Only the restricted key and the pinned host information enter the clipboard.
{
  printf '%s\n' "$host"
  cat "$key"
  printf '%s\n' "$pin" | awk -v host="$host" '{print host,$0}'
} | pbcopy
echo '专用配置已复制，请粘贴至 GitHub 的 TRIATAO_READING_SSH。'
if html=$(curl -fsS --max-time 20 "https://www.triatao.com/read/?reading=$(date +%s)") &&
    [[ "$html" == *'通过创造，<strong>体验自己</strong>。'* ]]; then
    echo '公网首页已显示第三句。'
else
    echo '仍需复核公网首页。'
fi
