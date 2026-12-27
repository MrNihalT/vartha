"""Build the offline lab app or the model-free GitHub preview. No build-time downloads."""
from pathlib import Path
import os
import plistlib
import shutil
import subprocess
import sys
import tempfile
import json

root=Path(__file__).resolve().parents[2]
os.chdir(root)
dist=root/'dist'
dist.mkdir(exist_ok=True)
preview='--preview' in sys.argv
name='Vartha Preview' if preview else 'Vartha Mixed 7'
app=dist/(name+'.app')
if preview and app.exists():
    sys.exit('Move the previous preview out of dist before building. Only clean bundles can be released.')
contents=app/'Contents'
resources=contents/'Resources'
mac=contents/'MacOS'
mac.mkdir(exist_ok=True,parents=True)
resources.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    icons=Path(tmp)/'Vartha.iconset'
    icons.mkdir()
    subprocess.run(['swift','-module-cache-path','.cache/swift-modules','tools/mac/Icon.swift',icons],check=True)
    def block(tag,content):
        return tag.encode()+(len(content)+8).to_bytes(4,'big')+content
    variants=[(16,'icp4','ic11'),(32,'icp5','ic12'),(128,'ic07','ic13'),(256,'ic08','ic14'),(512,'ic09','ic10')]
    entries=[block(tag,(icons/f'icon_{size}x{size}{suffix}.png').read_bytes())
             for size,normal,retina in variants for tag,suffix in [(normal,''),(retina,'@2x')]]
    (resources/'Vartha.icns').write_bytes(block('icns',b''.join(entries)))
info=dict(CFBundleIconFile='Vartha.icns',CFBundleIdentifier=('in.vartha.offline.preview' if preview else 'in.vartha.offline.lab.mixed7'),CFBundleName=name,CFBundleExecutable='Vartha',
          CFBundlePackageType='APPL',CFBundleShortVersionString='0.1.0',CFBundleVersion='1',
          LSMinimumSystemVersion='14.0',NSHighResolutionCapable=True,
          NSMicrophoneUsageDescription='Record consenting speakers for transcription on this Mac.',
          NSPrincipalClass='NSApplication',NSQuitAlwaysKeepsWindows=False)
with (contents/'Info.plist').open('wb') as f:plistlib.dump(info,f)
subprocess.run(['swiftc','-parse-as-library','-module-cache-path','.cache/swift-modules',
                *(['-D','PUBLIC_PREVIEW','tools/mac/Setup.swift'] if preview else []),
                '-target','arm64-apple-macos14','-o',mac/'Vartha','tools/mac/Vartha.swift'],check=True)


def copy(src,dst):
    src=Path(src)
    dst.parent.mkdir(exist_ok=True,parents=True)
    if src.is_dir():
        shutil.copytree(src,dst,dirs_exist_ok=True,
            ignore=shutil.ignore_patterns('__pycache__','*.pyc','site-packages','*.a','*.dSYM','.DS_Store'))
    else:
        shutil.copy2(src,dst)


if preview:
    copy('LICENSE',resources/'LICENSE.txt')
    for file in ['setup.sh','setup_models.py','downloads.json']:
        copy(Path('tools/mac')/file, resources/'tools/mac'/file)
elif '--code-only' not in sys.argv:
    assert sys.version_info[:2]==(3,12)
    py=resources/'python'
    copy(Path(sys.executable).resolve(),py/'bin/python3.12')
    copy(Path(sys.base_prefix)/'lib/python3.12',py/'lib/python3.12')
    local=Path(sys.prefix)/'lib/python3.12/site-packages'
    for pattern in ['sherpa_onnx','sherpa_onnx-*.dist-info','sherpa_onnx_core-*.dist-info',
                    'torch','torch-*.dist-info','torchgen','functorch','sentencepiece*','numpy*',
                    'filelock*','fsspec*','jinja2*','markupsafe*','networkx*','sympy*',
                    'mpmath*','typing_extensions*','setuptools*','_distutils_hack']:
        for path in local.glob(pattern):
            copy(path,py/'lib/python3.12/site-packages'/path.name)
    weights=Path('models/weights')
    for name in ['indic-ml','gama','parakeet','zip-en']:
        for f in (weights/name).iterdir():
            if f.suffix in ('.nemo','.onnx','.txt','.md'):
                copy(f,resources/f)
    adapted=weights/'indic-adapted'
    copy(adapted/'ml-v1/model.int8.onnx',resources/adapted/'model.int8.onnx')
    (resources/adapted/'sha256.txt').write_text(json.loads((adapted/'ml-v1/report.json').read_text())['sha256'])
if not preview:
    copy(root/'models/weights/indic-adapted/ml-v1/spelling.json',resources/'models/weights/indic-adapted/spelling.json')
    speakers=Path('models/weights/speakers')
    for name in ['model.onnx','3dspeaker_speech_eres2net_base_sv_zh-cn_3dspeaker_16k.onnx','LICENSE','README.md']:
        copy(speakers/name,resources/speakers/name)
for file in ['mac/speakers.py','mac/seams.py','mac/recover.py','mac/specialists.py','mac/mixed_context.py','mac/coverage_ml.py','mac/consensus.py','mac/orthography.py','mac/worker.py','live-test/bilingual.py','live-test/gama.py','live-test/indic.py','live-test/refined.py']:
    copy(Path('tools')/file,resources/'tools'/file)
subprocess.run(['codesign','--force','--sign','-','--timestamp=none',app],check=True)
subprocess.run(['codesign','--verify','--strict',app],check=True)
print(app)
