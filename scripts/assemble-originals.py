from pathlib import Path
import hashlib,json,shutil
root=Path(__file__).resolve().parents[1]
out=root/'dist'
if out.exists(): shutil.rmtree(out)
shutil.copytree(root,out,ignore=shutil.ignore_patterns('.git','dist','_original_parts','scripts','netlify.toml','.gitignore'))
manifest_items=json.loads((root/'_original_parts/manifest.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-20261230-canon.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-20261230-huayan.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-20261230-recitation.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-20261230-infinite-life.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-20261230-infinite-life-02.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-20261230-infinite-life-03.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-20261230-infinite-life-04.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-20261230-infinite-life-05.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-20261230-infinite-life-06.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-20261230-infinite-life-07.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-20261230-infinite-life-08.json').read_text())
manifest_items+=json.loads((root/'_original_parts/manifest-newyear27.json').read_text())
for item in manifest_items:
    data=b''.join((root/part).read_bytes() for part in item['parts'])
    if len(data)!=item['bytes'] or hashlib.sha256(data).hexdigest()!=item['sha256']:
        raise RuntimeError('Original integrity check failed: '+item['path'])
    target=out/item['path']
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_bytes(data)
    print('Verified original:',item['path'],len(data))

# Keep exact originals available; add a bounded playback compatibility fix.
from audio_resilience import enhance_players
enhance_players(out)

from museum_navigation import connect_halls
connect_halls(out)

from reading_room import publish_reading_room
publish_reading_room(out)
