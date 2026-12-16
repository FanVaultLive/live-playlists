SmartBundle is basically a zip file using Github Action pages to create and maintain

- Your own website — Share your music, photos, stories and liner notes.
- Discover new music — Let AI find music you'll love across the open web.
- Find your audience — Help musicians discover radio stations, podcasts and promotional opportunities.
- Build your personal library — Save your discoveries and build upon them.
- Choose your AI — No dependence on a single AI provider.
- Connect with fans — Add collectible cards, rewards and live Backstage experiences.
- Keep growing — A living template that becomes more valuable the more you use it.
- Own it all — Your content, your discoveries, your website. No platform lock-in.

# Fan Smart Bundle — Make it yours

Open index.html after extracting the ZIP. No account needed for offline reading.

## Discover music
1. Edit agent.md to describe your interests.
2. Check the services in sources.md.
3. Upload or copy agent.md, sources.md and prompt.md into an AI with web access. Ask it to execute prompt.md.
4. Review the results and paste them into discoveries.md.
5. Curate favorites in playlists/MyPlayList.md using authorized listening links.

## Publish (optional)
Create your own GitHub repository with main as its default branch. Upload the extracted files, including the hidden .github/workflows/publish.yml. In Settings → Pages select GitHub Actions. In Actions run Publish Fan Smart Bundle. Future main-branch commits rebuild your site, RSS, collection, DirTree and downloadable bundle. Edit Markdown using the pencil icon. GitHub Pages provides the public URL. No FanVault account is required.

Privacy: keep your personalized agent.md and sources.md outside any public repository. The build excludes these two files from the public site and supplies blank starter copies in the downloadable ZIP, but a public GitHub repository exposes its source and history. Review discoveries and playlists before committing; do not include private information. Never commit secrets.

See [Open Web Toolkit](toolkit.md). Discovery is manual; publishing does not run AI searches. External services may be inaccessible to your AI. No guaranteed indexing or playback. This is a test bundle, not a certified release.
