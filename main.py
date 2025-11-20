import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from tasks import rectangle_areas, generate_music_lists, find_common_even


class Task1Tab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.create_widgets()

    def create_widgets(self):
        self.text_area = scrolledtext.ScrolledText(self, width=60, height=20)
        self.text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        self.run_btn = ttk.Button(self, text="Выполнить", command=self.run_task)
        self.run_btn.pack(pady=5)

    def run_task(self):
        try:
            self.text_area.delete(1.0, tk.END)
            areas = []
            gen = rectangle_areas()
            for i in range(100):
                areas.append(f"{i+1}: {next(gen)}")
            self.text_area.insert(tk.END, "\n".join(areas))
        except Exception as e:
            messagebox.showerror("Ошибка", str(e))


class Task2Tab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.create_widgets()

    def create_widgets(self):
        # Фрейм для параметров
        params_frame = ttk.Frame(self)
        params_frame.pack(padx=10, pady=10, fill=tk.X)

        # Параметр n (количество строк)
        ttk.Label(params_frame, text="Количество строк (n):").grid(
            row=0, column=0, padx=5, pady=5, sticky=tk.W
        )
        self.n_var = tk.StringVar(value="10")
        self.n_entry = ttk.Entry(params_frame, textvariable=self.n_var, width=10)
        self.n_entry.grid(row=0, column=1, padx=5, pady=5)

        # Параметр a (минимальная длина)
        ttk.Label(params_frame, text="Минимальная длина (a):").grid(
            row=1, column=0, padx=5, pady=5, sticky=tk.W
        )
        self.a_var = tk.StringVar(value="5")
        self.a_entry = ttk.Entry(params_frame, textvariable=self.a_var, width=10)
        self.a_entry.grid(row=1, column=1, padx=5, pady=5)

        # Параметр b (максимальная длина)
        ttk.Label(params_frame, text="Максимальная длина (b):").grid(
            row=2, column=0, padx=5, pady=5, sticky=tk.W
        )
        self.b_var = tk.StringVar(value="7")
        self.b_entry = ttk.Entry(params_frame, textvariable=self.b_var, width=10)
        self.b_entry.grid(row=2, column=1, padx=5, pady=5)

        # Кнопка выполнения
        self.run_btn = ttk.Button(
            params_frame,
            text="Сгенерировать музыкальные фрагменты",
            command=self.run_task,
        )
        self.run_btn.grid(row=3, column=0, columnspan=2, pady=10)

        # Текстовое поле для вывода результатов
        self.text_area = scrolledtext.ScrolledText(self, width=60, height=20)
        self.text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    def run_task(self):
        try:
            # Получаем параметры из полей ввода
            n = int(self.n_var.get())
            a = int(self.a_var.get())
            b = int(self.b_var.get())

            # Проверяем корректность параметров
            if n <= 0 or a <= 0 or b <= 0:
                raise ValueError("Все параметры должны быть положительными числами")
            if a > b:
                raise ValueError(
                    "Минимальная длина (a) не может быть больше максимальной (b)"
                )

            # Очищаем текстовое поле и генерируем новые данные
            self.text_area.delete(1.0, tk.END)
            matrix = generate_music_lists(n, a, b)

            # Форматируем вывод с нумерацией строк
            result_lines = []
            for i, row in enumerate(matrix, 1):
                result_lines.append(f"Строка {i} (длина {len(row)}): {' '.join(row)}")

            self.text_area.insert(tk.END, "\n".join(result_lines))

        except ValueError as e:
            messagebox.showerror("Ошибка ввода", f"Некорректные параметры: {e}")
        except Exception as e:
            messagebox.showerror("Ошибка", str(e))


class Task3Tab(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.create_widgets()

    def create_widgets(self):
        # Поле для первого списка
        ttk.Label(self, text="Список 1 (через пробел):").pack(pady=(10, 0))
        self.entry1 = ttk.Entry(self, width=50)
        self.entry1.pack(padx=10, pady=5)

        # Поле для второго списка
        ttk.Label(self, text="Список 2 (через пробел):").pack(pady=(10, 0))
        self.entry2 = ttk.Entry(self, width=50)
        self.entry2.pack(padx=10, pady=5)

        # Кнопка выполнения
        self.run_btn = ttk.Button(
            self, text="Найти общие чётные", command=self.run_task
        )
        self.run_btn.pack(pady=10)

        # Поле для результата
        ttk.Label(self, text="Результат:").pack(pady=(10, 0))
        self.result_var = tk.StringVar()
        self.result_label = ttk.Label(
            self, textvariable=self.result_var, wraplength=400
        )
        self.result_label.pack(padx=10, pady=5)

    def run_task(self):
        try:
            list1 = list(map(int, self.entry1.get().split()))
            list2 = list(map(int, self.entry2.get().split()))
            result = find_common_even(list1, list2)
            self.result_var.set(f"Общие чётные элементы: {result}")
        except ValueError:
            messagebox.showerror(
                "Ошибка", "Пожалуйста, введите целые числа через пробел"
            )
        except Exception as e:
            messagebox.showerror("Ошибка", str(e))


class MainApplication(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Task Solver App")
        self.geometry("700x600")

        # Создание вкладок
        tab_control = ttk.Notebook(self)

        self.task1_tab = Task1Tab(tab_control)
        self.task2_tab = Task2Tab(tab_control)
        self.task3_tab = Task3Tab(tab_control)

        tab_control.add(self.task1_tab, text="Задача 1")
        tab_control.add(self.task2_tab, text="Задача 2")
        tab_control.add(self.task3_tab, text="Задача 3")

        tab_control.pack(expand=1, fill="both")


if __name__ == "__main__":
    app = MainApplication()
    app.mainloop()
