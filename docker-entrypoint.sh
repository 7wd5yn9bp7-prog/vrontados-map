#!/bin/sh
set -e

if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
  sed -i "s|YOUR_API_KEY_HERE|$GOOGLE_MAPS_API_KEY|g" /usr/share/nginx/html/config.js
else
  echo "WARNING: GOOGLE_MAPS_API_KEY environment variable is not set."
fi

exec "$@"
