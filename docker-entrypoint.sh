#!/bin/sh
set -e

# Generate config.js from environment variables or use placeholder
if [ -n "$GOOGLE_MAPS_API_KEY" ]; then
    echo "Generating config.js from environment variables..."
    cat <<EOCONFIG > /usr/share/nginx/html/config.js
window.CONFIG = {
    GOOGLE_MAPS_API_KEY: '${GOOGLE_MAPS_API_KEY}'
};
EOCONFIG
else
    echo "Warning: GOOGLE_MAPS_API_KEY is not set. Using placeholder."
    cp /usr/share/nginx/html/config.example.js /usr/share/nginx/html/config.js
fi

# Execute the main command
exec "$@"
