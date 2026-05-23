import os
import jinja2

# --- Сбор данных от пользователя ---
print("=== Настройка генератора Nginx-прокси ===")
num_nginx = int(input("Введите количество балансировщиков Nginx: "))

print("\nВведите доверенные сети (по одной на строку).")
print("Для завершения ввода оставьте строку пустой.")
custom_networks = []
while True:
    network = input()
    if network == "":
        break
    custom_networks.append(network)

# --- Настройка Jinja2 ---
env = jinja2.Environment(loader=jinja2.FileSystemLoader('.'))

# Генерация docker-compose.yml из основного шаблона
print("\nГенерация docker-compose.yml...")
docker_compose_template = env.get_template('docker-compose.yml.j2')
docker_compose_output = docker_compose_template.render(
    num_nginx=num_nginx,
)
with open('docker-compose.yml', 'w') as f:
    f.write(docker_compose_output)
print("   -> Файл docker-compose.yml успешно создан.")

# Генерация nginx.conf из шаблона в папке templates
print("\nГенерация nginx.conf...")
nginx_conf_template = env.get_template('templates/nginx.conf.j2')
nginx_conf_output = nginx_conf_template.render(
    trusted_networks=custom_networks, # Передаем список, введенный пользователем
)
with open('nginx.conf', 'w') as f:
    f.write(nginx_conf_output)
print("   -> Файл nginx.conf успешно обновлен.")

print("\nВсе файлы сгенерированы! Вы можете запускать 'docker compose up -d'.")