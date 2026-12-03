#!/usr/bin/env python3
"""Generate the Gate 3 "BTV Polo" data mod (AMUMSS script) from our text and log files.

What the mod adds to the game data:
  1. Loc strings (LANGUAGE/NMS_LOC1_ENGLISH + USENGLISH): every BTV_* key from
     expedition/text/en.json at full length (the *_LONG text when it exists), plus the
     _U upper-case variants the season titles use, plus the Polo log names/descriptions.
  2. Products BTV_POLO_LOGn: readable log items, cloned from the vanilla Aquarius log item.
  3. Rewards R_BTV_LOGn: clones of the vanilla R_S15_MESSAGE1 reward that give the product
     (the mission-message part is removed so no Aquarius mission is touched).

Why clone from the game's own files: the product/reward XML schema changes between game
versions. Cloning the 7.15 entries, then rewriting IDs and text keys, keeps every other
field correct by construction. So the generator needs the DECOMPILED vanilla tables.

Steps (on the PC, see native-mods/btv-polo/README.md):
  1. Decompile with MBINCompiler:
       LANGUAGE/NMS_LOC1_ENGLISH.MBIN
       METADATA/REALITY/TABLES/NMS_REALITY_GCPRODUCTTABLE.MBIN
       METADATA/REALITY/TABLES/REWARDTABLE.MBIN
     into one folder (any layout; files are found by name, case-insensitive, .MXML).
  2. python3 tools/build_polo_mod.py --vanilla-dir <folder>
  3. Run AMUMSS on native-mods/btv-polo/build/ScriptBTVPolo.lua to make BTV_Polo.pak.

Safety: only adds new IDs (BTV_*, R_BTV_*). Nothing vanilla is edited or removed.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TEXT = ROOT / "expedition" / "text" / "en.json"
DEFAULT_LOGS = ROOT / "expedition" / "text" / "polo_logs.json"
DEFAULT_OUT = ROOT / "native-mods" / "btv-polo" / "build"

VANILLA_PRODUCT_ID = "S15_MESSAGE1"
VANILLA_REWARD_ID = "R_S15_MESSAGE1"
MISSION_MESSAGE_TYPE = "GcRewardMissionMessage"
# Blueprint rewards cloned from a vanilla entry that teaches exactly that recipe.
RECIPE_REWARDS = {"R_BTV_BASE": "BASE_FLAG"}  # Base Computer

FILES = {
    "loc": "NMS_LOC1_ENGLISH.MXML",
    "product": "NMS_REALITY_GCPRODUCTTABLE.MXML",
    "reward": "REWARDTABLE.MXML",
}
LOC_TARGETS = ["LANGUAGE/NMS_LOC1_ENGLISH.MBIN", "LANGUAGE/NMS_LOC1_USENGLISH.MBIN"]
PRODUCT_TARGET = "METADATA/REALITY/TABLES/NMS_REALITY_GCPRODUCTTABLE.MBIN"
REWARD_TARGET = "METADATA/REALITY/TABLES/REWARDTABLE.MBIN"


class ModError(Exception):
    pass


# ---------------------------------------------------------------- XML block helpers
_TAG = re.compile(r"<(/?)Property\b([^>]*?)(/?)>")


def all_blocks(xml: str) -> list[tuple[int, int, str | None]]:
    """(start, end, value) for every non-self-closing <Property> element."""
    stack: list[tuple[int, str | None]] = []
    out = []
    for m in _TAG.finditer(xml):
        closing, attrs, selfclosing = m.groups()
        if closing:
            if not stack:
                raise ModError("unbalanced </Property> in XML")
            start, val = stack.pop()
            out.append((start, m.end(), val))
        elif not selfclosing:
            v = re.search(r'\bvalue="([^"]*)"', attrs)
            stack.append((m.start(), v.group(1) if v else None))
    if stack:
        raise ModError("unbalanced <Property> in XML")
    return out


def find_entry(xml: str, id_name: str, id_value: str, what: str) -> tuple[int, int]:
    """Span of the element whose direct child is <Property name=id_name value=id_value/>."""
    pat = re.compile(r'<Property\s+name="%s"\s+value="%s"\s*/>' % (re.escape(id_name), re.escape(id_value)))
    m = pat.search(xml)
    if not m:
        raise ModError(f"{what}: no entry with {id_name}={id_value!r} in the vanilla file")
    enclosing = [(s, e) for s, e, _ in all_blocks(xml) if s < m.start() and e > m.end()]
    if not enclosing:
        raise ModError(f"{what}: found {id_value!r} but no enclosing element")
    return min(enclosing, key=lambda se: se[1] - se[0])


def set_prop(block: str, name: str, value: str, what: str) -> str:
    pat = re.compile(r'(<Property\s+name="%s"\s+value=")[^"]*(")' % re.escape(name))
    if not pat.search(block):
        raise ModError(f"{what}: template has no '{name}' field (game schema changed?)")
    return pat.sub(lambda m: m.group(1) + esc(value) + m.group(2), block, count=1)


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def set_id(block: str, new: str, what: str) -> str:
    """Rename the element's own _id attribute (MXML identifies table entries by it)."""
    out, n = re.subn(r'\b_id="[^"]*"', f'_id="{esc(new)}"', block, count=1)
    if not n:
        raise ModError(f"{what}: template has no _id attribute (game schema changed?)")
    return out


