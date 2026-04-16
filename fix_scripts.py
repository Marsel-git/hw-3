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
        
        # Fix script tags: {% static '...' %}> -> {% static '...' %}>
        content = re.sub(r'<script src="({%\s*static\s+\'[^\']+\'\s*%})>', r'<script src="\1">', content)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f'Исправлены script теги в {file_path}')
    except Exception as e:
        print(f'Ошибка в {file_path}: {e}')
