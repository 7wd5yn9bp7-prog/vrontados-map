#!/bin/sh

# Inject environment variables into config.js before starting nginx
if [ -f "/usr/share/nginx/html/config.js" ]; then
    if [ ! -z "$GOOGLE_MAPS_API_KEY" ]; then
        echo "Injecting GOOGLE_MAPS_API_KEY into config.js"
        sed -i "s|YOUR_API_KEY_HERE|${GOOGLE_MAPS_API_KEY}|g" /usr/share/nginx/html/config.js
    else
        echo "Warning: GOOGLE_MAPS_API_KEY environment variable is not set."
    fi
else
    echo "Error: config.js not found at /usr/share/nginx/html/config.js"
fi

# Execute the main container command
exec "$@"