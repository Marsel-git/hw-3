import re

files_to_fix = [
    'temlates/index.html',
    'temlates/blog.html',
    'temlates/blog-single.html',
    'temlates/portfolio-single.html',
    'temlates/service-single.html'
]

for file_path in files_to_fix:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Fix all {% static'assets/... patterns
        # Pattern: {% static'assets/......" -> {% static 'assets/...' %}
        content = re.sub(r'{%\s*static\'([^\"}]+)\"', lambda m: "{% static '" + m.group(1) + "' %}", content)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f'✓ {file_path} исправлен')
    except FileNotFoundError:
        print(f'✗ {file_path} не найден')
    except Exception as e:
        print(f'✗ Ошибка в {file_path}: {e}')
