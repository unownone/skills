#!/bin/sh
# Run from the repository root after staging plugin changes.
set -eu
mkdir -p downloads
tree=$(git write-tree)
for plugin in plugins/*; do
  name=${plugin##*/}
  git archive --format=zip --mtime=2026-01-01T00:00:00Z -o "downloads/$name.zip" "$tree:$plugin"
done
