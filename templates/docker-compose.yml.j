version: '3.8'
services:
{% for lang in languages %}
  {{ lang }}-service:
    build: ./{{ config.languages[lang].folder }}
    ports:
      - "{{ config.languages[lang].port | default('8000') }}:{{ config.languages[lang].port | default('8000') }}"
    environment:
      - PROJECT_NAME={{ project_name }}
    {% if lang == 'web' %}
    volumes:
      - ./frontend:/app
      - /app/node_modules
    {% endif %}
{% endfor %}

  redis:
    image: redis:alpine
    ports:
      - "6379:6379"

  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: {{ project_name }}_db
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
    ports:
      - "5432:5432"
