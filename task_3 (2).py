import tkinter as tk
from tkinter import ttk
import requests
import json
import os

URL = "https://www.cbr-xml-daily.ru/daily_json.js"
file = "valute.json"


class CurrencyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Курсы валют")
        self.root.geometry("600x500")

        self.groups = load_groups()
        self.data = {}

        self.setup_ui()
        self.load_data()

    def load_data(self):
        try:
            data = requests.get(URL).json()
            self.data = data.get("Valute", {})
        except:
            self.data = {}

    def setup_ui(self):

        tk.Label(self.root, text="Курсы валют",
                 font=("Arial", 14)).pack(pady=10)


        self.tabs = ttk.Notebook(self.root)


        self.tab1 = ttk.Frame(self.tabs)
        self.tabs.add(self.tab1, text="Все курсы")
        self.setup_tab1()


        self.tab2 = ttk.Frame(self.tabs)
        self.tabs.add(self.tab2, text="Поиск по коду")
        self.setup_tab2()


        self.tab3 = ttk.Frame(self.tabs)
        self.tabs.add(self.tab3, text="Мои группы")
        self.setup_tab3()

        self.tabs.pack(expand=1, fill="both", padx=10, pady=5)


        tk.Button(self.root, text="Обновить курсы",
                  command=self.refresh,
                  bg="lightblue").pack(pady=10)

    def setup_tab1(self):

        self.listbox = tk.Listbox(self.tab1, height=20, font=("Courier", 9))
        scroll = ttk.Scrollbar(self.tab1, orient="vertical", command=self.listbox.yview)
        self.listbox.configure(yscrollcommand=scroll.set)

        self.listbox.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scroll.pack(side="right", fill="y")

        self.show_all()

    def setup_tab2(self):

        tk.Label(self.tab2, text="Введите код валюты:").pack(pady=10)

        self.search_inp = tk.Entry(self.tab2, width=20)
        self.search_inp.pack(pady=5)

        tk.Button(self.tab2, text="Найти", command=self.search).pack(pady=5)

        self.search_out = tk.Label(self.tab2, text="", font=("Arial", 11))
        self.search_out.pack(pady=10)

    def setup_tab3(self):

        left = tk.Frame(self.tab3)
        left.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        tk.Label(left, text="Группы:").pack()

        self.group_list = tk.Listbox(left, height=15, width=30)
        self.group_list.pack(fill="both", expand=True, pady=5)


        right = tk.Frame(self.tab3)
        right.pack(side="right", fill="y", padx=10, pady=5)

        tk.Button(right, text="Создать группу",
                  command=self.create, width=20).pack(pady=5)
        tk.Button(right, text="Добавить валюту",
                  command=self.add, width=20).pack(pady=5)
        tk.Button(right, text="Удалить валюту",
                  command=self.remove, width=20).pack(pady=5)
        tk.Button(right, text="Показать курсы",
                  command=self.show, width=20).pack(pady=5)

        self.update_groups()

    def show_all(self):
        self.listbox.delete(0, tk.END)
        if self.data:
            for code, val in self.data.items():
                self.listbox.insert(tk.END,
                                    f"{code}: {val['Value']:.2f} руб за {val['Nominal']} {val['Name']}")

    def search(self):
        code = self.search_inp.get().upper()
        if code in self.data:
            val = self.data[code]
            self.search_out.config(
                text=f"{code}: {val['Value']:.2f} руб за {val['Nominal']} {val['Name']}",
                fg="green")
        else:
            self.search_out.config(text="Код не найден", fg="red")

    def create(self):
        win = tk.Toplevel(self.root)
        win.title("Создать группу")
        win.geometry("300x120")

        tk.Label(win, text="Название группы:").pack(pady=5)
        inp = tk.Entry(win, width=30)
        inp.pack(pady=5)
        inp.focus()

        def save():
            name = inp.get().strip()
            if name:
                exist = False
                for g in self.groups:
                    if g['name'] == name:
                        exist = True
                        break

                if not exist:
                    self.groups.append({"name": name, "valute_numer": []})
                    save_groups(self.groups)
                    self.update_groups()

            win.destroy()

        tk.Button(win, text="Создать", command=save).pack(pady=5)

    def add(self):
        if not self.groups:
            return

        win = tk.Toplevel(self.root)
        win.title("Добавить валюту")
        win.geometry("300x150")

        tk.Label(win, text="Группа:").pack(pady=2)
        group_var = tk.StringVar()
        combo = ttk.Combobox(win, textvariable=group_var,
                             values=[g['name'] for g in self.groups])
        combo.pack(pady=2)
        if self.groups:
            combo.current(0)

        tk.Label(win, text="Код валюты:").pack(pady=2)
        code_inp = tk.Entry(win, width=20)
        code_inp.pack(pady=2)
        code_inp.focus()

        def save():
            group_name = group_var.get()
            code = code_inp.get().upper()

            if group_name and code and code in self.data:
                for g in self.groups:
                    if g['name'] == group_name:
                        if code not in g['valute_numer']:
                            g['valute_numer'].append(code)
                            save_groups(self.groups)
                            self.update_groups()
                        break
            win.destroy()

        tk.Button(win, text="Добавить", command=save).pack(pady=5)

    def remove(self):
        if not self.groups:
            return

        win = tk.Toplevel(self.root)
        win.title("Удалить валюту")
        win.geometry("300x150")

        tk.Label(win, text="Группа:").pack(pady=2)
        group_var = tk.StringVar()
        combo = ttk.Combobox(win, textvariable=group_var,
                             values=[g['name'] for g in self.groups])
        combo.pack(pady=2)
        if self.groups:
            combo.current(0)

        tk.Label(win, text="Код валюты:").pack(pady=2)
        code_inp = tk.Entry(win, width=20)
        code_inp.pack(pady=2)
        code_inp.focus()

        def save():
            group_name = group_var.get()
            code = code_inp.get().upper()

            for g in self.groups:
                if g['name'] == group_name:
                    if code in g['valute_numer']:
                        g['valute_numer'].remove(code)
                        save_groups(self.groups)
                        self.update_groups()
                    break
            win.destroy()

        tk.Button(win, text="Удалить", command=save).pack(pady=5)

    def show(self):
        if not self.groups:
            return

        win = tk.Toplevel(self.root)
        win.title("Курсы в группах")
        win.geometry("500x400")

        txt = tk.Text(win, wrap=tk.WORD, font=("Courier", 9))
        scroll = ttk.Scrollbar(win, orient="vertical", command=txt.yview)
        txt.configure(yscrollcommand=scroll.set)

        txt.pack(side="left", fill="both", expand=True, padx=5, pady=5)
        scroll.pack(side="right", fill="y")

        for group in self.groups:
            txt.insert(tk.END, f"\n{group['name']}:\n")
            if not group['valute_numer']:
                txt.insert(tk.END, "  пусто\n")
            for code in group['valute_numer']:
                val = self.data.get(code)
                if val:
                    txt.insert(tk.END,
                               f"  {code}: {val['Value']:.2f} руб.\n")

        txt.configure(state="disabled")

    def update_groups(self):
        self.group_list.delete(0, tk.END)
        for group in self.groups:
            vals = ", ".join(group['valute_numer']) if group['valute_numer'] else "пусто"
            self.group_list.insert(tk.END, f"{group['name']} [{vals}]")

    def refresh(self):
        self.load_data()
        self.show_all()


def load_groups():
    if not os.path.exists(file):
        with open(file, 'w', encoding='utf-8') as f:
            json.dump([], f, ensure_ascii=False)
        return []
    with open(file, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_groups(groups):
    with open(file, 'w', encoding='utf-8') as f:
        json.dump(groups, f, ensure_ascii=False)


def main():
    root = tk.Tk()
    app = CurrencyApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()