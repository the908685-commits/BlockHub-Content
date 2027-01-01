import json, os, re, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path('.').resolve()
CATALOG = ROOT / 'content' / 'catalog.json'
ALLOWED = {'Add-ons', 'Skins', 'Texture Packs', 'Worlds', 'Sound Packs', 'Mashups', 'World Templates'}

def value(name):
    return os.environ.get(name, '').strip()

category = value('CATEGORY')
title = value('TITLE')
description = value('DESCRIPTION')
thumbnail = value('THUMBNAIL')
download_file = value('DOWNLOAD_FILE')
download_url = value('DOWNLOAD_URL')
previews = [x.strip() for x in value('PREVIEWS').split(',') if x.strip()]

if category not in ALLOWED:
    sys.exit('Invalid category.')
if not title or not description or not thumbnail:
    sys.exit('Title, description and thumbnail are required.')

def checked_asset(asset):
    path = (ROOT / asset).resolve()
    if ROOT not in path.parents or not path.is_file():
        sys.exit(f'Asset does not exist inside this repository: {asset}')
    return path

for asset in [thumbnail, *previews, *([download_file] if download_file else [])]:
    checked_asset(asset)
if not download_file and not download_url:
    sys.exit('Provide a repository download file or an HTTPS download URL.')
if download_url and urlparse(download_url).scheme != 'https':
    sys.exit('Download URL must use HTTPS.')

CATALOG.parent.mkdir(parents=True, exist_ok=True)
data = json.loads(CATALOG.read_text(encoding='utf-8')) if CATALOG.exists() else {'schemaVersion': 1, 'updatedAt': '', 'items': []}
slug = re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-') or 'content'
item_id = f"{slug}-{datetime.now(timezone.utc).strftime('%Y%m%d%H%M%S')}"
base = 'https://raw.githubusercontent.com/' + os.environ['GITHUB_REPOSITORY'] + '/main/'
item = {
    'id': item_id, 'title': title, 'category': category,
    'subcategory': value('SUBCATEGORY'), 'description': description,
    'version': value('VERSION'), 'minecraftVersion': value('MINECRAFT_VERSION'), 'creator': value('CREATOR'),
    'changelog': value('CHANGELOG'), 'installGuide': value('INSTALL_GUIDE'),
    'thumbnailUrl': base + thumbnail, 'previewUrls': [base + p for p in previews],
    'downloadUrl': base + download_file if download_file else download_url,
    'fileSize': (f"{checked_asset(download_file).stat().st_size / (1024 * 1024):.2f} MB" if download_file else ''),
    'status': value('STATUS') or 'published',
    'publishedAt': datetime.now(timezone.utc).isoformat()
}
if item['status'] not in {'draft', 'published'}:
    sys.exit('Status must be draft or published.')
data.setdefault('items', []).insert(0, item)
data['updatedAt'] = datetime.now(timezone.utc).isoformat()
CATALOG.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('Added catalog item:', item_id)
