#!/bin/sh
sed -i "s/GOOGLE_MAPS_API_KEY_PLACEHOLDER/${GOOGLE_MAPS_API_KEY}/g" /usr/share/nginx/html/index.html
exec "$@"
