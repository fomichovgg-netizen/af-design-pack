"""Offline v0.1.1 release checks. No external runtime, credentials, home directory or network."""
from pathlib import Path, PurePosixPath
import re
import stat
import subprocess
import sys
import tempfile
import unittest
import zipfile
import build_portable as build

ROOT, OUT, SKILLS = build.ROOT, build.OUT, build.SKILLS
LICENSE = (ROOT / "LICENSE").read_bytes()
FULL = OUT / "af-design-pack.zip"
def get_zip(path):
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        if len(set(names)) != len(names):
            raise ValueError("duplicate filename")
        for info in z.infolist():
            name = info.filename
            parts = name.split("/")
            if any(p in {"", ".", ".."} for p in parts) or "\\" in name or ":" in name or stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError("unsafe filename")
        return {k:z.read(k) for k in names}

def copy_skill(payload, name, area):
    target = area / name
    # Fresh installation only. No overwrite/merge is allowed.
    target.mkdir(parents=True, exist_ok=False)
    for k,data in payload.items():
        relative = PurePosixPath(k).relative_to(name)
        p = target.joinpath(*relative.parts)
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("xb") as f: f.write(data)
    return target

class Portable(unittest.TestCase):
    def test_published_baseline_and_reproducer(self):
        self.assertEqual(build.sha(build.BASE.read_bytes()), build.OLD_SHA)
        base = get_zip(build.BASE)
        self.assertEqual(base["af-design-pack/LICENSE"], LICENSE)
        for name in SKILLS:
            self.assertNotIn("af-design-pack/skills/"+name+"/LICENSE", base)

    def test_two_builds_are_identical(self):
        before = {p.name:p.read_bytes() for p in OUT.iterdir()}
        build.main()
        self.assertEqual(before, {p.name:p.read_bytes() for p in OUT.iterdir()})

    def test_release_checksums(self):
        sums = {}
        for ln in (OUT / "SHA256SUMS").read_text().splitlines():
            digest, name = ln.split("  ")
            sums[name] = digest
        self.assertEqual(set(sums), {n+".zip" for n in ("af-design-pack", *SKILLS)})
        for name,digest in sums.items():
            self.assertEqual(build.sha((OUT/name).read_bytes()), digest)

    def test_published_raw_routes_match_candidate_files(self):
        # Validate tag routes against files in the release tree, not against an uncreated GitHub tag.
        links = re.findall(r'https://raw\.githubusercontent\.com/fomichovgg-netizen/af-design-pack/v0\.1\.1/([^\s)]+)', (ROOT/'README.md').read_text())
        self.assertEqual(set(links), {"dist/v0.1.1/"+p for p in ("af-design-pack.zip","af-editorial-qa.zip","af-visual-design.zip","SHA256SUMS")})
        self.assertTrue(all((ROOT/p).is_file() for p in links))

    def test_single_skills_are_complete_and_no_executables(self):
        full = get_zip(FULL)
        for name in SKILLS:
            bundle = get_zip(OUT/(name+".zip"))
            expected = {p.relative_to(ROOT/"skills").as_posix():p.read_bytes() for p in (ROOT/"skills"/name).rglob("*") if p.is_file()}
            self.assertEqual(bundle, expected)
            self.assertTrue(all(k.endswith((".md", ".css", ".json", "/LICENSE")) for k in bundle))
            self.assertEqual(bundle[name+"/LICENSE"], LICENSE)
            for k,v in bundle.items():
                self.assertEqual(full["af-design-pack/skills/"+k], v)

    def test_skill_trees_copy_to_both_runtimes(self):
        with tempfile.TemporaryDirectory() as tmp:
            for client in (".claude", ".agents"):
                for name in SKILLS:
                    area = Path(tmp)/"demo проект"/client/"skills"
                    result = copy_skill(get_zip(OUT/(name+".zip")), name, area)
                    self.assertEqual((result/"LICENSE").read_bytes(), LICENSE)
                    src = (result/"SKILL.md").read_text()
                    self.assertIn("name: "+name+"\n", src)
                    self.assertRegex(src,r"(?m)^description: \S")
                    for md in result.rglob("*.md"):
                        for link in re.findall(r"\[[^\]\n]+\]\(([^\s)]+)\)", md.read_text()):
                            if link.startswith("#") or "://" in link: continue
                            p = (md.parent/link.split("#")[0]).resolve()
                            self.assertTrue(p.is_relative_to(result) and p.is_file(),link)
                    with self.assertRaises(FileExistsError):
                        copy_skill(get_zip(OUT/(name+".zip")), name, area)

    def test_complete_pack_offline_validator(self):
        full = get_zip(FULL)
        with tempfile.TemporaryDirectory() as tmp:
            for k,v in full.items():
                p = Path(tmp)/k; p.parent.mkdir(exist_ok=True, parents=True); p.write_bytes(v)
            root = Path(tmp)/"af-design-pack"
            # Upstream validator is a reviewed read-only Python standard-library script.
            result = subprocess.run([sys.executable,"-I",str(root/"tools"/"validate_package.py")], capture_output=True,text=True,check=True)
            self.assertIn("PACKAGE_STATIC_VALIDATION_PASS",result.stdout)
            self.assertIn("In this complete pack, take", (root/"AI-START.md").read_text())
            self.assertNotIn("standalone ZIP from", (root/"AI-START.md").read_text())

    def test_archive_contents_allowlist_and_integrity(self):
        full = get_zip(FULL); original = get_zip(build.BASE)
        extra = {"af-design-pack/skills/"+n+"/LICENSE" for n in SKILLS}
        self.assertEqual(set(full), set(original)|extra)
        changed = {k for k in original if original[k]!=full[k]}
        self.assertTrue(changed <= {"af-design-pack/"+n for n in ("AGENTS.md","AI-START.md","CLAUDE.md","INSTALL.md","README.md")})
        self.assertEqual(full["af-design-pack/LICENSE"], LICENSE)
        self.assertEqual(full["af-design-pack/LICENSE-STATUS.md"], original["af-design-pack/LICENSE-STATUS.md"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
