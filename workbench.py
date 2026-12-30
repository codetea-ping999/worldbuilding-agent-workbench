"""Offline source catalog and non-executing workflow planner."""
from __future__ import annotations
import argparse
import json
from pathlib import Path, PurePosixPath
import re
import sys

ROOT = Path(__file__).resolve().parent
CATEGORIES = {"world", "nature", "character", "creative"}
PROFILES = {
    "browser-world": ["world-taste", "geolojs", "weedsjs"],
    "cinematic": ["blueprint", "hypbr", "threejs-cinematic"],
    "deformation": ["nedo-web-sim", "rocketbox", "rust-blender-mcp"],
    "hd2d": ["hd2d-world-builder"],
}
SHA = re.compile(r"[0-9a-f]{40}")
REPO = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
ID = re.compile(r"[a-z0-9][a-z0-9-]*")

class InvalidCatalog(ValueError): pass

def need(ok, msg):
    if not ok: raise InvalidCatalog(msg)

def safe_path(path):
    return isinstance(path,str) and bool(path) and not PurePosixPath(path).is_absolute() and all(part not in ("", ".", "..") and re.fullmatch(r"[A-Za-z0-9_.-]+", part) for part in path.split("/"))

def validate(data):
    need(isinstance(data,dict) and data.get("schema_version")==1,"invalid schema")
    need(isinstance(data.get("reviewed_at_utc"),str) and data["reviewed_at_utc"].endswith("+00:00"),"invalid timestamp")
    items=data.get("items")
    need(isinstance(items,list) and len(items)==16,"expected 16 items")
    ids=set(); repos=set()
    for r in items:
        need(isinstance(r,dict),"invalid record")
        for k in ("id","repo","url","license","branch","commit","readme","category","verification","source_status","purpose_en","purpose_ja","review_en","review_ja"):
            need(isinstance(r.get(k),str) and r[k].strip() and not any(ord(c)<32 for c in r[k]),"invalid "+k)
        need(ID.fullmatch(r["id"]) and r["id"] not in ids,"duplicate/invalid identifier")
        need(REPO.fullmatch(r["repo"]) and r["repo"].lower() not in repos and all(x not in (".","..") for x in r["repo"].split("/")),"invalid repo")
        need(r["url"]=="https://github.com/"+r["repo"],"invalid URL")
        need(SHA.fullmatch(r["commit"]) and safe_path(r["readme"]),"invalid evidence ref")
        need(r["category"] in CATEGORIES and r["verification"]=="metadata-readme-only","invalid scope")
        need(type(r.get("archived")) is bool,"invalid status")
        expected = "alternate-candidate-unconfirmed" if r["id"]=="nedo-web-sim" else "resolved"
        need(r["source_status"]==expected,"source uncertainty must be preserved")
        if expected!="resolved":
            need(r.get("requested_url")=="https://github.com/scottstts/NeDO" and r.get("requested_url_status")=="404-as-checked","missing alternate evidence")
        if r["id"]=="3d-animator-lite":
            need(r["license"]=="NOASSERTION" and isinstance(r.get("license_note"),str) and "redistribution" in r["license_note"],"missing redistribution caution")
        rel=r.get("latest_stable_release")
        if rel is not None:
            need(isinstance(rel,dict) and isinstance(rel.get("tag_name"),str) and re.fullmatch(r"[A-Za-z0-9_.-]+",rel["tag_name"]),"invalid release")
            need(rel.get("prerelease") is False and isinstance(rel.get("commit"),str) and SHA.fullmatch(rel["commit"]),"invalid release commit")
            need(rel.get("html_url")==r["url"]+"/releases/tag/"+rel["tag_name"],"invalid release URL")
        ids.add(r["id"]); repos.add(r["repo"].lower())
    need(all(x in ids for p in PROFILES.values() for x in p),"profile refers to missing item")
    return data

def load():
    return validate(json.loads((ROOT/"sources.lock.json").read_text(encoding="utf-8")))

def plan(data, profile, additions=()):
    need(profile in PROFILES,"unknown profile")
    idx={r["id"]:r for r in data["items"]}
    names=list(dict.fromkeys(PROFILES[profile]+list(additions)))
    need(all(x in idx for x in names),"unknown component")
    selected=[dict(id=x,repo=idx[x]["repo"],readme=idx[x]["url"]+"/blob/"+idx[x]["commit"]+"/"+idx[x]["readme"],source_status=idx[x]["source_status"],review=idx[x]["review_en"],runtime="not-tested") for x in names]
    notes=["This plan is metadata-only. Select and test one component at a time; do not install automatically.",
           "Check exact versions, renderer support, dependencies, source/asset license and actual results. See docs/VALIDATION.md."]
    if any(x in names for x in ("swash","anywater","allweatherjs","nedo-web-sim")):
        notes.append("Visual wave/weather rendering and physical deformation need distinct quality gates.")
    if "nedo-web-sim" in names: notes.append("NeDO original URL was 404: candidate only; verify intended project before proceeding.")
    if set(names)&{"3d-animator-lite","walzer","anywater","rocketbox"}: notes.append("Do not redistribute upstream skill/media/weights; inspect component-specific rights.")
    return dict(profile=profile,mode="review-only-no-execution",components=selected,notes=notes)

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__); s=p.add_subparsers(dest="command",required=True)
    s.add_parser("validate")
    a=s.add_parser("list");a.add_argument("--category",choices=sorted(CATEGORIES))
    a=s.add_parser("plan");a.add_argument("--profile",choices=sorted(PROFILES),required=True);a.add_argument("--add",action="append",default=[])
    args=p.parse_args(argv)
    try:
        data=load()
        if args.command=="validate":
            print("PASS: 16 candidate records; 15 resolved and one alternate unconfirmed. Metadata only.");return 0
        result=[r for r in data["items"] if not args.category or r["category"]==args.category] if args.command=="list" else plan(data,args.profile,args.add)
        print(json.dumps(result,ensure_ascii=False,indent=2));return 0
    except (ValueError,OSError,TypeError,KeyError) as e:
        print("Catalog error:",e,file=sys.stderr);return 2

if __name__=="__main__":raise SystemExit(main())
