# BlockHub Content

Official public content repository for the BlockHub Minecraft Bedrock app.

Stores catalog metadata, thumbnails, preview images and downloadable content for Add-ons, Maps, Textures, Skins, Worlds, Shaders and Mashups.

## Structure
- `content/catalog.json` — app-readable catalog
- `content/uploads/` — thumbnails, previews and content files
- `scripts/publish_content.py` — validates assets and updates the catalog
- `.github/workflows/publish-content.yml` — GitHub Actions publishing workflow

## Publishing
Upload assets into `content/uploads/`, then open Actions and run **BlockHub Admin - Publish Content**. Enter repository-relative paths. The workflow checks the assets and updates the catalog.

Only upload content you own or have permission to distribute. The repository is public so the app can read its catalog without a login.

Catalog URL: `https://raw.githubusercontent.com/the908685-commits/BlockHub-Content/main/content/catalog.json`
