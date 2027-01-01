"""Reproduce the v0.1.1 archives offline from the pinned v0.1.0 bundle and reviewed skill sources."""
import hashlib
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "dist/v0.1.1"
BASE = ROOT / "af-design-pack.zip"
SKILLS = ("af-editorial-qa", "af-visual-design")
OLD_SHA = "1a94b3588546edcef6010334cdb6f20dde05507ed986e069e8c276025288dad8"
def sha(data):
    return hashlib.sha256(data).hexdigest()

def write_zip(path, mapping):
    with zipfile.ZipFile(path, "w") as out:
        for name, data in sorted(mapping.items()):
            info = zipfile.ZipInfo(name, (2026, 12, 29, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            # STORED is byte-reproducible across zlib versions.
            out.writestr(info, data, compress_type=zipfile.ZIP_STORED)

def main():
    if sha(BASE.read_bytes()) != OLD_SHA:
        raise ValueError("Unexpected baseline; refuse to build")
    OUT.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(BASE) as old:
        full = {n: old.read(n) for n in old.namelist()}
    prefix = "af-design-pack/"
    for name in SKILLS:
        skill_root = ROOT / "skills" / name
        entries = {}
        for file in sorted(skill_root.rglob("*")):
            if file.is_symlink():
                raise ValueError("Refuse symlink: " + str(file))
            if file.is_file():
                relative = file.relative_to(skill_root).as_posix()
                entries[name + "/" + relative] = file.read_bytes()
                full[prefix + "skills/" + name + "/" + relative] = file.read_bytes()
        if entries.get(name + "/LICENSE") != (ROOT / "LICENSE").read_bytes():
            raise ValueError("Standalone skill is missing the complete license")
        write_zip(OUT / (name + ".zip"), entries)
    # The full archive is usable offline. Do not embed links to sibling download ZIPs.
    for rel in ["AGENTS.md", "INSTALL.md", "CLAUDE.md"]:
        full[prefix + rel] = (ROOT / rel).read_bytes()
    start = (ROOT / "AI-START.md").read_text(encoding="utf-8").replace(
        "Choose the corresponding standalone ZIP from [README.md](README.md), verify it against the release's SHA-256, inspect the filenames, and unpack into a fresh staging directory. Reject absolute paths, traversal or symlinks. When using an inspected checkout instead, take",
        "In this complete pack, take")
    full[prefix + "AI-START.md"] = start.encode()
    # Keep the offline README aligned with AI-START's project-only, fresh-copy guidance.
    readme = full[prefix + "README.md"].decode("utf-8")
    first = readme.index("## Local installation")
    last = readme.index("## Example prompts", first)
    readme = readme[:first] + (
        "## Local installation\n\n"
        "Follow [AI-START.md](AI-START.md): choose the skill, copy its complete folder "
        "including LICENSE into the approved project only, and stop if a target exists. "
        "Codex uses `.agents/skills/`; Claude Code uses `.claude/skills/`. "
        "A chat-only session can follow the instructions without installing anything.\n\n"
    ) + readme[last:]
    full[prefix + "README.md"] = readme.encode("utf-8")
    write_zip(OUT / "af-design-pack.zip", full)
    (OUT / "SHA256SUMS").write_bytes("".join(
        sha((OUT / (n + ".zip")).read_bytes()) + "  " + n + ".zip\n"
        for n in ("af-design-pack", *SKILLS)).encode("ascii"))

if __name__ == "__main__":
    main()
