#!/usr/bin/env python3
"""根据参数生成 update.json（多用网关应用内更新清单）。

用法: make_update.py <versionName> <versionCode> <sha256> <sizeBytes> <apkUrl> <notesFile>
"""
import json
import sys

REPO = "mod1900/duoyong-gateway-updates"


def main():
    ver, code, sha, size, src, notes_file = sys.argv[1:7]
    with open(notes_file, encoding="utf-8") as f:
        notes = f.read().strip()
    b64 = "apk/DuoyongGateway_%s.apk.b64" % ver
    data = {
        "versionCode": int(code),
        "versionName": ver,
        "apkUrl": src,
        "apkUrls": [
            src,
            "https://cdn.jsdelivr.net/gh/%s@main/%s" % (REPO, b64),
            "https://fastly.jsdelivr.net/gh/%s@main/%s" % (REPO, b64),
            "https://gcore.jsdelivr.net/gh/%s@main/%s" % (REPO, b64),
            "https://raw.githubusercontent.com/%s/main/%s" % (REPO, b64),
            "https://github.com/%s/releases/download/v%s/DuoyongGateway_%s.apk" % (REPO, ver, ver),
        ],
        "sha256": sha,
        "sizeBytes": int(size),
        "forceUpdate": False,
        "notes": notes,
    }
    with open("update.json", "w", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("update.json written: versionCode=%s versionName=%s size=%s" % (code, ver, size))


if __name__ == "__main__":
    main()
