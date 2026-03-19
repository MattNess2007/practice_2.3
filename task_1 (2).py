import tkinter as tk
import requests
import time


class SiteCheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Проверка сайтов")
        self.root.geometry("600x450")

        self.urls = [
            "https://github.com/",
            "https://www.binance.com/en",
            "https://tomtit.tomsk.ru/",
            "https://jsonplaceholder.typicode.com/",
            "https://moodle.tomtit-tomsk.ru/"
        ]

        self.setup_ui()

    def setup_ui(self):

        tk.Label(self.root, text="Проверка сайтов").pack(pady=10)

        self.listbox = tk.Listbox(self.root, height=10, font=("Courier", 9))
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        for url in self.urls:
            self.listbox.insert(tk.END, f"{url:<50} ожидание")

        self.button = tk.Button(self.root, text="Проверить",
                                command=self.start_checking,
                                width=20, height=2)
        self.button.pack(pady=10)

    def start_checking(self):
        self.button.config(state="disabled", text="Проверка...")
        self.check_all_urls()
        self.button.config(state="normal", text="Проверить")

    def check_all_urls(self):
        index = 0
        for url in self.urls:

            self.listbox.delete(index)
            self.listbox.insert(index, f"{url:<50} проверка...")
            self.root.update()  # Обновляем интерфейс
            time.sleep(0.5)


            status, code = self.check_url(url)
            self.listbox.delete(index)
            self.listbox.insert(index, f"{url:<50} {status} ({code})")
            self.root.update()  # Обновляем интерфейс
            time.sleep(0.5)

            index += 1

    def check_url(self, url):
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                return "доступен", str(response.status_code)
            elif response.status_code == 403:
                return "запрещен", str(response.status_code)
            elif response.status_code == 404:
                return "не найден", str(response.status_code)
            else:
                return f"код {response.status_code}", str(response.status_code)
        except requests.exceptions.ConnectionError:
            return "нет соединения", "ошибка"
        except:
            return "ошибка", "ошибка"


def main():
    root = tk.Tk()
    app = SiteCheckerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()