#!/bin/sh
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
  sed -i "s/GOOGLE_MAPS_API_KEY_PLACEHOLDER/${GOOGLE_MAPS_API_KEY}/g" /usr/share/nginx/html/index.html
else
  echo "WARNING: GOOGLE_MAPS_API_KEY environment variable is not set."
fi
exec "$@"
