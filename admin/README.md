# BlockHub Admin publishing

This repository is the public content store. The publishing form is provided by GitHub Actions and is available to accounts with write access to this repository.

## Upload a content item

1. Upload the thumbnail, preview images and downloadable content file into `content/uploads/`.
2. Open **Actions → BlockHub Admin - Publish Content → Run workflow**.
3. Enter the title, category, description, version and creator.
4. Enter repository-relative paths, for example:
   - Thumbnail: `content/uploads/my-pack-cover.webp`
   - Previews: `content/uploads/my-pack-1.webp,content/uploads/my-pack-2.webp`
   - Download file: `content/uploads/my-pack.mcaddon`
5. Choose **published** or **draft**, then run the workflow.

The workflow checks that each referenced asset exists and updates `content/catalog.json`. It uses GitHub Actions' short-lived token; no personal access token is stored in the app.

## Important

This is a GitHub Actions publishing interface, not a separate custom admin login website. Anyone with write access can publish. The repository is public so BlockHub can read the catalog without a login. Only upload files you own or have permission to distribute.