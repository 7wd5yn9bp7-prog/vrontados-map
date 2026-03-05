#!/bin/sh
set -e

# Create config.js from environment variable
cat <<EOF > /usr/share/nginx/html/config.js
window.CONFIG = {
    GOOGLE_MAPS_API_KEY: '${GOOGLE_MAPS_API_KEY:-YOUR_API_KEY_HERE}'
};
EOF

# Execute the original command
exec "$@"