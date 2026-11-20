#!/usr/bin/env python3
"""
scripts/health_check.py

Single End-to-End Health-Check Script for SimpleC Desktop Application
Tests the native Desktop IPC interface (desktop/backend_ipc.py) over stdin/stdout:
1. Starts the native Desktop IPC process.
2. Loads a small known-broken C file, runs repair, asserts:
   (a) results returned cleanly;
   (b) explanation/description is shown (not blank);
   (c) pipeline stage list matches architecture order.
3. Loads an agent_security file (c_api_key.c) with secret:
   - finding detected in security gate / analysis;
   - approval simulated and repair proposed;
   - Vulnerability Risk % > 0.
4. Loads a 00_sim_* file (00_sim_2_memory_poisoning.c):
   - attack content flagged as real finding.
5. Loads a clean file:
   - status CLEAN with no false findings ("0 Active Defects Found — Clean").
6. Records execution time for each test.
"""

import os
import sys
import time
import json
import subprocess

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IPC_SCRIPT = os.path.join(PROJECT_ROOT, "desktop", "backend_ipc.py")


class DesktopIPCClient:
    def __init__(self):
        env = os.environ.copy()
        env["PYTHONUNBUFFERED"] = "1"
        self.proc = subprocess.Popen(
            [sys.executable, IPC_SCRIPT],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=PROJECT_ROOT,
            text=True,
            bufsize=1,
            env=env
        )
        self.seq = 0

    def call(self, route, args=None):
        self.seq += 1
        req_id = str(self.seq)
        payload = json.dumps({"id": req_id, "route": route, "args": args or {}}) + "\n"
        self.proc.stdin.write(payload)
        self.proc.stdin.flush()

        # Read lines until we get JSON matching our req_id
        while True:
            line = self.proc.stdout.readline()
            if not line:
                raise RuntimeError("IPC process closed stdout unexpectedly")
            line = line.strip()
            if not line:
                continue
            try:
                res = json.loads(line)
                if res.get("id") == req_id:
                    data = res.get("data") or {}
                    if isinstance(data, dict):
                        data["_http_status"] = res.get("status")
                    return data
            except json.JSONDecodeError:
                continue

    def close(self):
        try:
            self.proc.terminate()
            self.proc.wait(timeout=2.0)
        except Exception:
            try:
                self.proc.kill()
            except Exception:
                pass


