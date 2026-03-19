import tkinter as tk
from tkinter import ttk, messagebox
import requests


class GitHubApp:
    def __init__(self, root):
        self.root = root
        self.root.title("GitHub")
        self.root.geometry("650x550")

        self.setup_ui()

    def setup_ui(self):
        # Заголовок
        tk.Label(self.root, text="GitHub",
                 font=("Arial", 16, "bold")).pack(pady=10)

        # Вкладки
        self.tabs = ttk.Notebook(self.root)

        # Вкладка "Профиль"
        self.tab1 = ttk.Frame(self.tabs)
        self.tabs.add(self.tab1, text="Профиль")
        self.setup_profile_tab()

        # Вкладка "Репозитории"
        self.tab2 = ttk.Frame(self.tabs)
        self.tabs.add(self.tab2, text="Репозитории")
        self.setup_repos_tab()

        # Вкладка "Поиск"
        self.tab3 = ttk.Frame(self.tabs)
        self.tabs.add(self.tab3, text="Поиск")
        self.setup_search_tab()

        self.tabs.pack(expand=1, fill="both", padx=10, pady=5)

    def github(self, endpoint):
        url = f"https://api.github.com{endpoint}"
        headers = {'User-Agent': 'Mozilla/5.0'}
        try:
            response = requests.get(url, headers=headers)
            return response.json()
        except:
            return None

    def user_comments(self, username):
        data = self.github(f"/search/issues?q=commenter:{username}")
        if data and isinstance(data, dict):
            return data.get('total_count', 0)
        return 0

    def setup_profile_tab(self):
        # Ввод имени
        frame = tk.Frame(self.tab1)
        frame.pack(pady=10)

        tk.Label(frame, text="Имя пользователя:").pack(side="left", padx=5)
        self.profile_entry = tk.Entry(frame, width=30)
        self.profile_entry.pack(side="left", padx=5)

        tk.Button(frame, text="Показать",
                  command=self.show_profile).pack(side="left", padx=5)

        # Текст для результатов
        self.profile_text = tk.Text(self.tab1, height=20, width=70, font=("Courier", 10))
        scroll = ttk.Scrollbar(self.tab1, orient="vertical", command=self.profile_text.yview)
        self.profile_text.configure(yscrollcommand=scroll.set)

        self.profile_text.pack(side="left", fill="both", expand=True, padx=10, pady=5)
        scroll.pack(side="right", fill="y")

    def setup_repos_tab(self):
        # Ввод имени
        frame = tk.Frame(self.tab2)
        frame.pack(pady=10)

        tk.Label(frame, text="Имя пользователя:").pack(side="left", padx=5)
        self.repos_entry = tk.Entry(frame, width=30)
        self.repos_entry.pack(side="left", padx=5)

        tk.Button(frame, text="Показать",
                  command=self.show_repos).pack(side="left", padx=5)

        # Текст для результатов
        self.repos_text = tk.Text(self.tab2, height=20, width=70, font=("Courier", 10))
        scroll = ttk.Scrollbar(self.tab2, orient="vertical", command=self.repos_text.yview)
        self.repos_text.configure(yscrollcommand=scroll.set)

        self.repos_text.pack(side="left", fill="both", expand=True, padx=10, pady=5)
        scroll.pack(side="right", fill="y")

    def setup_search_tab(self):
        # Ввод запроса
        frame = tk.Frame(self.tab3)
        frame.pack(pady=10)

        tk.Label(frame, text="Поисковый запрос:").pack(side="left", padx=5)
        self.search_entry = tk.Entry(frame, width=30)
        self.search_entry.pack(side="left", padx=5)

        tk.Button(frame, text="Искать",
                  command=self.show_search).pack(side="left", padx=5)

        # Текст для результатов
        self.search_text = tk.Text(self.tab3, height=20, width=70, font=("Courier", 10))
        scroll = ttk.Scrollbar(self.tab3, orient="vertical", command=self.search_text.yview)
        self.search_text.configure(yscrollcommand=scroll.set)

        self.search_text.pack(side="left", fill="both", expand=True, padx=10, pady=5)
        scroll.pack(side="right", fill="y")

    def show_profile(self):
        username = self.profile_entry.get().strip()
        if not username:
            messagebox.showwarning("Ошибка", "Введите имя пользователя")
            return

        self.profile_text.delete(1.0, tk.END)

        data = self.github(f"/users/{username}")
        if not data or not isinstance(data, dict) or 'login' not in data:
            self.profile_text.insert(tk.END, "Пользователь не найден или ошибка запроса")
            return

        comments = self.user_comments(username)

        self.profile_text.insert(tk.END, f"Профиль {username}\n\n")
        self.profile_text.insert(tk.END, f"Имя: {data.get('name', 'Не указано')}\n")
        self.profile_text.insert(tk.END, f"Ссылка: {data.get('html_url')}\n")
        self.profile_text.insert(tk.END, f"Репозитории: {data.get('public_repos')}\n")
        self.profile_text.insert(tk.END, f"Комментарии: {comments}\n")
        self.profile_text.insert(tk.END, f"Подписчики: {data.get('followers')}\n")
        self.profile_text.insert(tk.END, f"Подписки: {data.get('following')}\n")

    def show_repos(self):
        username = self.repos_entry.get().strip()
        if not username:
            messagebox.showwarning("Ошибка", "Введите имя пользователя")
            return

        self.repos_text.delete(1.0, tk.END)

        data = self.github(f"/users/{username}/repos")

        if isinstance(data, list):
            if not data:
                self.repos_text.insert(tk.END, "У пользователя нет публичных репозиториев")
                return

            self.repos_text.insert(tk.END, f"Репозитории {username}\n")

            for repo in data:
                if isinstance(repo, dict):
                    self.repos_text.insert(tk.END, f"\nНазвание: {repo.get('name', 'Не указано')}\n")
                    self.repos_text.insert(tk.END, f"Ссылка: {repo.get('html_url')}\n")
                    self.repos_text.insert(tk.END, f"Язык: {repo.get('language', 'Не указан')}\n")
                    vis = "Публичный" if not repo.get('private', True) else "Приватный"
                    self.repos_text.insert(tk.END, f"Видимость: {vis}\n")
                    self.repos_text.insert(tk.END, f"Ветка: {repo.get('default_branch', 'Не указана')}\n")

        elif isinstance(data, dict) and 'message' in data:
            self.repos_text.insert(tk.END, f"Ошибка API: {data.get('message')}")
        else:
            self.repos_text.insert(tk.END, "Не удалось получить список репозиториев")

    def show_search(self):
        query = self.search_entry.get().strip()
        if not query:
            messagebox.showwarning("Ошибка", "Введите поисковый запрос")
            return

        self.search_text.delete(1.0, tk.END)

        data = self.github(f"/search/repositories?q={query}")

        if isinstance(data, dict) and data.get('items'):
            self.search_text.insert(tk.END, f"Поиск: {query}\n")
            self.search_text.insert(tk.END, f"Найдено: {data['total_count']}\n")

            for repo in data['items'][:5]:
                if isinstance(repo, dict):
                    self.search_text.insert(tk.END, f"\n• {repo.get('full_name', 'Не указано')}\n")
                    self.search_text.insert(tk.END, f"  {repo.get('html_url')}\n")
        else:
            self.search_text.insert(tk.END, "Ничего не найдено или ошибка запроса")


def main():
    root = tk.Tk()
    app = GitHubApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()