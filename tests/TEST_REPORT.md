# M2EX-Mod-Factory Test Report

- **Timestamp (UTC)**: `2026-12-06T07:26:38.359182+00:00`
- **Environment**: `Linux 7.3.5-arch1-1 (x86_64)` | Python `3.14.10`
- **Result**: `PASS` (55/55 passed, 0 skipped, 0 failed, 0 errors in `1.934s`)

| Test Case | Status | Detail |
| :--- | :---: | :--- |
| `test_asset_domain_registry.TestAssetDomainRegistry.test_domain_and_db_classification` | **PASS** |  |
| `test_asset_domain_registry.TestAssetDomainRegistry.test_override_reconstruct_and_api_guard` | **PASS** |  |
| `test_campaign_collab_history.TestCampaignCollabHistory.test_campaign_history_api_multi_user_rbac` | **PASS** |  |
| `test_campaign_collab_history.TestCampaignCollabHistory.test_campaign_history_api_single_user_and_demo_guard` | **PASS** |  |
| `test_campaign_collab_history.TestCampaignCollabHistory.test_campaign_html_contains_history_controls` | **PASS** |  |
| `test_campaign_collab_history.TestCampaignCollabHistory.test_runtime_db_campaign_block_history_lifecycle` | **PASS** |  |
| `test_city_scene_viewport.TestCitySceneViewport.test_api_city_scene_endpoint_and_db_sha_resolution` | **PASS** |  |
| `test_city_scene_viewport.TestCitySceneViewport.test_build_city_scene_from_world_pkg_and_building_battle` | **PASS** |  |
| `test_city_scene_viewport.TestCitySceneViewport.test_buildings_html_wired_for_city_scene_viewport` | **PASS** |  |
| `test_city_scene_viewport.TestCitySceneViewport.test_graceful_fallback_when_optional_files_absent` | **PASS** |  |
| `test_cook_pipeline.TestCookPipeline.test_index_html_has_cook_modal_and_button` | **PASS** |  |
| `test_cook_pipeline.TestCookPipeline.test_missing_unit_cards_and_texts_detection` | **PASS** |  |
| `test_cook_pipeline.TestCookPipeline.test_one_click_cook_and_router_endpoints` | **PASS** |  |
| `test_cook_pipeline.TestCookPipeline.test_semantic_diff_aggregates_units_ui_art_and_asset_domains` | **PASS** |  |
| `test_core_config_and_cas.TestCoreConfigAndCAS.test_case_insensitive_path_and_unit_card_isolation` | **PASS** |  |
| `test_core_config_and_cas.TestCoreConfigAndCAS.test_factory_config_relative_paths_resolve_against_config_dir` | **PASS** |  |
| `test_core_config_and_cas.TestCoreConfigAndCAS.test_utf16le_crlf_and_runtime_db_mesh_tags` | **PASS** |  |
| `test_emblem_transform.TestEmblemTransform.test_api_texture_stamp_emblem_accepts_transform_params` | **PASS** |  |
| `test_emblem_transform.TestEmblemTransform.test_flip_then_rotate_order` | **PASS** |  |
| `test_emblem_transform.TestEmblemTransform.test_flip_x_and_flip_y` | **PASS** |  |
| `test_emblem_transform.TestEmblemTransform.test_rotate_90_clockwise_and_expand` | **PASS** |  |
| `test_emblem_transform.TestEmblemTransform.test_texture_painter_html_has_transform_controls` | **PASS** |  |
| `test_indexer_db_and_parsers.TestIndexerDBAndParsers.test_db_schema_and_asset_classification` | **PASS** |  |
| `test_indexer_db_and_parsers.TestIndexerDBAndParsers.test_ingest_and_bit_for_bit_reconstruct` | **PASS** |  |
| `test_indexer_db_and_parsers.TestIndexerDBAndParsers.test_m2tw_script_parser_roundtrip` | **PASS** |  |
| `test_linter_and_orchestrator.TestLinterAndOrchestrator.test_install_unit_cards_checks_unit_cards_and_media_objects` | **PASS** |  |
| `test_linter_and_orchestrator.TestLinterAndOrchestrator.test_linter_detects_bad_utf16_and_passes_clean_mod` | **PASS** |  |
| `test_linter_and_orchestrator.TestLinterAndOrchestrator.test_linter_detects_strings_bin_shadowing_and_missing_unit_keys` | **PASS** |  |
| `test_linter_and_orchestrator.TestLinterAndOrchestrator.test_logistics_and_mongol_simulators` | **PASS** |  |
| `test_mesh_modeldb_and_atlas.TestMeshModelDBAndAtlas.test_emblem_uv_overlap_detection` | **PASS** |  |
| `test_mesh_modeldb_and_atlas.TestMeshModelDBAndAtlas.test_modeldb_roundtrip_and_length_prefix` | **PASS** |  |
| `test_mesh_modeldb_and_atlas.TestMeshModelDBAndAtlas.test_studio_tga_unit_card_and_eligibility` | **PASS** |  |
| `test_paperdoll_recipe_binding.TestPaperdollRecipeBinding.test_emblem_stamp_and_per_faction_texture_mode` | **PASS** |  |
| `test_paperdoll_recipe_binding.TestPaperdollRecipeBinding.test_faction_texture_auto_match_and_synthesis` | **PASS** |  |
| `test_paperdoll_recipe_binding.TestPaperdollRecipeBinding.test_interactive_flood_recolor_api_and_page` | **PASS** |  |
| `test_paperdoll_recipe_binding.TestPaperdollRecipeBinding.test_runtime_db_recipe_crud_and_api_bind` | **PASS** |  |
| `test_paperdoll_recipe_binding.TestPaperdollRecipeBinding.test_stub_first_recipe_and_building_categories` | **PASS** |  |
| `test_remaining_parsers.TestRemainingParsers.test_campaign_ai_db_xml_parse_json_and_roundtrip` | **PASS** |  |
| `test_remaining_parsers.TestRemainingParsers.test_engines_parse_json_and_roundtrip` | **PASS** |  |
| `test_remaining_parsers.TestRemainingParsers.test_formations_parse_json_and_roundtrip` | **PASS** |  |
| `test_remaining_parsers.TestRemainingParsers.test_historic_events_parse_json_and_roundtrip` | **PASS** |  |
| `test_remaining_parsers.TestRemainingParsers.test_projectile_parse_json_and_roundtrip` | **PASS** |  |
| `test_traits_ancillaries_parsers.TestTraitsAndAncillariesParsers.test_ancillaries_file_roundtrip_and_edge_cases` | **PASS** |  |
| `test_traits_ancillaries_parsers.TestTraitsAndAncillariesParsers.test_ancillaries_parse_json_and_roundtrip` | **PASS** |  |
| `test_traits_ancillaries_parsers.TestTraitsAndAncillariesParsers.test_character_traits_file_roundtrip` | **PASS** |  |
| `test_traits_ancillaries_parsers.TestTraitsAndAncillariesParsers.test_character_traits_parse_json_and_roundtrip` | **PASS** |  |
| `test_ui_art_registry.TestUIArtRegistry.test_classify_ui_art_category_and_exclusions` | **PASS** |  |
| `test_ui_art_registry.TestUIArtRegistry.test_mod_exporter_roundtrip_with_ui_art_overrides` | **PASS** |  |
| `test_ui_art_registry.TestUIArtRegistry.test_registry_overrides_and_reconstruction` | **PASS** |  |
| `test_ui_art_registry.TestUIArtRegistry.test_ui_art_crop_override_and_page` | **PASS** |  |
| `test_ui_art_registry.TestUIArtRegistry.test_web_api_ui_art_endpoints_and_demo_guard` | **PASS** |  |
| `test_web_api_and_deployment.TestWebAPIAndDeployment.test_cli_build_parser_succeeds_on_python314` | **PASS** |  |
| `test_web_api_and_deployment.TestWebAPIAndDeployment.test_demo_mode_allows_asset_free_recipe_zip_and_blocks_mutations` | **PASS** |  |
| `test_web_api_and_deployment.TestWebAPIAndDeployment.test_docker_and_ui_files_exist` | **PASS** |  |
| `test_web_api_and_deployment.TestWebAPIAndDeployment.test_voice_api_and_tts_command` | **PASS** |  |
