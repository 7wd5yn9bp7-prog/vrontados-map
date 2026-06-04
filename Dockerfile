FROM nginx:alpine

# Copy the static files to nginx html directory
COPY index.html /usr/share/nginx/html/

# Copy custom nginx config for Cloud Run (uses PORT env variable)
COPY nginx.conf /etc/nginx/nginx.conf

# Add entrypoint script to inject API key at runtime
COPY 40-inject-api-key.sh /docker-entrypoint.d/40-inject-api-key.sh
RUN chmod +x /docker-entrypoint.d/40-inject-api-key.sh

# Expose port 8080 (Cloud Run default)
EXPOSE 8080

CMD ["nginx", "-g", "daemon off;"]
