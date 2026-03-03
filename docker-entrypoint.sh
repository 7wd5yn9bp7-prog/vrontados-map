#!/bin/sh

# Inject the Google Maps API key into config.js at runtime
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    echo "window.CONFIG = { GOOGLE_MAPS_API_KEY: '$GOOGLE_MAPS_API_KEY' };" > /usr/share/nginx/html/config.js
else
    # Fallback to the example config if no env var is provided
    cp /usr/share/nginx/html/config.example.js /usr/share/nginx/html/config.js
fi

# Execute the main process (nginx)
exec "$@"
