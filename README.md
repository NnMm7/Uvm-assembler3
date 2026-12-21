# UVM Assembler (Вариант №15)

## 1. Общее описание

CLI-приложение — ассемблер для учебной виртуальной машины (УВМ).
Реализует разбор текстового представления команд в формате CSV
и трансляцию в промежуточное представление (список объектов `Command`).

Поддерживаемые команды спецификации УВМ:

| Мнемоника | A  | Назначение                                      |
|-----------|----|-------------------------------------------------|
| `LOAD`    | 53 | Загрузка константы в регистр                    |
| `READ`    | 29 | Чтение значения из памяти в регистр             |
| `WRITE`   | 48 | Запись значения регистра в память               |
| `SHR`     | 34 | Побитовый логический сдвиг вправо               |

## 2. Описание функций и настроек

### Модуль `src/command.py`
- `Command` — dataclass с полями `mnemonic`, `args`.
- `Command.to_dict()` — возвращает словарь полей команды.

### Модуль `src/parser.py`
- `parse_file(path)` — читает CSV-файл и возвращает список `Command`.
- `parse_line(line)` — разбирает одну строку CSV в `Command`.

### Модуль `src/encoder.py`
- `encode_command(cmd)` — преобразует `Command` в 4-байтовую
  последовательность (список целых 0..255).
- `encode_program(commands)` — кодирует список команд.

### Модуль `src/decoder.py`
- `decode_bytes(data)` — обратное преобразование 4 байт в словарь полей.

### Модуль `src/assembler.py`
- `main(argv)` — точка входа CLI.
- `--input` — путь к CSV-файлу с программой.
- `--output` — путь к двоичному файлу-результату.
- `--test` — режим тестирования (вывод полей и значений).

## 3. Команды сборки и запуска тестов

### Windows (PowerShell / cmd)

Запуск ассемблера:

```powershell
.\run.bat assemble --input tests\test_data\sample_program.csv --output program.bin

Режим тестирования ассемблера:
.\run.bat assemble --input tests\test_data\sample_program.csv --output program.bin --test

Запуск тестов:
.\run.bat test

Linux / macOS / Git Bash
Запуск ассемблера:
./run.sh assemble --input tests/test_data/sample_program.csv --output program.bin

Режим тестирования ассемблера:
./run.sh assemble --input tests/test_data/sample_program.csv --output program.bin --test

Запуск тестов:
./run.sh test

Альтернатива — напрямую через Python (любая ОС)
python -m src.assembler --input tests/test_data/sample_program.csv --output program.bin --test
python -m unittest discover -s tests -t . -v
