"""Build the coursework ZIP from versioned project files; check its extracted contents."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import re
import subprocess
import sys
import tempfile

project = Path(__file__).resolve().parents[1]
root = 'cen4333-axiom'
def build(target):
    files = subprocess.check_output(['git','ls-files','-z'],cwd=project).decode().split('\0')
    with ZipFile(target,'w') as z:
        for name in sorted(filter(None,files)):
            p=Path(name)
            if name!='README.md' and p.parts[0] not in ('app','sql','docs','evidence','tests'): continue
            if p.suffix not in ('.md','.py','.txt','.sql','.png','.pdf'): continue
            info=ZipInfo(root+'/'+name, (2026,1,1,0,0,0))
            info.create_system=3
            info.external_attr=0o100644 << 16
            z.writestr(info,(project/p).read_bytes(),compress_type=ZIP_DEFLATED)
    with tempfile.TemporaryDirectory() as tmp, ZipFile(target) as z:
        assert z.testzip() is None
        z.extractall(tmp)
        p=Path(tmp)/root
        assert list(Path(tmp).iterdir())==[p]
        for name in ['README.md','app/console.py','app/accounts.py','app/moderation.py','app/requirements.txt','sql/schema.sql','sql/seed.sql','sql/account_history.sql','docs/Implementation.pdf','docs/Results.pdf','docs/Screenshots.pdf']:
            assert (p/name).stat().st_size>0,name
        for doc in p.rglob('*.md'):
            for href in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
                if not href.startswith(('https://','http://','#')):
                    assert (doc.parent/href.split('#')[0]).is_file(),(doc,href)
        ledger=(p/'evidence/ledger.md').read_text()
        shots=set(re.findall(r'\]\((screenshots/[^)]+\.png)\)',ledger))
        assert len(shots)==28 and ledger.count('| Captured |')==18
        for shot in shots:
            assert (p/'evidence'/shot).read_bytes().startswith(b'\x89PNG\r\n\x1a\n')
        print(f'{len(z.namelist())} project files; 18 ledger cases; 28 distinct linked screenshots.')
if __name__=='__main__':
    build(Path(sys.argv[1]).resolve())
