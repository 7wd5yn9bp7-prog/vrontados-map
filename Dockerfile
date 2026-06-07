FROM nginx:alpine

# Copy the static files to nginx html directory
COPY index.html /usr/share/nginx/html/

# Copy custom nginx config for Cloud Run (uses PORT env variable)
COPY nginx.conf /etc/nginx/nginx.conf

# Expose port 8080 (Cloud Run default)
EXPOSE 8080

CMD ["/bin/sh", "-c", "sed -i \"s/__GOOGLE_MAPS_API_KEY__/${GOOGLE_MAPS_API_KEY}/g\" /usr/share/nginx/html/index.html && nginx -g \"daemon off;\""]
