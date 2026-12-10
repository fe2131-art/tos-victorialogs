#!/usr/bin/env python3
"""Deterministically rebuild the TOS VictoriaLogs packages."""
import gzip, hashlib, io, json, tarfile
from pathlib import Path

APP_ID = "victorialogs-fe2131art"
VERSION = "1.55.0"
HOST_PORT = 18213
PUBLISHER = "fe2131-art"
ROOT = Path(__file__).resolve().parent

def config_ini(platform):
    cfg = {
        "id": APP_ID,
        "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": PUBLISHER,
        "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True, "open_path": True, "resize": True,
        "maxmin": True, "width": 0, "height": 0,
        "help": "https://docs.victoriametrics.com/victorialogs/",
        "version": VERSION, "beta": False,
        "low_version": "TOS7.0", "category": ["Utilities"],
        "depend": ["DockerEngine"],
        "relation": ["docker", "DockerEngine"],
        "platform": platform,
        "official": "https://github.com/VictoriaMetrics/VictoriaLogs",
        "application_type": "docker", "system_id": "",
        "package": "", "compose_project": APP_ID,
        "user": APP_ID, "allow_open_in_mobile": False,
    }
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"

def render(platform):
    src = ROOT / "src" / "victorialogs"
    lang = (src / "victorialogs.lang").read_text(encoding="utf-8")
    lang = lang.replace("__PUBLISHER__", PUBLISHER)
    compose = (src / "docker-compose.yml").read_text(encoding="utf-8")
    compose = compose.replace("__APP_ID__", APP_ID)
    return {
        "config.ini": config_ini(platform),
        f"{APP_ID}.lang": lang,
        f"{APP_ID}.svg": (src / "victorialogs.svg").read_bytes(),
        "docker-compose.yml": compose,
    }

def write_tar(path, files):
    with open(path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name]
                    if isinstance(data, str):
                        data = data.encode("utf-8")
                    info = tarfile.TarInfo(name)
                    info.size = len(data)
                    info.mtime = 0
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""
                    info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))

for platform in ("x86_64", "aarch64"):
    out = ROOT / "dist" / platform
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{APP_ID}.tar.gz"
    write_tar(path, render(platform))
    print(platform, hashlib.sha256(path.read_bytes()).hexdigest(), path)