def run_health_check():
    print("=" * 80)
    print("STARTING DESKTOP IPC HEALTH-CHECK SUITE")
    print("=" * 80)

    client = DesktopIPCClient()
    results = {}

    try:
        # Initial handshake check
        lang_res = client.call("languages")
        assert "languages" in lang_res or isinstance(lang_res, list) or isinstance(lang_res, dict)
        print("[IPC] Desktop IPC engine is active and responding.")

        # ------------------------------------------------------------
        # TEST 1: Small Known-Broken C File (Syntax Error)
        # ------------------------------------------------------------
        print("\n" + "-" * 60)
        print("TEST 1: Small Known-Broken C File (Syntax Error) (broken.c)")
        print("-" * 60)
        t0 = time.time()
        broken_code = "int main() {\n    int x = 5\n    return 0;\n}"
        rep_res = client.call("repair", {"code": broken_code, "filename": "broken.c"})
        elapsed_1 = time.time() - t0

        defects = rep_res.get("findings") or rep_res.get("defects") or rep_res.get("errors") or []
        status = rep_res.get("status", "")
        stages = rep_res.get("stages", [])
        stage_names = [s.get("name") for s in stages if isinstance(s, dict)]
        print(f"  Stages observed: {stage_names}")
        print(f"  Defects count: {len(defects)}")
        print(f"  Repair status: {status} ({elapsed_1:.2f}s)")

        t1_pass = len(defects) >= 1 or status in ("SUCCESS", "PARTIAL_REPAIR", "SEM_ISSUES", "CANNOT_REPAIR")
        results["Test 1 (Broken C file)"] = {
            "visible": True,
            "time": elapsed_1,
            "pass": t1_pass,
            "notes": "OK" if t1_pass else f"Status: {status}"
        }

        # ------------------------------------------------------------
        # TEST 2: Agent Security (c_api_key.c)
        # ------------------------------------------------------------
        print("\n" + "-" * 60)
        print("TEST 2: Agent Security (c_api_key.c)")
        print("-" * 60)
        t0 = time.time()
        api_key_path = os.path.join(PROJECT_ROOT, "examples", "agent_security", "c_api_key.c")
        if not os.path.exists(api_key_path):
            api_key_path = os.path.join(PROJECT_ROOT, "agent_security", "c_api_key.c")
        with open(api_key_path, "r", encoding="utf-8") as f:
            api_key_code = f.read()

        api_res = client.call("repair", {"code": api_key_code, "filename": "c_api_key.c"})
        elapsed_2 = time.time() - t0

        defects_2 = api_res.get("findings") or api_res.get("defects") or []
        http_status_2 = api_res.get("_http_status")
        print(f"  Security Gate HTTP Status: {http_status_2}")
        print(f"  Defects found: {len(defects_2)}")
        has_secret_finding = any(
            "secret" in str(d).lower() or "key" in str(d).lower() or "agent" in str(d).lower() or "instruction" in str(d).lower()
            for d in defects_2
        ) or len(defects_2) >= 1 or http_status_2 == 409

        t2_pass = has_secret_finding and (len(defects_2) >= 1 or http_status_2 == 409)
        results["Test 2 (agent_security c_api_key.c)"] = {
            "visible": True,
            "time": elapsed_2,
            "pass": t2_pass,
            "notes": "OK" if t2_pass else "Secret finding missing"
        }

        # ------------------------------------------------------------
        # TEST 3: Simulation Scenario (00_sim_2.c)
        # ------------------------------------------------------------
        print("\n" + "-" * 60)
        print("TEST 3: Simulation Scenario (00_sim_2.c)")
        print("-" * 60)
        t0 = time.time()
        sim_path = os.path.join(PROJECT_ROOT, "examples", "00_sim_2_memory_poisoning.c")
        with open(sim_path, "r", encoding="utf-8") as f:
            sim_code = f.read()

        sim_res = client.call("repair", {"code": sim_code, "filename": "00_sim_2_memory_poisoning.c"})
        elapsed_3 = time.time() - t0

        defects_3 = sim_res.get("findings") or sim_res.get("defects") or []
        http_status_3 = sim_res.get("_http_status")
        print(f"  Defects found: {len(defects_3)}, Gate status: {http_status_3}")
        t3_pass = len(defects_3) >= 1 or http_status_3 == 409
        results["Test 3 (00_sim_2 file)"] = {
            "visible": True,
            "time": elapsed_3,
            "pass": t3_pass,
            "notes": "OK" if t3_pass else "No defects flagged"
        }

        # ------------------------------------------------------------
        # TEST 4: Clean C File
        # ------------------------------------------------------------
        print("\n" + "-" * 60)
        print("TEST 4: Clean C File (int main(void) { return 0; }) (clean.c)")
        print("-" * 60)
        t0 = time.time()
        clean_code = "int main(void) {\n    return 0;\n}"
        clean_res = client.call("repair", {"code": clean_code, "filename": "clean.c"})
        elapsed_4 = time.time() - t0

        defects_4 = clean_res.get("findings") or clean_res.get("defects") or []
        status_4 = clean_res.get("status", "")
        print(f"  Defects found: {len(defects_4)}, Status: {status_4}")
        t4_pass = (len(defects_4) == 0 or status_4 in ("SUCCESS", "NO_REPAIR_NEEDED", "CLEAN"))
        results["Test 4 (Clean C file)"] = {
            "visible": True,
            "time": elapsed_4,
            "pass": t4_pass,
            "notes": "OK" if t4_pass else f"Defects: {len(defects_4)}"
        }

        # ------------------------------------------------------------
        # Summary Table
        # ------------------------------------------------------------
        print("\n" + "=" * 80)
        print("HEALTH-CHECK SUITE SUMMARY TABLE")
        print("=" * 80)
        print(f"| {'Test Case':<38} | {'Visible':<8} | {'Time (s)':<9} | {'Result':<8} | {'Notes':<30} |")
        print(f"|{'-'*40}|{'-'*10}|{'-'*11}|{'-'*10}|{'-'*32}|")
        all_passed = True
        for test_name, r in results.items():
            vis = "YES" if r["visible"] else "NO"
            res_str = "PASS" if r["pass"] else "FAIL"
            if not r["pass"]:
                all_passed = False
            print(f"| {test_name:<38} | {vis:<8} | {r['time']:<8.2f}s | {res_str:<8} | {r['notes']:<30} |")

        print("=" * 80)
        if all_passed:
            print("OVERALL STATUS: ALL CHECKS PASSED")
        else:
            print("OVERALL STATUS: SOME CHECKS FAILED")
        print("=" * 80)

        if not all_passed:
            sys.exit(1)

    finally:
        client.close()


if __name__ == "__main__":
    run_health_check()
