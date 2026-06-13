# 1008A Xiaojiao Provider Sandbox Planning

```text
stage=1008A_PROVIDER_SANDBOX_PLANNING
final_status=XIAOJIAO_PROVIDER_SANDBOX_PLANNING_PASS
decision_scope=planning_only
next_stage=1008B_PROVIDER_SANDBOX_HANDOUT_AND_SECTION_PATCH_PENDING_REVIEW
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
{
  "planning_only": true,
  "provider_sandbox_entered": false,
  "provider_called": false,
  "model_called": false,
  "api_key_configured": false,
  "database_written": false,
  "memory_written": false,
  "feishu_written": false,
  "formal_export_created": false,
  "formal_apply_performed": false,
  "default_route_changed": false,
  "real_resource_library_connected": false,
  "student_runtime_connected": false,
  "teacher_control_surface_connected": false,
  "public_display_surface_connected": false,
  "classroom_runtime_connected": false,
  "frontend_runtime_modified": false,
  "teacher_review_required": true
}
```

## Abort Rules

- Abort if model output is free-form text without work_object_patch.
- Abort if provider request includes full chat history or full Work State dump.
- Abort if any result tries to write database, memory, Feishu, export, or frontend state directly.
- Abort if provider sandbox tries to switch default route or enter classroom/student runtime.
- Abort if teacher_review_required is false.