# ---------------------------------------------------------------- content
def loc_strings(text: dict, logs: list[dict]) -> dict[str, str]:
    """key -> full English text. Skips *_LONG keys (merged into their short key) and _comment."""
    out: dict[str, str] = {}
    for key, short in text.items():
        if key.startswith("_") or key.endswith("_LONG"):
            continue
        full = text.get(key + "_LONG", short)
        out[key] = full
        if key.endswith(("_T", "_NAME")):
            out[key + "_U"] = short.upper()
    for lg in logs:
        out[f'BTV_{lg["id"]}_NAME'] = lg["name"]
        out[f'BTV_{lg["id"]}_NAME_L'] = lg["name"].lower()
        out[f'BTV_{lg["id"]}_DESC'] = lg["text"]
    return out


def clone_loc_entry(template: str, key: str, text: str) -> str:
    entry = set_id(set_prop(template, "Id", key, "loc"), key, "loc")
    langs = re.findall(r'<Property\s+name="(?!Id")([A-Za-z]+)"\s+value="[^"]*"\s*/>', entry)
    if not langs:
        raise ModError("loc: template entry has no language attributes (game schema changed?)")
    for lang in langs:
        entry = set_prop(entry, lang, text, "loc")
    return entry


def clone_product(template: str, log: dict) -> str:
    p = set_id(set_prop(template, "ID", log["product"], "product"), log["product"], "product")
    p = set_prop(p, "Name", f'BTV_{log["id"]}_NAME', "product")
    p = set_prop(p, "NameLower", f'BTV_{log["id"]}_NAME_L', "product")
    p = set_prop(p, "Description", f'BTV_{log["id"]}_DESC', "product")
    return p


def clone_reward(template: str, log: dict) -> str:
    r = template
    # Drop the Aquarius mission-message element: we must not advance S15_BOTTLEMSG.
    for s, e, val in sorted(all_blocks(r), reverse=True):
        if val == "GcRewardTableItem" and f'value="{MISSION_MESSAGE_TYPE}"' in r[s:e]:
            r = r[:s] + r[e:]
    if VANILLA_PRODUCT_ID not in r:
        raise ModError("reward: template does not reference the vanilla product (game schema changed?)")
    r = r.replace(f'value="{VANILLA_PRODUCT_ID}"', f'value="{log["product"]}"')
    r = set_id(set_prop(r, "Id", log["reward"], "reward"), log["reward"], "reward")
    if "S15_" in r:
        raise ModError("reward: clone still references an Aquarius (S15_*) ID; inspect the template")
    return r


def clone_recipe_reward(vanilla: str, new_id: str, source_id: str) -> str:
    s, e = find_entry(vanilla, "Id", source_id, "reward")
    r = vanilla[s:e]
    if 'value="GcRewardSpecificProductRecipe"' not in r or f'<Property name="ID" value="{source_id}" />' not in r:
        raise ModError(f"reward: {source_id} no longer teaches the {source_id} recipe")
    return set_id(set_prop(r, "Id", new_id, "reward"), new_id, "reward")


def lua_long(s: str) -> str:
    level = 3
    while f"]{'=' * level}]" in s:
        level += 1
    eq = "=" * level
    return f"[{eq}[\n{s}\n]{eq}]"


def find_vanilla(folder: Path) -> dict[str, str]:
    found = {}
    names = {p.name.upper(): p for p in folder.rglob("*") if p.is_file()}
    for kind, fname in FILES.items():
        p = names.get(fname.upper())
        if not p:
            raise ModError(f"{fname} not found under {folder} (decompile it with MBINCompiler)")
        found[kind] = p.read_text(encoding="utf-8-sig")
    return found


