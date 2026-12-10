# VictoriaLogs for TOS 7 (TerraMaster App Center package)

A TOS 7 **Docker application package** for
[VictoriaLogs](https://github.com/VictoriaMetrics/VictoriaLogs)
— a log database with LogsQL search and the
vmui web UI —
for TerraMaster NAS devices running TOS 7.0+.

Single container with no external database;
logs stay in the app data folder, kept for
30 days, with the oldest partitions dropped
if the volume is over 90% full. A log shipper
(Vector, Fluent Bit or Alloy) is needed to
send logs to it. There is no authentication:
anyone who can reach this port can read,
ingest and delete logs. Packaged from the
official Docker Hub image,
`victoriametrics/victoria-logs:v1.55.0`
(amd64 + arm64).

## License

VictoriaLogs is released under the
**Apache-2.0** license; see
`upstream-LICENSE.txt`.

## First run

WARNING: the web interface is plain HTTP, so
use it only on a trusted LAN and never expose
it to the internet. The first download is
about 14 MB.

## Package contents

The submitted package
(`victorialogs-fe2131art.tar.gz`, one per
architecture) contains `config.ini`,
`docker-compose.yml`,
`victorialogs-fe2131art.lang` and
`victorialogs-fe2131art.svg`. Run
`python3 build_packages.py` to rebuild both
architecture archives deterministically into
`dist/`; the rebuild is byte-identical to the
submitted packages.
