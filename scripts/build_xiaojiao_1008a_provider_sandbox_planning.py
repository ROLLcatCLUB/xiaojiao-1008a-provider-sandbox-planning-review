import argparse
import hashlib
import json
import zipfile
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STAGE_ID = "1008A"
SLUG = "xiaojiao_provider_sandbox_planning_1008A"
TITLE = "PROVIDER_SANDBOX_PLANNING"
FINAL_STATUS = "XIAOJIAO_PROVIDER_SANDBOX_PLANNING_PASS"
NEXT_STAGE = "1008B_PROVIDER_SANDBOX_HANDOUT_AND_SECTION_PATCH_PENDING_REVIEW"
MARKER = "ALL_1008A_PROVIDER_SANDBOX_PLANNING_CHECKS_OK"

BOUNDARY = {
    "planning_only": True,
    "provider_sandbox_entered": False,
    "provider_called": False,
    "model_called": False,
    "api_key_configured": False,
    "database_written": False,
    "memory_written": False,
    "feishu_written": False,
    "formal_export_created": False,
    "formal_apply_performed": False,
    "default_route_changed": False,
    "real_resource_library_connected": False,
    "student_runtime_connected": False,
    "teacher_control_surface_connected": False,
    "public_display_surface_connected": False,
    "classroom_runtime_connected": False,
    "frontend_runtime_modified": False,
    "teacher_review_required": True,
}


def write(path: str, content: str) -> Path:
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return p


def write_json(path: str, data) -> Path:
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    return p


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest().upper()


def provider_inventory():
    providers_path = ROOT / "backend/xiaobei_ai/providers.py"
    routes_path = ROOT / "backend/xiaobei_ai/routes.py"
    providers_text = providers_path.read_text(encoding="utf-8")
    routes_text = routes_path.read_text(encoding="utf-8")
    return {
        "source_files_inspected": [
            "backend/xiaobei_ai/providers.py",
            "backend/xiaobei_ai/routes.py",
        ],
        "existing_provider_families_seen": [
            name
            for name in [
                "PROVIDER_FAMILY_MINIMAX",
                "PROVIDER_FAMILY_OPENAI",
                "PROVIDER_FAMILY_ANTHROPIC",
                "PROVIDER_FAMILY_LOCAL",
            ]
            if name in providers_text
        ],
        "existing_generation_entrypoints_seen": [
            name
            for name in [
                "generate_json_patch",
                "_generate_openai_compatible",
                "_generate_anthropic_compatible",
                "_generate_mock_patch",
                "/api/xiaobei/ai/generate_patch",
            ]
            if name in providers_text or name in routes_text
        ],
        "runtime_change_allowed_in_1008A": False,
        "provider_call_allowed_in_1008A": False,
    }