def build(vanilla: dict[str, str], text: dict, logs_doc: dict) -> dict:
    logs = logs_doc["logs"]
    strings = loc_strings(text, logs)

    # Loc template: the first entry in the vanilla table.
    m = re.search(r'<Property name="Table" value="TkLocalisationEntry"[^>]*>', vanilla["loc"])
    if not m:
        raise ModError("loc: no TkLocalisationEntry in the vanilla language file")
    ls, le = next((a, b) for a, b, v in all_blocks(vanilla["loc"]) if a == m.start())
    loc_tpl = vanilla["loc"][ls:le]
    loc_xml = "\n".join(clone_loc_entry(loc_tpl, k, v) for k, v in strings.items())

    ps, pe = find_entry(vanilla["product"], "ID", VANILLA_PRODUCT_ID, "product")
    prod_tpl = vanilla["product"][ps:pe]
    prod_xml = "\n".join(clone_product(prod_tpl, lg) for lg in logs)

    rs, re_ = find_entry(vanilla["reward"], "Id", VANILLA_REWARD_ID, "reward")
    rew_tpl = vanilla["reward"][rs:re_]
    rew_xml = "\n".join([clone_reward(rew_tpl, lg) for lg in logs] +
                        [clone_recipe_reward(vanilla["reward"], new, src) for new, src in RECIPE_REWARDS.items()])

    lua = LUA.format(
        loc_targets=",\n\t\t\t\t\t\t".join(f'"{t}"' for t in LOC_TARGETS),
        loc=lua_long(loc_xml), prod=lua_long(prod_xml), rew=lua_long(rew_xml),
        product_target=PRODUCT_TARGET, reward_target=REWARD_TARGET,
    )
    manifest = {"loc_keys": sorted(strings), "products": [l["product"] for l in logs],
                "rewards": [l["reward"] for l in logs] + list(RECIPE_REWARDS), "pak": "BTV_Polo.pak"}
    return {"lua": lua, "manifest": manifest, "strings": strings}


LUA = """-- GENERATED by tools/build_polo_mod.py. Do not edit; edit the text files and rebuild.
-- Beneath the Void, Gate 3: Polo relay logs. Adds new IDs only (BTV_*, R_BTV_*).
NMS_MOD_DEFINITION_CONTAINER =
{{
["MOD_FILENAME"]	= "BTV_Polo.pak",
["MOD_AUTHOR"]		= "T1NK3R-V3R53",
["NMS_VERSION"]		= "7.15",
["MODIFICATIONS"]	=
	{{
		{{
			["MBIN_CHANGE_TABLE"] =
			{{
				{{
					["MBIN_FILE_SOURCE"] = {{
						{loc_targets}
					}},
					["MXML_CHANGE_TABLE"] =
					{{
						{{
							["PRECEDING_KEY_WORDS"] = {{"Table"}},
							["ADD"] = {loc},
						}},
					}},
				}},
				{{
					["MBIN_FILE_SOURCE"] = "{product_target}",
					["MXML_CHANGE_TABLE"] =
					{{
						{{
							["PRECEDING_KEY_WORDS"] = {{"Table"}},
							["ADD"] = {prod},
						}},
					}},
				}},
				{{
					["MBIN_FILE_SOURCE"] = "{reward_target}",
					["MXML_CHANGE_TABLE"] =
					{{
						{{
							["PRECEDING_KEY_WORDS"] = {{"SpecialRewardTable"}},
							["ADD"] = {rew},
						}},
					}},
				}},
			}}
		}}
	}}
}}
"""


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--vanilla-dir", required=True, type=Path, help="folder holding the decompiled vanilla .MXML files")
    ap.add_argument("--text", type=Path, default=DEFAULT_TEXT)
    ap.add_argument("--logs", type=Path, default=DEFAULT_LOGS)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = ap.parse_args(argv)
    try:
        res = build(find_vanilla(args.vanilla_dir), json.loads(args.text.read_text("utf-8")),
                    json.loads(args.logs.read_text("utf-8")))
    except ModError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "ScriptBTVPolo.lua").write_text(res["lua"], encoding="utf-8")
    (args.out / "manifest.json").write_text(json.dumps(res["manifest"], indent=1), encoding="utf-8")
    print(f"wrote {args.out}/ScriptBTVPolo.lua ({len(res['strings'])} loc strings, "
          f"{len(res['manifest']['rewards'])} rewards)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
