"""Cohesive sub-modules extracted from orchestrator.mod_exporter."""

from .copyright import (
    _collect_spec_copyright_manifest,
    audit_mod_spec,
    build_copyright_entry,
    infer_source_tier,
    write_copyright_manifest,
)
from .gates import (
    _SQUIRREL_PHASE_RULES,
    _extract_squirrel_handler_body,
    _run_generator_lint_gate,
    verify_edu_modeldb_refs,
    verify_faction_and_tag_switch_outputs,
    verify_squirrel_phase_safety,
    verify_squirrel_scripts,
)
from .serializers import (
    _len_str,
    _patch_descr_sounds_accents,
    _sanitize_descr_strat_doc,
    _serialize_edu_doc,
    _serialize_modeldb_doc,
    _strip_edu_comments,
)
from .vault_io import (
    _read_vault_bytes,
    _read_vault_text,
    _resolve_region_settlement_tiles,
    _strip_data_prefix,
)

__all__ = [
    '_SQUIRREL_PHASE_RULES',
    '_collect_spec_copyright_manifest',
    '_extract_squirrel_handler_body',
    '_len_str',
    '_patch_descr_sounds_accents',
    '_read_vault_bytes',
    '_read_vault_text',
    '_resolve_region_settlement_tiles',
    '_run_generator_lint_gate',
    '_sanitize_descr_strat_doc',
    '_serialize_edu_doc',
    '_serialize_modeldb_doc',
    '_strip_data_prefix',
    '_strip_edu_comments',
    'audit_mod_spec',
    'build_copyright_entry',
    'infer_source_tier',
    'verify_edu_modeldb_refs',
    'verify_faction_and_tag_switch_outputs',
    'verify_squirrel_phase_safety',
    'verify_squirrel_scripts',
    'write_copyright_manifest',
]