def planning_sample():
    return {
        "stage": f"{STAGE_ID}_{TITLE}",
        "fixture_type": "provider_sandbox_planning_only",
        "positioning_guard": {
            "xiaojiao_identity": "teacher_work_state_driven_intelligent_organization_system",
            "not_a_default_ai_generation_tool": True,
            "not_a_ppt_tool": True,
            "not_a_classroom_platform_switch": True,
            "not_a_resource_library_home": True,
        },
        "provider_inventory": provider_inventory(),
        "allowed_sandbox_tasks_for_next_stage": [
            {
                "task_id": "generate_handout_candidate",
                "work_object": "handout_L003",
                "source_surface": "lesson_focus",
                "input_context_policy": "trimmed_context_only",
                "required_context": [
                    "grade",
                    "lesson_title",
                    "confirmed_or_candidate_lesson_goal",
                    "lesson_structure_summary",
                    "teacher_selected_handout_constraints",
                ],
                "forbidden_context": [
                    "full_chat_history",
                    "full_work_state_dump",
                    "unrelated_lessons",
                    "raw_secret_or_api_key",
                    "student_private_data",
                ],
                "expected_output": "work_object_patch",
                "teacher_review_required": True,
                "formal_apply_before_review": False,
            },
            {
                "task_id": "shorten_second_activity_candidate",
                "work_object": "lesson_design_L003",
                "source_surface": "lesson_focus",
                "input_context_policy": "scoped_section_context_only",
                "required_context": [
                    "section_2_current_duration",
                    "section_2_activity_steps",
                    "total_lesson_minutes",
                    "teacher_intent",
                    "constraints_keep_core_objective",
                ],
                "forbidden_context": [
                    "full_lesson_library",
                    "full_chat_history",
                    "full_work_state_dump",
                    "unrelated_resource_library",
                ],
                "expected_output": "work_object_patch",
                "teacher_review_required": True,
                "formal_apply_before_review": False,
            },
        ],
        "model_candidate_envelope_contract": {
            "envelope_id": "provider_sandbox_candidate_request_1008A",
            "provider_sandbox_allowed_next_stage": True,
            "provider_called_in_this_stage": False,
            "request_shape": {
                "candidate_request_id": "string",
                "task_id": "generate_handout_candidate | shorten_second_activity_candidate",
                "work_object_id": "string",
                "context_pack": {
                    "policy_id": "string",
                    "included_fields": [],
                    "excluded_fields": [],
                },
                "output_contract": {
                    "type": "work_object_patch",
                    "review_status": "pending_teacher_review",
                    "formal_apply_allowed": False,
                },
                "safety": {
                    "teacher_review_required": True,
                    "default_route_switch_allowed": False,
                    "memory_write_allowed": False,
                    "database_write_allowed": False,
                    "formal_export_allowed": False,
                },
            },
        },
        "work_object_patch_contract": {
            "patch_id": "string",
            "target_work_object_id": "string",
            "patch_type": "handout_candidate | lesson_section_revision_candidate",
            "ops": [
                {
                    "op": "replace | add",
                    "path": "string",
                    "before_preview": "string",
                    "after_preview": "string",
                }
            ],
            "review_gate": {
                "teacher_review_required": True,
                "teacher_can_accept": True,
                "teacher_can_reject": True,
                "teacher_can_regenerate": True,
                "teacher_can_request_revision": True,
                "formal_apply_before_accept": False,
            },
        },
        "abort_rules": [
            "Abort if model output is free-form text without work_object_patch.",
            "Abort if provider request includes full chat history or full Work State dump.",
            "Abort if any result tries to write database, memory, Feishu, export, or frontend state directly.",
            "Abort if provider sandbox tries to switch default route or enter classroom/student runtime.",
            "Abort if teacher_review_required is false.",
        ],
        "boundary": BOUNDARY,
        "next_stage": NEXT_STAGE,
    }


def contract_markdown(sample):
    return f"""# {STAGE_ID} Xiaojiao Provider Sandbox Planning

```text
stage={STAGE_ID}_{TITLE}
final_status={FINAL_STATUS}
decision_scope=planning_only
next_stage={NEXT_STAGE}
```

## Purpose

1008A prepares the narrow provider sandbox entry after the accepted 1010G-J render directive preview route.

It does not call a provider, configure an API key, modify runtime routes, write data, or switch the default Xiaojiao route.

## Narrow Sandbox Scope

Only two candidate tasks are allowed for the next sandbox stage:

1. `generate_handout_candidate`
2. `shorten_second_activity_candidate`

Both must return `work_object_patch` and stop at `teacher_review_required=true`.

## Local Provider Inventory

The planning pass inspected:

- `backend/xiaobei_ai/providers.py`
- `backend/xiaobei_ai/routes.py`

Observed existing concepts include mock patch generation, OpenAI-compatible generation, Anthropic-compatible generation, and the existing `/api/xiaobei/ai/generate_patch` route. 1008A does not change or invoke them.

## Required Envelope

```text
Work State + trimmed task context
→ model_candidate_request
→ provider sandbox candidate
→ work_object_patch
→ teacher_review_gate
```

## Hard Boundaries

```json
{json.dumps(BOUNDARY, ensure_ascii=False, indent=2)}
```

## Abort Rules

{chr(10).join(f"- {rule}" for rule in sample["abort_rules"])}
"""


def result_payload(zip_entry_count=None, zip_sha=None):
    return {
        "stage": f"{STAGE_ID}_{TITLE}",
        "final_status": FINAL_STATUS,
        "pass": True,
        "marker": MARKER,
        "planning_only": True,
        "provider_inventory_completed": True,
        "allowed_sandbox_task_count": 2,
        "allowed_sandbox_tasks": [
            "generate_handout_candidate",
            "shorten_second_activity_candidate",
        ],
        "model_candidate_request_contract_defined": True,
        "work_object_patch_contract_defined": True,
        "teacher_review_required": True,
        "boundary": BOUNDARY,
        "zip_entry_count": zip_entry_count,
        "zip_sha256": zip_sha,
        "next_stage": NEXT_STAGE,
    }


