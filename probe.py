#!/usr/bin/env python3
"""免费额度雷达探针 v0：只读检查公开端点可达性。
不注册、不登录、不带任何凭证、不发送用户数据。
用法:
  python3 probe.py --config providers.json          # 检查全部公开端点
  python3 probe.py --config providers.json --dry-run # 只校验配置，不联网
  python3 probe.py --self-test                       # 本地自测（起本地HTTP服务）
输出 JSON 到 stdout；退出码 0=全部可达/自测通过，1=有不可达，2=配置错误。
"""
import argparse, json, sys, threading, time, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, HTTPServer

REQUIRED = ("name", "category", "quota", "limits", "source_url", "verified_at", "probe_url")

def load_config(path):
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    items = data["providers"] if isinstance(data, dict) else data
    errors = []
    for i, it in enumerate(items):
        for k in REQUIRED:
            if not it.get(k):
                errors.append(f"[{i}] {it.get('name','?')} 缺字段 {k}")
        for k in ("source_url", "probe_url"):
            u = it.get(k, "")
            if u and not u.startswith("https://"):
                errors.append(f"[{i}] {it.get('name','?')} {k} 非 https: {u}")
    return items, errors

def probe_one(url, timeout=8):
    req = urllib.request.Request(url, method="GET",
        headers={"User-Agent": "FreeRadarProbe/0.1 (read-only check)"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            r.read(512)  # 只读一小段确认响应，不抓全文
            return {"ok": True, "status": r.status, "ms": round((time.time()-t0)*1000)}
    except urllib.error.HTTPError as e:
        # 4xx 也说明端点活着（如需鉴权的公开文档返回403/404需人工看）
        return {"ok": e.code < 500, "status": e.code, "ms": round((time.time()-t0)*1000)}
    except Exception as e:
        return {"ok": False, "status": None, "error": type(e).__name__, "ms": round((time.time()-t0)*1000)}

def self_test():
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            body = b"ok"
            self.send_response(200); self.send_header("Content-Length", str(len(body))); self.end_headers()
            self.wfile.write(body)
        def log_message(self, *a): pass
    srv = HTTPServer(("127.0.0.1", 0), H)
    port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    r1 = probe_one(f"http://127.0.0.1:{port}/")
    r2 = probe_one("http://127.0.0.1:1/", timeout=2)  # 不可达端口
    srv.shutdown()
    ok = r1["ok"] and r1["status"] == 200 and not r2["ok"]
    print(json.dumps({"self_test": "pass" if ok else "fail", "reachable": r1, "unreachable": r2}, ensure_ascii=False))
    return 0 if ok else 1

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="providers.json")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--timeout", type=float, default=8)
    a = ap.parse_args()
    if a.self_test:
        return self_test()
    try:
        items, errors = load_config(a.config)
    except Exception as e:
        print(json.dumps({"error": f"配置读取失败: {e}"}, ensure_ascii=False)); return 2
    if errors:
        print(json.dumps({"config_errors": errors}, ensure_ascii=False)); return 2
    if a.dry_run:
        print(json.dumps({"dry_run": True, "providers": len(items),
                          "names": [i["name"] for i in items]}, ensure_ascii=False))
        return 0
    results = []
    for it in items:
        r = probe_one(it["probe_url"], a.timeout)
        results.append({"name": it["name"], **r})
    bad = [r for r in results if not r["ok"]]
    print(json.dumps({"total": len(results), "ok": len(results)-len(bad),
                      "unreachable": bad, "results": results}, ensure_ascii=False, indent=1))
    return 0 if not bad else 1

if __name__ == "__main__":
    sys.exit(main())
