# TVK-US World Tamil Portal
Independent bilingual information website. No affiliation or endorsement implied.
## Run locally (Mac)
```sh
cd tvk-us
python3 -m http.server 8000 --directory public
```
Open http://localhost:8000. No installation or paid API required.
## GitHub
Create an empty free repository named tvk-us-site. Do not initialize it with a README.
```sh
git init -b main
git add .
git commit -m "Initial TVK-US portal"
git remote add origin https://github.com/YOUR_USERNAME/tvk-us-site.git
git push -u origin main
```
Replace YOUR_USERNAME with your actual account. For Cloudflare Git integration, connect the repository and select main, framework None, blank build command and public as the output directory. Use the free plan. Add tvk-us.com under custom domains, then follow Cloudflare's DNS instructions for your registrar. Don't change Podaturpet DNS. Cloudflare Pages direct upload is also possible but choose Git integration first for automatic redeploys.
## Editorial workflow
Only original summaries, verified sources and explicitly approved entries are published. Add a record to editorial.json with the fields shown in editorial-example.json (not included in the live feed). Review both language versions, source permissions, accuracy, dates and attribution. Set approved true only after review. Do not copy full articles, images, logos or video. Run:
```sh
python3 scripts/publish_news.py
python3 -m unittest discover -s tests
```
The scheduled GitHub Action publishes approved and due records daily (00:30 UTC) and commits changed data only. For protected branches, use a reviewed PR or configure an appropriate reviewed workflow. No automatic scraping or AI-generated news. New stories require human editorial approval; no live feed claims or fabricated events. GitHub Actions and Cloudflare usage remain subject to free-tier quotas. Domain renewal is separate.
## Production checklist
Review site content, verify URL ownership and permission, test language/search/filters at mobile and desktop widths, verify accessibility, ensure contact and policy information are appropriate for operator, and confirm free plan and DNS before launch. Review legal obligations with qualified counsel if needed. No membership, political fundraising, tracking or contact collection.
