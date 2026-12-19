"""Unit tests for declarative mesh/attachment pairing validation gate."""

import unittest

from m2tw_linter.mesh_pairing import check_texture_bundle, check_unit_pairing, suggest_missing_pair_slots


class TestMeshPairingGate(unittest.TestCase):
    def test_sword_without_scabbard_warns_and_fails_in_strict(self) -> None:
        res = check_unit_pairing(["body_01", "head_01", "primaryactive_sword"])
        self.assertTrue(res["ok"])
        self.assertEqual(len(res["warnings"]), 1)
        self.assertEqual(res["warnings"][0]["rule_id"], "sword_requires_scabbard")

        strict_res = check_unit_pairing(["body_01", "primaryactive_sword"], strict=True)
        self.assertFalse(strict_res["ok"])
        self.assertEqual(len(strict_res["errors"]), 1)

    def test_sword_with_italian_or_russian_scabbard_passes(self) -> None:
        for scabbard in ("scabbard_01", "fodero_01", "nozhni_01", "sheath_01"):
            res = check_unit_pairing(["body_01", "dao_01", scabbard])
            self.assertTrue(res["ok"])
            self.assertEqual(res["missing_pairs"], [], f"Failed for {scabbard}")

    def test_bow_and_crossbow_require_ammo_container(self) -> None:
        bow_miss = check_unit_pairing(["body_01", "primaryactive_longbow"])
        self.assertEqual([w["rule_id"] for w in bow_miss["warnings"]], ["bow_requires_quiver"])
        bow_ok = check_unit_pairing(["body_01", "primaryactive_longbow", "quiver_01"])
        self.assertEqual(bow_ok["missing_pairs"], [])

        xbow_miss = check_unit_pairing(["body_01", "arbalest_01"])
        self.assertEqual([w["rule_id"] for w in xbow_miss["warnings"]], ["crossbow_requires_bolts"])
        xbow_ok = check_unit_pairing(["body_01", "arbalest_01", "bolts_01"])
        self.assertEqual(xbow_ok["missing_pairs"], [])

    def test_firearm_requires_holster_pouch_or_ramrod(self) -> None:
        miss = check_unit_pairing(["body_01", "musket_01"])
        self.assertEqual([w["rule_id"] for w in miss["warnings"]], ["firearm_requires_kit"])
        ok = check_unit_pairing(["body_01", "musket_01", "sumka_02"])
        self.assertEqual(ok["missing_pairs"], [])

    def test_mounted_unit_requires_stirrup_or_saddle(self) -> None:
        miss = check_unit_pairing(["body_01", "horse_body_01"], is_mounted=True)
        self.assertFalse(miss["ok"])
        self.assertEqual(miss["errors"][0]["rule_id"], "mounted_requires_tack")

        ok = check_unit_pairing(["body_01", "horse_body_01", "stirrup1"], is_mounted=True)
        self.assertTrue(ok["ok"])
        self.assertEqual(ok["errors"], [])

    def test_suggest_missing_pair_slots(self) -> None:
        sugs = suggest_missing_pair_slots(["body_01", "sword_01"], is_mounted=True)
        ids = {s["rule_id"] for s in sugs}
        self.assertEqual(ids, {"sword_requires_scabbard", "mounted_requires_tack"})
        req_map = {s["rule_id"]: s["required"] for s in sugs}
        self.assertTrue(req_map["mounted_requires_tack"])
        self.assertFalse(req_map["sword_requires_scabbard"])

    def test_texture_bundle_checks_atomic_pairing_and_uv_hash(self) -> None:
        ok = check_texture_bundle(
            {"diffuse_sha256": "aaa", "normal_sha256": "bbb", "att_sha256": "ccc", "att_normal_sha256": "ddd"},
            uses_attachment_slot=True,
            expect_normal=True,
            expect_att_normal=True,
            source_uv_hash="11112222",
            target_uv_hash="11112222",
        )
        self.assertTrue(ok["ok"])
        self.assertEqual(ok["warnings"], [])

        bad = check_texture_bundle(
            {"diffuse_sha256": "aaa"},
            uses_attachment_slot=True,
            expect_normal=True,
            source_uv_hash="11112222",
            target_uv_hash="99998888",
        )
        self.assertFalse(bad["ok"])
        err_ids = {e["rule_id"] for e in bad["errors"]}
        self.assertEqual(err_ids, {"missing_attachment_texture", "uv_hash_mismatch"})
        self.assertEqual([w["rule_id"] for w in bad["warnings"]], ["missing_normal_partner"])


if __name__ == "__main__":
    unittest.main()
