class dvx:
    def __init__(self, filename):
        """
        Конструктор менеджера файла dvx.
        :param filename: Имя файла с расширением .dvx
        """
        self.filename = filename
        self.create_file()

    def AllData(self):
        """
        Отображает все данные из файла.
        """
        data = self.all_data()
        if not data:
            print("Файл пуст.")
        else:
            for idx, key, value in data:
                print(f"[{idx}] {key}: {value}")
    def create_file(self):
        """
        Гарантирует создание файла, если его не существует.
        """
        import os
        if not os.path.exists(self.filename):
            with open(self.filename, 'w'): pass  # создаем пустой файл

    def all_data(self):
        """
        Загружает данные из текущего файла.
        :return: Список кортежей вида (номер, ключ, значение)
        """
        try:
            with open(self.filename, 'r') as f:
                content = f.readlines()
            result = []
            for index, line in enumerate(content):
                parts = line.strip().split('*')
                key = parts[0].strip()
                value = parts[1].strip()[1:-1]  # убираем апострофы вокруг значения
                result.append((index + 1, key, value))  # индексируем с единицы
            return result
        except FileNotFoundError:
            return []  # пустой файл или отсутствующий файл

    def add_data(self, data):
        """
        Сохраняет данные обратно в текущий файл.
        :param data: Список кортежей вида (номер, ключ, значение)
        """
        with open(self.filename, 'w') as f:
            for _, key, value in data:
                f.write(f'{key} * \'{value}\'\n')

    def new_element(self, key, value):
        """
        Добавляет новую запись в файл.
        :param key: Ключ записи
        :param value: Значение записи
        """
        existing_data = self.all_data()
        existing_data.append((len(existing_data)+1, key, value))
        self.add_data(existing_data)

    def update_data(self, entry_number, new_key=None, new_value=None):
        """
        Обновляет существующую запись по указанному номеру.
        :param entry_number: Номер записи для обновления
        :param new_key: Новое значение ключа (если нужно обновить)
        :param new_value: Новое значение (если нужно обновить)
        """
        existing_data = self.all_data()
        updated = False
        for i, (idx, key, val) in enumerate(existing_data):
            if idx == entry_number:
                updated = True
                if new_key is not None:
                    key = new_key
                if new_value is not None:
                    val = new_value
                existing_data[i] = (entry_number, key, val)
                break
        if not updated:
            raise IndexError(f"Запись с номером {entry_number} не существует.")
        self.add_data(existing_data)

    def delete_element(self, entry_number):
        """
        Удаляет запись по указанному номеру.
        :param entry_number: Номер записи для удаления
        """
        existing_data = self.all_data()
        existing_data = [item for item in existing_data if item[0] != entry_number]
        self.add_data(existing_data)

    def clear_file(self):
        """
        Полностью очищает текущий файл.
        """
        self.add_data([])

    def get_element(self, element_number):
        """
        Получает элемент по его номеру.
        :param element_number: Номер элемента для получения
        :return: Кортеж (номер, ключ, значение) или None, если элемент не найден
        """
        data = self.all_data()
        for idx, key, value in data:
            if idx == element_number:
                return (idx, key, value)
        return None

    def get_element_part(self, element_number, part='key'):
        """
        Извлекает отдельную часть (ключ или значение) элемента по его номеру.
        :param element_number: Номер элемента для получения
        :param part: Часть элемента ('key' или 'value'), по умолчанию ключ
        :return: Строка с частью элемента или None, если элемент не найден
        """
        element = self.get_element(element_number)
        if element:
            if part.lower() == 'key':
                return element[1]
            elif part.lower() == 'value':
                return element[2]
        return None