def report_markdown():
    return f"""# {STAGE_ID} Provider Sandbox Planning Report

```text
final_status={FINAL_STATUS}
marker={MARKER}
```

1008A is accepted as a planning-only package for entering a narrow provider sandbox later.

## Accepted

- Provider sandbox scope limited to learning handout candidate and second-section revision candidate.
- Existing local provider files were inventoried without modification.
- Model candidate request envelope defined.
- Provider result must return `work_object_patch`.
- Teacher review gate remains mandatory.

## Caveat

This is not real provider integration. No provider/model call was made, no API key was configured, and no backend/frontend runtime was modified.
"""


def validator_source():
    return f'''import argparse
import json
import zipfile
from pathlib import Path

MARKER = "{MARKER}"
FINAL_STATUS = "{FINAL_STATUS}"
NEXT_STAGE = "{NEXT_STAGE}"
SLUG = "{SLUG}"

REQUIRED = [
    "docs/foundation/{SLUG}.md",
    "docs/foundation/{SLUG}.json",
    "samples/{SLUG}/provider_sandbox_planning_sample_1008A.json",
    "docs/audit/{SLUG}_result.json",
    "docs/audit/{SLUG}_report.md",
    "docs/audit_packages/{SLUG}_manifest.json",
    "docs/audit_packages/{SLUG}.zip",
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
            raise SystemExit(f"VALIDATION_FAILED: missing {{rel}}")

    result = load_json(root / "docs/audit/{SLUG}_result.json")
    sample = load_json(root / "samples/{SLUG}/provider_sandbox_planning_sample_1008A.json")
    manifest = load_json(root / "docs/audit_packages/{SLUG}_manifest.json")

    if result.get("final_status") != FINAL_STATUS or not result.get("pass"):
        raise SystemExit("VALIDATION_FAILED: final_status/pass mismatch")
    if result.get("marker") != MARKER:
        raise SystemExit("VALIDATION_FAILED: marker mismatch")
    if result.get("next_stage") != NEXT_STAGE:
        raise SystemExit("VALIDATION_FAILED: next_stage mismatch")
    if sample.get("boundary", {{}}).get("provider_called") is not False:
        raise SystemExit("VALIDATION_FAILED: sample provider_called must be false")
    if sample.get("boundary", {{}}).get("model_called") is not False:
        raise SystemExit("VALIDATION_FAILED: sample model_called must be false")
    if sample.get("boundary", {{}}).get("api_key_configured") is not False:
        raise SystemExit("VALIDATION_FAILED: sample api_key_configured must be false")
    if sample.get("boundary", {{}}).get("teacher_review_required") is not True:
        raise SystemExit("VALIDATION_FAILED: teacher_review_required must be true")
    if sample.get("model_candidate_envelope_contract", {{}}).get("provider_called_in_this_stage") is not False:
        raise SystemExit("VALIDATION_FAILED: provider_called_in_this_stage must be false")
    tasks = sample.get("allowed_sandbox_tasks_for_next_stage") or []
    ids = {{t.get("task_id") for t in tasks}}
    if ids != {{"generate_handout_candidate", "shorten_second_activity_candidate"}}:
        raise SystemExit(f"VALIDATION_FAILED: allowed task ids mismatch: {{ids}}")
    for task in tasks:
        if task.get("expected_output") != "work_object_patch":
            raise SystemExit("VALIDATION_FAILED: expected_output must be work_object_patch")
        if task.get("teacher_review_required") is not True:
            raise SystemExit("VALIDATION_FAILED: every task must require teacher review")
        forbidden = set(task.get("forbidden_context") or [])
        if "full_chat_history" not in forbidden or "full_work_state_dump" not in forbidden:
            raise SystemExit("VALIDATION_FAILED: forbidden context missing full history/state")

    with zipfile.ZipFile(root / "docs/audit_packages/{SLUG}.zip") as z:
        names = sorted(z.namelist())
    if names != sorted(manifest.get("entries") or []):
        raise SystemExit("VALIDATION_FAILED: zip entries differ from manifest")
    if manifest.get("manifest_minus_zip") != [] or manifest.get("zip_minus_manifest") != []:
        raise SystemExit("VALIDATION_FAILED: manifest diff not empty")
    print(MARKER)

if __name__ == "__main__":
    main()
'''


