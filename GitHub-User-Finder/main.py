import tkinter as tk
from tkinter import messagebox
import requests
import json
import os

FAVORITES_FILE = "favorites.json"

# Загрузка избранных пользователей из JSON
def load_favorites():
    if os.path.exists(FAVORITES_FILE):
        with open(FAVORITES_FILE, "r") as file:
            return json.load(file)
    return []

# Сохранение избранных пользователей в JSON
def save_favorites(favorites):
    with open(FAVORITES_FILE, "w") as file:
        json.dump(favorites, file, indent=4)

# Поиск пользователя GitHub
def search_user():
    username = entry.get().strip()
    if not username:
        messagebox.showwarning("Ошибка", "Поле поиска не должно быть пустым!")
        return

    url = f"https://api.github.com/users/{username}"
    response = requests.get(url)

    if response.status_code == 200:
        user_data = response.json()
        result_text = (
            f"Имя: {user_data.get('name')}\n"
            f"Логин: {user_data.get('login')}\n"
            f"Компания: {user_data.get('company')}\n"
            f"Локация: {user_data.get('location')}\n"
            f"Публичные репозитории: {user_data.get('public_repos')}\n"
            f"URL: {user_data.get('html_url')}"
        )
        result_label.config(text=result_text)
        # Активируем кнопку добавления в избранное
        add_fav_button.config(state=tk.NORMAL)
        add_fav_button.user_login = user_data.get('login')
    else:
        messagebox.showerror("Ошибка", f"Пользователь '{username}' не найден!")
        result_label.config(text="")
        add_fav_button.config(state=tk.DISABLED)

# Добавление пользователя в избранное
def add_to_favorites():
    login = add_fav_button.user_login
    favorites = load_favorites()
    if login not in favorites:
        favorites.append(login)
        save_favorites(favorites)
        messagebox.showinfo("Успех", f"Пользователь {login} добавлен в избранное!")
    else:
        messagebox.showinfo("Информация", f"Пользователь {login} уже в избранном!")

# GUI
root = tk.Tk()
root.title("GitHub User Finder")
root.geometry("500x400")

tk.Label(root, text="Введите логин GitHub:").pack(pady=5)
entry = tk.Entry(root, width=40)
entry.pack(pady=5)

search_button = tk.Button(root, text="Поиск", command=search_user)
search_button.pack(pady=5)

result_label = tk.Label(root, text="", justify="left")
result_label.pack(pady=10)

add_fav_button = tk.Button(root, text="Добавить в избранное", state=tk.DISABLED, command=add_to_favorites)
add_fav_button.pack(pady=5)

root.mainloop()