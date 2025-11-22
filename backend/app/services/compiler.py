import io
import contextlib
import re
import math
import random
import json
import datetime
import collections
from typing import Tuple
from app.schemas.compiler import CompilerResponse


# Запрещенные модули и функции (только действительно опасные)
FORBIDDEN_MODULES = {
    'os', 'subprocess', 'socket', 'sys', 'pathlib', 
    'shutil', 'pickle', 'ctypes', 'multiprocessing',
    'threading', 'importlib', '__builtin__', 'builtins',
    'urllib', 'http', 'ftplib', 'smtplib', 'telnetlib'
}

FORBIDDEN_FUNCTIONS = {
    'eval', 'exec', 'compile', '__import__', 'open', 'file',
    'input', 'raw_input', 'execfile', 'reload', 'exit', 'quit'
}


def check_code_safety(code: str) -> Tuple[bool, str]:
    """Проверяет код на наличие опасных конструкций"""
    # Проверка на импорт запрещенных модулей
    import_pattern = r'import\s+(\w+)'
    from_pattern = r'from\s+(\w+)'
    
    for match in re.finditer(import_pattern, code):
        module = match.group(1).split('.')[0]
        if module in FORBIDDEN_MODULES:
            return False, f"Запрещенный модуль: {module}"
    
    for match in re.finditer(from_pattern, code):
        module = match.group(1).split('.')[0]
        if module in FORBIDDEN_MODULES:
            return False, f"Запрещенный модуль: {module}"
    
    # Проверка на использование запрещенных функций
    for func in FORBIDDEN_FUNCTIONS:
        if re.search(rf'\b{func}\s*\(', code):
            return False, f"Запрещенная функция: {func}"
    
    return True, ""


def safe_import(name, globals=None, locals=None, fromlist=(), level=0):
    """Безопасная функция импорта, разрешающая только разрешенные модули"""
    # Список разрешенных модулей
    ALLOWED_MODULES = {
        'math': math,
        'random': random,
        'json': json,
        'datetime': datetime,
        'collections': collections,
    }
    
    # Извлекаем имя базового модуля
    base_name = name.split('.')[0]
    
    if base_name in ALLOWED_MODULES:
        return ALLOWED_MODULES[base_name]
    else:
        raise ImportError(f"Модуль '{name}' не разрешен для использования")


def create_safe_environment():
    """Создает безопасное окружение для выполнения Python кода"""
    # Базовые типы и функции
    safe_builtins = {
        # Базовые типы
        'None': None,
        'True': True,
        'False': False,
        'bool': bool,
        'int': int,
        'float': float,
        'complex': complex,
        'str': str,
        'bytes': bytes,
        'bytearray': bytearray,
        
        # Коллекции
        'list': list,
        'tuple': tuple,
        'dict': dict,
        'set': set,
        'frozenset': frozenset,
        
        # Функции для работы с коллекциями
        'len': len,
        'max': max,
        'min': min,
        'sum': sum,
        'sorted': sorted,
        'reversed': reversed,
        'enumerate': enumerate,
        'zip': zip,
        'map': map,
        'filter': filter,
        'any': any,
        'all': all,
        'range': range,
        
        # Математические функции
        'abs': abs,
        'round': round,
        'divmod': divmod,
        'pow': pow,
        'bin': bin,
        'oct': oct,
        'hex': hex,
        'ord': ord,
        'chr': chr,
        'ascii': ascii,
        'repr': repr,
        
        # Строковые функции
        'format': format,
        'hash': hash,
        'id': id,
        'isinstance': isinstance,
        'issubclass': issubclass,
        'type': type,
        'vars': vars,
        'dir': dir,
        'hasattr': hasattr,
        'getattr': getattr,
        'setattr': setattr,
        'delattr': delattr,
        
        # Вывод
        'print': print,
        
        # Безопасный импорт
        '__import__': safe_import,
    }
    
    # Добавляем безопасные модули
    safe_modules = {
        'math': math,
        'random': random,
        'json': json,
        'datetime': datetime,
        'collections': collections,
    }
    
    # Создаем полное окружение
    environment = {
        '__builtins__': safe_builtins,
        **safe_modules
    }
    
    return environment


def run_python_code(code: str, timeout: int = 5) -> CompilerResponse:
    """Выполняет Python код в безопасном окружении"""
    # Проверка безопасности
    is_safe, error_msg = check_code_safety(code)
    if not is_safe:
        return CompilerResponse(output="", error=error_msg)
    
    # Создаем безопасное окружение
    environment = create_safe_environment()
    
    # Захватываем stdout и stderr
    output_buffer = io.StringIO()
    error_buffer = io.StringIO()
    
    try:
        with contextlib.redirect_stdout(output_buffer):
            with contextlib.redirect_stderr(error_buffer):
                # Выполняем код
                exec(code, environment, {})
        
        stdout_output = output_buffer.getvalue()
        stderr_output = error_buffer.getvalue()
        
        # Объединяем вывод
        combined_output = stdout_output
        if stderr_output:
            combined_output += stderr_output
        
        return CompilerResponse(output=combined_output, error=None)
    
    except SyntaxError as e:
        error_msg = f"Синтаксическая ошибка на строке {e.lineno}: {e.msg}"
        if e.text:
            error_msg += f"\n{e.text.rstrip()}\n{' ' * (e.offset - 1) if e.offset else ''}^"
        return CompilerResponse(output="", error=error_msg)
    
    except IndentationError as e:
        error_msg = f"Ошибка отступов на строке {e.lineno}: {e.msg}"
        if e.text:
            error_msg += f"\n{e.text.rstrip()}\n{' ' * (e.offset - 1) if e.offset else ''}^"
        return CompilerResponse(output="", error=error_msg)
    
    except NameError as e:
        return CompilerResponse(
            output="",
            error=f"NameError: {str(e)}"
        )
    
    except TypeError as e:
        return CompilerResponse(
            output="",
            error=f"TypeError: {str(e)}"
        )
    
    except ValueError as e:
        return CompilerResponse(
            output="",
            error=f"ValueError: {str(e)}"
        )
    
    except AttributeError as e:
        return CompilerResponse(
            output="",
            error=f"AttributeError: {str(e)}"
        )
    
    except KeyError as e:
        return CompilerResponse(
            output="",
            error=f"KeyError: {str(e)}"
        )
    
    except IndexError as e:
        return CompilerResponse(
            output="",
            error=f"IndexError: {str(e)}"
        )
    
    except ZeroDivisionError as e:
        return CompilerResponse(
            output="",
            error=f"ZeroDivisionError: {str(e)}"
        )
    
    except Exception as e:
        error_type = type(e).__name__
        return CompilerResponse(
            output="",
            error=f"{error_type}: {str(e)}"
        )
