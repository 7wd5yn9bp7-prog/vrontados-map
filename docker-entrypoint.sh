#!/bin/sh

# Inject environment variable into config.js
sed -i "s|YOUR_API_KEY_HERE|${GOOGLE_MAPS_API_KEY}|g" /usr/share/nginx/html/config.js 2>/dev/null || sed -i "s|YOUR_API_KEY_HERE|${GOOGLE_MAPS_API_KEY}|g" ./config.js

# Execute the main command
exec "$@"
