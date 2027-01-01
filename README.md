# BlockHub Content

Official public content repository for the BlockHub Minecraft Bedrock app.

Stores catalog metadata, thumbnails, preview images and downloadable content for Add-ons, Skins, Texture Packs, Worlds, Sound Packs, Mashups and World Templates.

## Structure
- `content/catalog.json` — app-readable catalog
- `content/uploads/` — thumbnails, previews and content files
- `scripts/publish_content.py` — validates assets and updates the catalog
- `.github/workflows/publish-content.yml` — GitHub Actions publishing workflow

## Publishing
Upload assets into `content/uploads/`, then open Actions and run **BlockHub Admin - Publish Content**. Enter repository-relative paths. The workflow checks the assets and updates the catalog.

Only upload content you own or have permission to distribute. The repository is public so the app can read its catalog without a login.

Catalog URL: `https://raw.githubusercontent.com/the908685-commits/BlockHub-Content/main/content/catalog.json`

## BlockHub Admin Upload Panel

A mobile-friendly admin page is available at `admin/index.html`.

### Enable the free website
1. Open **Settings → Pages** in this repository.
2. Under **Build and deployment**, choose **GitHub Actions** as the source.
3. Open **Actions** and run **Deploy BlockHub Admin to GitHub Pages** (or push a change under `admin/`).
4. After the deployment succeeds, open the Pages URL and add `/admin/`.

### Uploading content
1. Create a fine-grained GitHub token for this repository only.
2. Grant **Contents: Read and write** permission.
3. Open the Admin page, paste the token, and press **Connect & Load Content**.
4. Fill in the details, select a thumbnail, optional previews, and a Minecraft pack file, then press **Upload & Publish**.
5. The token is kept only in the current browser tab and is not saved by the page. Revoke it in GitHub settings when no longer needed.

The panel uploads files into `content/uploads/` and updates `content/catalog.json`. It supports all seven app categories, their subcategories, Minecraft compatibility version, changelog, install guide, drafts, editing and catalog deletion. Deleting an entry removes it from the app catalog; uploaded asset files remain in the repository. It supports all seven app categories, subcategories, Minecraft compatibility version, changelog, install guide, drafts, editing and catalog deletion. Deleting an entry removes it from the app catalog; uploaded asset files remain in the repository. GitHub's Contents API has file-size limits; the panel currently limits each file to 45 MB.
