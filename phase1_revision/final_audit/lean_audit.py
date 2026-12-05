#!/usr/bin/env python3
"""在锁定 Lean 4.33.1 + Mathlib 环境对 15 个源码逐一真实编译 + #print axioms。

产出：
  - lean_audit/new_lean_build.log  逐文件 exit code 与警告
  - lean_audit/new_axiom_audit.txt 逐声明公理输出
  - lean_audit/results.json        结构化结果
不改源码。事实基础，供 D1/D2/D4 如实降级表述。
"""
import os, subprocess, time, json, re
from pathlib import Path

W = Path("/workspace")
REPO = W / "artifacts_repo" / "mandelbrot"
PROJ = W / "oma" / ".oma" / "formal-conjectures"
AUDIT = PROJ / "_final_audit"
OUT = W / "final_audit" / "lean_audit"
OUT.mkdir(parents=True, exist_ok=True)

LEAN_FILES = [
    "area_decrease_scratch.lean", "center_chain.lean", "center_jet.lean", "escape_layers.lean",
    "failure_area_product.lean", "multibrot_gemini_porosity.lean", "multibrot_r1_h1.lean",
    "multibrot_r1_h2_limb_tube.lean", "multibrot_r1_h2_reduction.lean", "multibrot_r1_neutral_window.lean",
    "orbit_tube.lean", "return_box.lean", "short_return_cover.lean", "tower_weight.lean", "weight_check.lean",
]

# 每个文件的顶层声明（用于 #print axioms）
DECLS = {
    "area_decrease_scratch.lean": [],
    "center_chain.lean": [],
    "center_jet.lean": [],
    "escape_layers.lean": [],
    "failure_area_product.lean": [],
    "multibrot_gemini_porosity.lean": ["MultibrotGeminiPorosity.null_of_porous", "MultibrotGeminiPorosity.frontier_null_of_porous"],
    "multibrot_r1_h1.lean": [],
    "multibrot_r1_h2_limb_tube.lean": ["MultibrotR1H2LimbTube.groupedLimsup"],
    "multibrot_r1_h2_reduction.lean": ["MultibrotR1H2.main"],
    "multibrot_r1_neutral_window.lean": ["MultibrotR1Neutral.rootWindow"],
    "orbit_tube.lean": [],
    "return_box.lean": [],
    "short_return_cover.lean": [],
    "tower_weight.lean": [],
    "weight_check.lean": [],
}


def main():
    env = os.environ.copy()
    env["PATH"] = str(Path.home() / ".elan" / "bin") + ":" + env.get("PATH", "")
    AUDIT.mkdir(exist_ok=True)
    build_log = ["# 真实编译审计（final audit）", "# Lean 4.33.1 + Mathlib (locked, lake-manifest.json)",
                 f"# date: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}", ""]
    axiom_log = ["=== Axiom audit (#print axioms) — real run ===",
                 f"date_utc: {time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}",
                 "policy: clean = only propext / Classical.choice / Quot.sound", ""]
    results = {}
    for f in LEAN_FILES:
        src = REPO / f
        # 必须放在项目根目录并以项目根为 cwd，否则 lake env 不会加载 Mathlib 模块路径
        audit_name = "_fa_" + f
        dst = PROJ / audit_name
        dst.write_text(src.read_text(encoding="utf-8"), encoding="utf-8")
        # 附加 #print axioms（去重）
        decls = DECLS.get(f, [])
        extra = "\n".join(f"\n#print axioms {d}\n" for d in dict.fromkeys(decls))
        if extra:
            with dst.open("a", encoding="utf-8") as fh:
                fh.write(extra)
        t0 = time.time()
        try:
            cp = subprocess.run(["lake", "env", "lean", audit_name], cwd=PROJ, env=env,
                                capture_output=True, text=True, timeout=420)
            ec, so, se = cp.returncode, cp.stdout, cp.stderr
        except subprocess.TimeoutExpired:
            ec, so, se = -9, "", "TIMEOUT after 420s"
        dt = round(time.time() - t0, 1)
        combined = so + se
        # 抽取 axiom 行
        ax_lines = [ln.strip() for ln in combined.splitlines() if "depends on axioms" in ln]
        clean_ax = all(re.search(r"\[([^\]]*)\]", ln) and set(
            x.strip() for x in re.search(r"\[([^\]]*)\]", ln).group(1).split(",")) <=
            {"propext", "Classical.choice", "Quot.sound"} for ln in ax_lines)
        err_lines = [ln for ln in combined.splitlines() if re.search(r"error|warning|unreachable|declaration uses", ln, re.I)]
        results[f] = {"exit_code": ec, "elapsed_sec": dt, "axiom_lines": ax_lines,
                      "axioms_clean": bool(ax_lines) and clean_ax,
                      "diagnostics": err_lines[:10], "output_chars": len(combined)}
        build_log.append(f"===== {f} =====")
        build_log.append(f"path: {f} | exit_code={ec} | elapsed={dt}s")
        for ln in err_lines[:10]:
            build_log.append("  " + ln.strip())
        if not err_lines:
            build_log.append("  (no warnings/errors)")
        build_log.append("")
        axiom_log.append(f"===== {f} (exit_code={ec}) =====")
        for ln in ax_lines:
            axiom_log.append(ln)
        if not ax_lines:
            axiom_log.append("  (no #print axioms output)")
        axiom_log.append("")
        print(f"[{f}] exit={ec} {dt}s axioms={len(ax_lines)} clean={results[f]['axioms_clean']} diag={len(err_lines)}", flush=True)
        try:
            dst.unlink()
        except Exception:
            pass
        (OUT / "results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
        (OUT / "new_lean_build.log").write_text("\n".join(build_log), encoding="utf-8")
        (OUT / "new_axiom_audit.txt").write_text("\n".join(axiom_log), encoding="utf-8")
    ok = sum(1 for r in results.values() if r["exit_code"] == 0)
    print(f"\nDONE: {ok}/{len(LEAN_FILES)} compiled OK", flush=True)


if __name__ == "__main__":
    main()
