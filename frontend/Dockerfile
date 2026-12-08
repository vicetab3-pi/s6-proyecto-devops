FROM nginx:alpine

# Copiar configuración de proxy inverso hacia el servicio interno 'api'
COPY config/nginx.conf /etc/nginx/conf.d/default.conf

# Copiar archivos estáticos del catálogo documental
COPY frontend/src/ /usr/share/nginx/html/

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
