# Kiwi Automation

[Kiwi Automation](https://kiwiautomation.co.nz/) is Phil Wilson’s independent GoHighLevel guide for New Zealand businesses.

The `production/` directory contains the complete static site deployed to Hostinger. The original Astro components and build configuration were unavailable in the handoff. Edit the HTML, CSS and JavaScript directly here. No build step is required.

## Preview

From the repository root, run the following command and open [the local site](http://127.0.0.1:8000/).

```sh
python3 -m http.server 8000 --bind 127.0.0.1 --directory production
```

The Python server serves static files only. Hostinger handles the redirects and custom 404 rules in `.htaccess`.

## Verify

With Google Chrome installed, run the browser checks in a Python virtual environment.

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install playwright
python3 test_release.py
```

The checks load local files for all 16 sitemap routes and verify navigation, structured data, canonical URLs and the trial link. The homepage keeps the Accelerator bonus description and links directly to the 30-day trial.

## Deployment

Publish only the contents of `production/`, including `.htaccess`, to the Hostinger document root. Keep the previous version for rollback. A Git push alone does not deploy the site.

After deployment, run `python3 check_launch.py` with curl installed to compare the public HTML, sitemap, text files and CSV downloads with this checkout and check the custom 404 response.
