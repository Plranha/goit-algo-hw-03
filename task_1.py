from pathlib import Path  
import shutil  
import argparse  

def main():
    # Парсинг аргументів командного рядка
    parser = argparse.ArgumentParser()
    parser.add_argument('source', help="Вихідна директорія")
    parser.add_argument('--destination', default='dist', help="Цільова директорія")
    args = parser.parse_args()
    
    # Перетворення шляхів в об'єкти Path
    source = Path(args.source)
    output = Path(args.destination)
    
    # Створення цільової директорії
    output.mkdir(parents=True, exist_ok=True)
    
    # Виклик рекурсивної функції
    recurvise_folder_copy(source, output)

def recurvise_folder_copy(source,output):
    try: 
       for item in source.iterdir():
           if item.is_dir():
               recurvise_folder_copy(item,output)
           else: 
               extension = item.suffix
               if not extension:
                   extension = 'no_extension'
               target_dir = output / extension
               target_dir.mkdir(parents=True, exist_ok=True)
               try: 
                   shutil.copy2(item, target_dir)
               except Exception as e:
                   print(f"Помилка при копіюванні: {item}: {e}")
    except Exception as e: 
        print(f"Помилка доступу до: {source}: {e}")


if __name__ == "__main__":
    main()