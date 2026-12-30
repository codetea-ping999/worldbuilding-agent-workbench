import copy
import contextlib
import io
import json
import unittest
from unittest.mock import patch
import workbench as w

class TestWorkbench(unittest.TestCase):
    def setUp(self): self.data=w.load()
    def test_count(self):self.assertEqual(len(self.data["items"]),16)
    def test_categories(self):
        self.assertEqual({c:sum(r["category"]==c for r in self.data["items"]) for c in w.CATEGORIES},{c:4 for c in w.CATEGORIES})
    def corrupt(self,key,val,row=0):
        d=copy.deepcopy(self.data);d["items"][row][key]=val
        with self.assertRaises(w.InvalidCatalog):w.validate(d)
    def test_wrong_schema(self):
        d=copy.deepcopy(self.data);d["schema_version"]=2
        with self.assertRaises(w.InvalidCatalog):w.validate(d)
    def test_duplicate(self):self.corrupt("id",self.data["items"][1]["id"])
    def test_url(self):self.corrupt("url","https://example.org")
    def test_sha(self):self.corrupt("commit","main")
    def test_path(self):self.corrupt("readme","../README.md")
    def test_category(self):self.corrupt("category","unknown")
    def test_license(self):self.corrupt("license","",0)
    def test_metadata_only(self):self.corrupt("verification","tested")
    def test_archived(self):self.corrupt("archived","false")
    def test_alternate(self):
        r=next(x for x in self.data["items"] if x["id"]=="nedo-web-sim")
        self.assertEqual(r["requested_url_status"],"404-as-checked")
        self.corrupt("source_status","resolved",self.data["items"].index(r))
    def test_custom_terms(self):
        r=next(x for x in self.data["items"] if x["id"]=="3d-animator-lite")
        self.corrupt("license","MIT",self.data["items"].index(r))
    def test_release(self):
        d=copy.deepcopy(self.data)
        r=next(x for x in d["items"] if x["latest_stable_release"])
        r["latest_stable_release"]["prerelease"]=True
        with self.assertRaises(w.InvalidCatalog):w.validate(d)
    def test_plan(self):
        for p in w.PROFILES:
            result=w.plan(self.data,p)
            self.assertEqual(result["mode"],"review-only-no-execution")
            self.assertTrue(all(c["runtime"]=="not-tested" for c in result["components"]))
    def test_unknown(self):
        with self.assertRaises(w.InvalidCatalog):w.plan(self.data,"browser-world",["made-up"])
    def test_dedup(self):
        self.assertEqual(len(w.plan(self.data,"browser-world",["world-taste","world-taste"])["components"]),3)
    def test_deformation_note(self):
        self.assertTrue(any("404" in n for n in w.plan(self.data,"deformation")["notes"]))
    def test_rights_notice(self):
        self.assertTrue(any("redistribute" in n for n in w.plan(self.data,"cinematic",["walzer"])["notes"]))
    def test_cli_offline(self):
        with contextlib.redirect_stdout(io.StringIO()) as buf, patch("socket.socket",side_effect=AssertionError("network")), patch("subprocess.Popen",side_effect=AssertionError("process")):
            self.assertEqual(w.main(["plan","--profile","cinematic"]),0)
        self.assertEqual(json.loads(buf.getvalue())["mode"],"review-only-no-execution")
    def test_filter(self):
        with contextlib.redirect_stdout(io.StringIO()) as b:self.assertEqual(w.main(["list","--category","nature"]),0)
        self.assertEqual(len(json.loads(b.getvalue())),4)
