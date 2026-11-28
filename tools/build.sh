#!/bin/sh
# Build the site into _site/ the way GitHub Pages does.
set -e
cd "$(dirname "$0")/.."
docker run --rm -v "$PWD":/site -v rx-site-bundle:/usr/local/bundle -w /site \
  -e JEKYLL_ENV=production ruby:3.2 \
  sh -c "bundle install --quiet && bundle exec jekyll build --trace"
