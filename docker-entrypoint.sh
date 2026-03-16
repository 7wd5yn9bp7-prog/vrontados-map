#!/bin/sh

# Inject the Google Maps API key into config.js at runtime
if [ ! -z "$GOOGLE_MAPS_API_KEY" ]; then
    sed -i "s|YOUR_API_KEY_HERE|$GOOGLE_MAPS_API_KEY|g" /usr/share/nginx/html/config.js
fi

# Execute the main command (nginx)
exec "$@"
