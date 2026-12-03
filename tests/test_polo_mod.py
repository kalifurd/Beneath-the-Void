import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import build_polo_mod as bp  # noqa: E402
import build_season as bs  # noqa: E402

TEXT = json.loads((ROOT / "expedition" / "text" / "en.json").read_text("utf-8"))
LOGS = json.loads((ROOT / "expedition" / "text" / "polo_logs.json").read_text("utf-8"))
SEASON = json.loads((ROOT / "expedition" / "season.json").read_text("utf-8"))
TEMPLATE = json.loads((ROOT / "tests" / "fixtures" / "mini_template.json").read_text("utf-8"))
VANILLA = bp.find_vanilla(ROOT / "tests" / "fixtures" / "vanilla")


class PoloModTests(unittest.TestCase):
    def setUp(self):
        self.res = bp.build(VANILLA, TEXT, LOGS)

    def test_four_logs_match_season_rewards(self):
        rewards = [m["reward"] for st in SEASON["stages"] for m in st["milestones"]
                   if m.get("reward", "").startswith("R_BTV_LOG")]
        self.assertEqual(rewards, [l["reward"] for l in LOGS["logs"]])

    def test_every_season_key_has_loc(self):
        cache, _ = bs.build(TEMPLATE, SEASON, TEXT, profile="full", text_mode="keys", allow_todo=True,
                            mod_rewards=True)
        keys = set(self.res["strings"])
        used = set()

        def walk(o):
            if isinstance(o, dict):
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
            elif isinstance(o, str) and o.startswith("^BTV_") and not o.startswith("^BTV_R_"):
                used.add(o[1:])
        walk(cache)
        self.assertTrue(used)
        self.assertEqual(sorted(used - keys), [])

    def test_long_text_used(self):
        self.assertEqual(self.res["strings"]["BTV_SEASON_DESC"], TEXT["BTV_SEASON_DESC_LONG"])
        self.assertEqual(self.res["strings"]["BTV_P1M1_T_U"], TEXT["BTV_P1M1_T"].upper())

    def test_adds_new_ids_only(self):
        lua = self.res["lua"]
        for lg in LOGS["logs"]:
            self.assertIn(f'value="{lg["reward"]}"', lua)
            self.assertIn(f'value="{lg["product"]}"', lua)
        self.assertNotIn("S15_", lua)
        self.assertNotIn("GOT_S15_BOT", lua)
        self.assertNotIn("GcRewardMissionMessage", lua)
        self.assertNotIn("UnlockSeasonReward", lua)
        self.assertNotIn("RS_S15", lua)

    def test_base_computer_recipe_reward(self):
        lua = self.res["lua"]
        self.assertIn('_id="R_BTV_BASE"', lua)
        self.assertNotIn('_id="BASE_FLAG"', lua)
        self.assertIn('<Property name="ID" value="BASE_FLAG" />', lua)

    def test_reward_references_own_product(self):
        lua = self.res["lua"]
        self.assertIn('<Property name="ID" value="BTV_POLO_LOG2" />', lua)

    def test_loc_text_is_escaped_and_applied_to_all_languages(self):
        loc = bp.clone_loc_entry(VANILLA["loc"][VANILLA["loc"].index("<Property name=\"Table\" value=\"Tk"):], "K", 'a "b" & <c>')
        self.assertEqual(loc.count("a &quot;b&quot; &amp; &lt;c&gt;"), 3)

    def test_schema_drift_is_reported(self):
        bad = dict(VANILLA, reward=VANILLA["reward"].replace("R_S15_MESSAGE1", "R_GONE"))
        with self.assertRaises(bp.ModError):
            bp.build(bad, TEXT, LOGS)

    def test_balanced_blocks(self):
        for xml in VANILLA.values():
            bp.all_blocks(xml)


class PoloRewardGateTests(unittest.TestCase):
    def test_default_build_has_no_rewards(self):
        cache, _ = bs.build(TEMPLATE, SEASON, TEXT, profile="full", allow_todo=True)
        for st in cache["Stages"]:
            for m in st["Milestones"]:
                self.assertEqual(m["Reward"], "^")

    def test_polo_rewards_only_where_declared(self):
        cache, _ = bs.build(TEMPLATE, SEASON, TEXT, profile="full", allow_todo=True, mod_rewards=True)
        got = [(m["Mission"], m["Reward"]) for st in cache["Stages"] for m in st["Milestones"] if m["Reward"] != "^"]
        self.assertEqual(got, [("^FIND_SHIP", "^R_BTV_BASE"), ("^STAGE2", "^R_BTV_LOG1"), ("^STAGE3", "^R_BTV_LOG2"),
                               ("^STAGE4", "^R_BTV_LOG3"), ("^STAGE5", "^R_BTV_LOG4")])
        self.assertEqual(cache["FinalReward"], "^")

    def test_official_reward_still_blocked_with_polo_flag(self):
        cache, _ = bs.build(TEMPLATE, SEASON, TEXT, mod_rewards=True)
        cache["Stages"][0]["Milestones"][0]["Reward"] = "^RS_S15_PHASE1"
        with self.assertRaises(bs.BuildError):
            bs.check_rewards(cache, allow_mod=True)
        cache["Stages"][0]["Milestones"][0]["Reward"] = "^R_BTV_LOG1"
        cache["FinalReward"] = "^R_BTV_LOG1"
        with self.assertRaises(bs.BuildError):
            bs.check_rewards(cache, allow_mod=True)


if __name__ == "__main__":
    unittest.main()
