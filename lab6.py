import os
import logging
from functools import wraps
import xml.etree.ElementTree as et
from xml.etree.ElementTree import ParseError

class FileNotFound(Exception):
    pass

class FileCorrupted(Exception):
    pass

def logged(exception_type, mode="console"):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            logger = logging.getLogger()
            if mode == "console":
                logging.basicConfig(
                    level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s'
                )
            elif mode == "file":
                logging.basicConfig(
                    filename='operations.log',
                    level=logging.INFO,
                    format='%(asctime)s - %(levelname)s - %(message)s'
                )
            try:
                result = func(*args, **kwargs)
                logger.info(f"Операція {func.__name__} виконана успішно")
                return result
            except exception_type as e:
                logger.error(f"Помилка в методі {func.__name__}: {str(e)}")
                raise

        return wrapper

    return decorator

class XMLFileHandler:
    def __init__(self, filepath):
        self.filepath = filepath
        if not os.path.exists(self.filepath):
            raise FileNotFound(f"Файл {self.filepath} не знайдено")

    @logged(FileCorrupted, mode="console")
    def read(self):
        try:
            tree = et.parse(self.filepath)
            root = tree.getroot()
            return et.tostring(root, encoding='unicode')
        except ParseError:
            raise FileCorrupted(f"Файл {self.filepath} пошкоджено або має невірний формат XML")
        except Exception as read_error:
            raise FileCorrupted(f"Помилка читання файлу: {str(read_error)}")

    @logged(FileCorrupted, mode="console")
    def write(self, content):
        try:
            root = et.fromstring(content)
            tree = et.ElementTree(root)
            tree.write(self.filepath, encoding='utf-8', xml_declaration=True)
        except ParseError:
            raise FileCorrupted("Невірний формат XML для запису")
        except Exception as write_error:
            raise FileCorrupted(f"Помилка запису у файл: {str(write_error)}")

    @logged(FileCorrupted, mode="console")
    def append(self, content):
        try:
            tree = et.parse(self.filepath)
            root = tree.getroot()
            new_element = et.fromstring(content)
            root.append(new_element)
            tree.write(self.filepath, encoding='utf-8', xml_declaration=True)
        except ParseError:
            raise FileCorrupted("Файл пошкоджено або невірний формат XML")
        except Exception as append_error:
            raise FileCorrupted(f"Помилка дописування у файл: {str(append_error)}")

if __name__ == "__main__":
    try:
        with open("data.xml", "w", encoding="utf-8") as f:
            f.write('<?xml version="1.0"?>\n<root></root>')

        handler = XMLFileHandler("data.xml")

        xml_content = """<?xml version="1.0"?>
<root>
    <item id="1">Перший елемент</item>
</root>"""
        handler.write(xml_content)

        data = handler.read()
        print("Прочитано:", data)

        new_item = "<item id='2'>Другий елемент</item>"
        handler.append(new_item)

        data = handler.read()
        print("Після дописування:", data)
        print("Все працює!")

    except FileNotFound as file_error:
        print(f"Помилка: {file_error}")
    except FileCorrupted as corrupt_error:
        print(f"Помилка: {corrupt_error}")