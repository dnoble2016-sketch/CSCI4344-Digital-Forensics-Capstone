# Linux worker forensics

Demetric Noble · Albany State University · CSCI 4344

A Linux continuous-integration worker showed heavy CPU usage that its process listing could not explain. I compared system journal records with captured process lists, filesystem metadata, and a memory-derived socket report. This public summary uses host roles in place of network addresses.

## Findings

| Question | Evidence | Conclusion |
|---|---|---|
| How was the worker accessed? | SSH authentication decisions, source ports and session records | Three password logins succeeded from the expected jump host. The shared account limits attribution. |
| Which process owned the unexpected connection? | The same local endpoint in a TCP snapshot and a memory socket record | Memory associated the endpoint with a process named ssh, PID 975. The corresponding live listing omitted the owner. |
| What changed on disk? | Library timestamps, parent-directory metadata and the captured preload configuration | A shared library appeared 18 seconds before the preload configuration changed. Its behavior remains unresolved. |
| Did privilege elevation occur? | Process parent IDs and start times | A worker shell obtained a root shell that subsequently launched the forensic collector. |
| What caused the CPU reading? | A system-wide CPU reading and the displayed task rows | The snapshot reported zero idle CPU. The records did not identify the responsible workload. |

## Reproducing the journal review

On Linux with Python 3 and systemd, run the script on a separately obtained authorized copy of the system journal.

```sh
python3 Scripts/review_journal.py /path/to/system.journal
```

The script computes SHA-256, checks journal structure with journalctl and prints selected authentication, clock and scheduling entries. The case chronology uses the event timestamps; collection screenshots have separate workstation timestamps.

## Evidence source and references

- [Righteous IT Linux Forensic Scenario](https://righteousit.com/2026/03/27/linux-forensic-scenario/)
- [Dynamic Linker Hijacking, T1574.006](https://attack.mitre.org/techniques/T1574/006/)
- [SSH, T1021.004](https://attack.mitre.org/techniques/T1021/004/)
- [Sudo and Sudo Caching, T1548.003](https://attack.mitre.org/techniques/T1548/003/)
