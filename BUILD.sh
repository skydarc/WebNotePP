#!/bin/sh
set -eu
cd "$(dirname "$0")"
base="$PWD"
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
mkdir -p "$w/payload/ui" "$w/spk"
cp -r web/. "$w/payload/ui/"
cp -r packaging/. "$w/spk/"
(cd "$w/payload" && tar --format=ustar --owner=0 --group=0 -czf "$w/spk/package.tgz" ui)
printf 'checksum="%s"\n' "$(md5sum "$w/spk/package.tgz" | cut -d' ' -f1)" >> "$w/spk/INFO"
(cd "$w/spk" && tar --format=ustar --owner=0 --group=0 -cf "$base/WebNotePP_0.4.11-1034_noarch.spk" INFO conf scripts PACKAGE_ICON.PNG PACKAGE_ICON_256.PNG package.tgz)
