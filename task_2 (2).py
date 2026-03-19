import tkinter as tk
import psutil
import time


class SystemMonitorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Мониторинг системы")
        self.root.geometry("400x250")

        self.setup_ui()
        self.update_stats()

    def get_size_gb(self, bytes):
        return bytes // (1024 ** 3)

    def setup_ui(self):
        # Заголовок
        tk.Label(self.root, text="Мониторинг системы",
                 font=("Arial", 14)).pack(pady=10)

        self.cpu_label = tk.Label(self.root, text="ЦП: ...",
                                  font=("Arial", 11))
        self.cpu_label.pack(pady=5)

        self.ram_label = tk.Label(self.root, text="ОЗУ: ...",
                                  font=("Arial", 11))
        self.ram_label.pack(pady=5)

        self.disk_label = tk.Label(self.root, text="Диск C:: ...",
                                   font=("Arial", 11))
        self.disk_label.pack(pady=5)

        self.button = tk.Button(self.root, text="Обновить",
                                command=self.update_stats,
                                width=15, height=1)
        self.button.pack(pady=15)

    def update_stats(self):

        cpu = psutil.cpu_percent(interval=1)
        self.cpu_label.config(text=f"ЦП: {cpu}%")

        memory = psutil.virtual_memory()
        used_ram = self.get_size_gb(memory.used)
        total_ram = self.get_size_gb(memory.total)
        self.ram_label.config(text=f"ОЗУ: {used_ram} ГБ / {total_ram} ГБ")

        disk_path = 'C:'
        disk = psutil.disk_usage(disk_path)
        used_disk = self.get_size_gb(disk.used)
        total_disk = self.get_size_gb(disk.total)
        self.disk_label.config(text=f"Диск C:: {used_disk} ГБ / {total_disk} ГБ")


def main():
    root = tk.Tk()
    app = SystemMonitorApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()