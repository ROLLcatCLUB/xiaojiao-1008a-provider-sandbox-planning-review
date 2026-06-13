# Xiaojiao 1008A Provider Sandbox Planning Review

```text
stage=1008A_PROVIDER_SANDBOX_PLANNING
decision=PENDING_REVIEW
final_status=XIAOJIAO_PROVIDER_SANDBOX_PLANNING_PASS
next_stage=1008B_PROVIDER_SANDBOX_HANDOUT_AND_SECTION_PATCH_PENDING_REVIEW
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
ZIP_ENTRY_COUNT=7
ZIP_SHA256=52463984AAC562D4DDCA7CD31490DF7B3B6F59AEA4345CE024F851472E386818
manifest_minus_zip=[]
zip_minus_manifest=[]
```

## Boundary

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

## Caveat

This is planning-only. It does not enter provider sandbox, configure API keys, call models, write database, write memory, write Feishu, create formal exports, switch the default route, or modify frontend/backend runtime.
