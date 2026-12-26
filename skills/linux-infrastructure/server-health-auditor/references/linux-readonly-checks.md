# Linux Read-only Health Checks

Use only commands that are available and permitted in the user's environment. These are examples, not a requirement to run every command.

| Area | Example read-only command | Notes |
|---|---|---|
| Kernel and OS | `uname -a`, `cat /etc/os-release` | `/etc` may be restricted or unavailable. |
| Uptime/load | `uptime` | Interpret against visible CPU quota and workload. |
| Memory | `free -h`, `cat /proc/meminfo` | Distinguish available memory from cache. |
| Filesystems | `df -hT`, `df -i` | Include inode use and mount type. |
| Block devices | `lsblk -o NAME,SIZE,TYPE,FSTYPE,MOUNTPOINTS` | A visible device is not necessarily mounted or accessible. |
| Processes | `ps -eo pid,comm,%cpu,%mem --sort=-%cpu` | Avoid dumping full command lines that may contain secrets. |
| Services | `systemctl --failed` | systemd may not be PID 1 in a container. |
| Logs | `journalctl -p warning -n 100 --no-pager` | Access may be denied; redact sensitive fields. |

Do not run commands that change state as part of a read-only audit.
