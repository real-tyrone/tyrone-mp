"""Owner-authorized router activation; preserves the previous project policy byte-for-byte."""
import argparse, os, sys
from pathlib import Path
from .index import ROOT

def activate(root):
    root=Path(root).resolve();original=root/'AGENTS.md';router=root/'.codex/AGENTS.router.md';archive=root/'.codex/AGENTS.detailed.md'
    if not (root/'.metadata/metadata.json').is_file():raise ValueError('Not a mod checkout')
    if any(p.is_symlink() for p in (original,router,archive,root/'.codex')):raise ValueError('Refuse policy symlinks')
    previous=original.read_bytes();new=router.read_bytes()
    if previous==new:
        if not archive.is_file():raise ValueError('Router active but detailed policy missing')
        return 'Router already active; detailed policy retained.'
    if archive.exists() and archive.read_bytes()!=previous:raise ValueError('Existing detailed policy differs. Review and merge manually; no files changed.')
    if not archive.exists():
        with archive.open('xb') as f:f.write(previous)
    tmp=original.with_name('AGENTS.md.tyrone-install.tmp')
    with tmp.open('xb') as f:f.write(new)
    try:
        if original.read_bytes()!=previous:raise ValueError('AGENTS.md changed during installation; preserved archive, did not overwrite.')
        os.replace(tmp,original)
    finally:tmp.unlink(missing_ok=True)
    return 'Router active. Previous AGENTS.md preserved byte-for-byte in .codex/AGENTS.detailed.md. Review diff before owner-approved commit.'

def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=ROOT);p.add_argument('--apply-router',action='store_true');a=p.parse_args(argv)
    if not a.apply_router:p.error('Explicit --apply-router is required after owner approves policy migration')
    try:print(activate(a.root));return 0
    except (OSError,ValueError) as e:print(str(e),file=sys.stderr);return 2
if __name__=='__main__':sys.exit(main())
