import argparse
import json
import zipfile
from pathlib import Path

MARKER = "ALL_1008A_PROVIDER_SANDBOX_PLANNING_CHECKS_OK"
FINAL_STATUS = "XIAOJIAO_PROVIDER_SANDBOX_PLANNING_PASS"
NEXT_STAGE = "1008B_PROVIDER_SANDBOX_HANDOUT_AND_SECTION_PATCH_PENDING_REVIEW"
SLUG = "xiaojiao_provider_sandbox_planning_1008A"

REQUIRED = [
    "docs/foundation/xiaojiao_provider_sandbox_planning_1008A.md",
    "docs/foundation/xiaojiao_provider_sandbox_planning_1008A.json",
    "samples/xiaojiao_provider_sandbox_planning_1008A/provider_sandbox_planning_sample_1008A.json",
    "docs/audit/xiaojiao_provider_sandbox_planning_1008A_result.json",
    "docs/audit/xiaojiao_provider_sandbox_planning_1008A_report.md",
    "docs/audit_packages/xiaojiao_provider_sandbox_planning_1008A_manifest.json",
    "docs/audit_packages/xiaojiao_provider_sandbox_planning_1008A.zip",
]

def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    for rel in REQUIRED:
        p = root / rel
        if not p.exists():
            raise SystemExit(f"VALIDATION_FAILED: missing {rel}")

    result = load_json(root / "docs/audit/xiaojiao_provider_sandbox_planning_1008A_result.json")
    sample = load_json(root / "samples/xiaojiao_provider_sandbox_planning_1008A/provider_sandbox_planning_sample_1008A.json")
    manifest = load_json(root / "docs/audit_packages/xiaojiao_provider_sandbox_planning_1008A_manifest.json")

    if result.get("final_status") != FINAL_STATUS or not result.get("pass"):
        raise SystemExit("VALIDATION_FAILED: final_status/pass mismatch")
    if result.get("marker") != MARKER:
        raise SystemExit("VALIDATION_FAILED: marker mismatch")
    if result.get("next_stage") != NEXT_STAGE:
        raise SystemExit("VALIDATION_FAILED: next_stage mismatch")
    if sample.get("boundary", {}).get("provider_called") is not False:
        raise SystemExit("VALIDATION_FAILED: sample provider_called must be false")
    if sample.get("boundary", {}).get("model_called") is not False:
        raise SystemExit("VALIDATION_FAILED: sample model_called must be false")
    if sample.get("boundary", {}).get("api_key_configured") is not False:
        raise SystemExit("VALIDATION_FAILED: sample api_key_configured must be false")
    if sample.get("boundary", {}).get("teacher_review_required") is not True:
        raise SystemExit("VALIDATION_FAILED: teacher_review_required must be true")
    if sample.get("model_candidate_envelope_contract", {}).get("provider_called_in_this_stage") is not False:
        raise SystemExit("VALIDATION_FAILED: provider_called_in_this_stage must be false")
    tasks = sample.get("allowed_sandbox_tasks_for_next_stage") or []
    ids = {t.get("task_id") for t in tasks}
    if ids != {"generate_handout_candidate", "shorten_second_activity_candidate"}:
        raise SystemExit(f"VALIDATION_FAILED: allowed task ids mismatch: {ids}")
    for task in tasks:
        if task.get("expected_output") != "work_object_patch":
            raise SystemExit("VALIDATION_FAILED: expected_output must be work_object_patch")
        if task.get("teacher_review_required") is not True:
            raise SystemExit("VALIDATION_FAILED: every task must require teacher review")
        forbidden = set(task.get("forbidden_context") or [])
        if "full_chat_history" not in forbidden or "full_work_state_dump" not in forbidden:
            raise SystemExit("VALIDATION_FAILED: forbidden context missing full history/state")

    with zipfile.ZipFile(root / "docs/audit_packages/xiaojiao_provider_sandbox_planning_1008A.zip") as z:
        names = sorted(z.namelist())
    if names != sorted(manifest.get("entries") or []):
        raise SystemExit("VALIDATION_FAILED: zip entries differ from manifest")
    if manifest.get("manifest_minus_zip") != [] or manifest.get("zip_minus_manifest") != []:
        raise SystemExit("VALIDATION_FAILED: manifest diff not empty")
    print(MARKER)

if __name__ == "__main__":
    main()