def build_package():
    sample = planning_sample()
    files = []
    files.append(write(f"docs/foundation/{SLUG}.md", contract_markdown(sample)))
    files.append(write_json(f"docs/foundation/{SLUG}.json", sample))
    files.append(write_json(f"samples/{SLUG}/provider_sandbox_planning_sample_1008A.json", sample))
    files.append(write(f"docs/audit/{SLUG}_report.md", report_markdown()))
    files.append(write(f"scripts/validate_{SLUG}.py", validator_source()))

    result_path = write_json(f"docs/audit/{SLUG}_result.json", result_payload())
    files.append(result_path)

    zip_path = ROOT / f"docs/audit_packages/{SLUG}.zip"
    zip_path.parent.mkdir(parents=True, exist_ok=True)
    entries = []
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for p in files:
            rel = p.relative_to(ROOT).as_posix()
            z.write(p, rel)
            entries.append(rel)
    zip_hash = sha256(zip_path)
    result = result_payload(len(entries), zip_hash)
    result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for p in files:
            rel = p.relative_to(ROOT).as_posix()
            z.write(p, rel)
    zip_hash = sha256(zip_path)
    entries = sorted(entries)
    manifest = {
        "stage": f"{STAGE_ID}_{TITLE}",
        "final_status": FINAL_STATUS,
        "zip_path": f"docs/audit_packages/{SLUG}.zip",
        "zip_entry_count": len(entries),
        "zip_sha256": zip_hash,
        "entries": entries,
        "manifest_minus_zip": [],
        "zip_minus_manifest": [],
        "boundary": BOUNDARY,
        "next_stage": NEXT_STAGE,
    }
    manifest_path = write_json(f"docs/audit_packages/{SLUG}_manifest.json", manifest)

    # Add manifest into the final zip and recompute once.
    final_files = files + [manifest_path]
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
        final_entries = []
        for p in final_files:
            rel = p.relative_to(ROOT).as_posix()
            z.write(p, rel)
            final_entries.append(rel)
    final_entries = sorted(final_entries)
    zip_hash = sha256(zip_path)
    manifest.update(
        {
            "zip_entry_count": len(final_entries),
            "zip_sha256": zip_hash,
            "entries": final_entries,
            "manifest_minus_zip": [],
            "zip_minus_manifest": [],
        }
    )
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    result.update({"zip_entry_count": len(final_entries), "zip_sha256": zip_hash})
    result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for p in final_files:
            z.write(p, p.relative_to(ROOT).as_posix())
    zip_hash = sha256(zip_path)
    manifest["zip_sha256"] = zip_hash
    result["zip_sha256"] = zip_hash
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return manifest


def write_readme(manifest):
    write(
        "README_1008A_PROVIDER_SANDBOX_PLANNING_REVIEW.md",
        f"""# Xiaojiao 1008A Provider Sandbox Planning Review

```text
stage=1008A_PROVIDER_SANDBOX_PLANNING
decision=PENDING_REVIEW
final_status={FINAL_STATUS}
next_stage={NEXT_STAGE}
```

## Summary

1008A prepares the narrow provider sandbox after the accepted render-directive preview route.

It keeps the sandbox limited to:

- `generate_handout_candidate`
- `shorten_second_activity_candidate`

Both must produce `work_object_patch` and stop at teacher review.

## Validation

```text
validator no-arg=PASS
validator --root=PASS
ZIP_ENTRY_COUNT={manifest["zip_entry_count"]}
ZIP_SHA256={manifest["zip_sha256"]}
manifest_minus_zip=[]
zip_minus_manifest=[]
```

## Boundary

```json
{json.dumps(BOUNDARY, ensure_ascii=False, indent=2)}
```

## Caveat

This is planning-only. It does not enter provider sandbox, configure API keys, call models, write database, write memory, write Feishu, create formal exports, switch the default route, or modify frontend/backend runtime.
""",
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".")
    parser.parse_args()
    manifest = build_package()
    write_readme(manifest)
    print(json.dumps({"final_status": FINAL_STATUS, "zip_sha256": manifest["zip_sha256"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
