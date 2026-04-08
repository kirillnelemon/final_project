import tkinter as tk  # Импортируем базовую библиотеку для создания окон
from tkinter import ttk, messagebox  # Импортируем улучшенные виджеты и окна сообщений

# Создаем словарь с курсами валют (цена 1 единицы валюты в рублях)
EXCHANGE_RATES = {
    "RUB": 1.0,    # Рубль к рублю всегда 1
    "USD": 92.5,   # Примерный курс доллара
    "EUR": 100.2,  # Примерный курс евро
    "CNY": 12.7    # Примерный курс юаня
}

# Функция, которая срабатывает при нажатии на кнопку
def convert():
    try:
        amount = float(entry_amount.get())  # Берем текст из поля ввода и превращаем в число
        from_curr = combo_from.get()        # Получаем выбранную валюту "ИЗ"
        to_curr = combo_to.get()            # Получаем выбранную валюту "В"

        # Считаем: (сумма * курс исходной) / курс целевой
        amount_in_rub = amount * EXCHANGE_RATES[from_curr]  # Переводим всё в рубли
        result = amount_in_rub / EXCHANGE_RATES[to_curr]    # Переводим из рублей в нужную валюту

        label_result.config(text=f"{result:.2f} {to_curr}") # Обновляем текст метки результатом (2 знака после запятой)
    except ValueError:
        messagebox.showerror("Ошибка", "Введите число!")  # Показываем окно ошибки, если ввели текст вместо цифр

root = tk.Tk()  # Создаем главное окно приложения
root.title("Конвертер")  # Устанавливаем заголовок окна
root.geometry("300x250")  # Устанавливаем размер окна (ширина x высота)
root.resizable(False, False)  # Запрещаем изменять размер окна мышкой

main_frame = ttk.Frame(root, padding="20")  # Создаем невидимую рамку с отступами 20px
main_frame.pack(expand=True)  # Размещаем рамку по центру окна

ttk.Label(main_frame, text="Сумма:").grid(row=0, column=0, sticky="w")  # Текст "Сумма" в 0-й строке
entry_amount = ttk.Entry(main_frame)  # Создаем поле для ввода текста
entry_amount.grid(row=0, column=1, pady=5)  # Размещаем поле ввода рядом с текстом
entry_amount.insert(0, "100")  # Вставляем число 100 по умолчанию

ttk.Label(main_frame, text="Из:").grid(row=1, column=0, sticky="w")  # Текст "Из" в 1-й строке
combo_from = ttk.Combobox(main_frame, values=list(EXCHANGE_RATES.keys()), state="readonly")  # Выпадающий список валют
combo_from.current(1)  # Выбираем второй элемент списка (USD) по умолчанию
combo_from.grid(row=1, column=1, pady=5)  # Размещаем список в сетке

ttk.Label(main_frame, text="В:").grid(row=2, column=0, sticky="w")  # Текст "В" во 2-й строке
combo_to = ttk.Combobox(main_frame, values=list(EXCHANGE_RATES.keys()), state="readonly")  # Второй список валют
combo_to.current(0)  # Выбираем первый элемент (RUB) по умолчанию
combo_to.grid(row=2, column=1, pady=5)  # Размещаем список в сетке

btn_convert = ttk.Button(main_frame, text="Посчитать", command=convert)  # Создаем кнопку и привязываем функцию convert
btn_convert.grid(row=3, column=0, columnspan=2, pady=15)  # Кнопка занимает две колонки в 3-й строке

label_result = ttk.Label(main_frame, text="0.00", font=("Arial", 12, "bold"))  # Метка для вывода результата
label_result.grid(row=4, column=0, columnspan=2)  # Размещаем результат в самом низу по центру

root.mainloop()  # Запускаем бесконечный цикл окна, чтобы оно не закрылось сразу