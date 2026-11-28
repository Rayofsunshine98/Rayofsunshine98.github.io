#!/bin/sh
# Serve the site at http://localhost:4000. Overwrites _site/ with localhost
# links, so run tools/build.sh again before testing.
set -e
cd "$(dirname "$0")/.."
docker run --rm --name rx-site-preview -p 127.0.0.1:4000:4000 \
  -v "$PWD":/site -v rx-site-bundle:/usr/local/bundle -w /site \
  -e JEKYLL_ENV=production ruby:3.2 \
  sh -c "bundle install --quiet && bundle exec jekyll serve --host 0.0.0.0 --config _config.yml,_config.preview.yml"
