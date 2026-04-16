files_to_fix = [
    'temlates/blog.html',
    'temlates/blog-single.html',
    'temlates/portfolio-single.html',
    'temlates/service-single.html'
]

for file_path in files_to_fix:
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Replace relative paths with {% static %} tags for JS
        replacements = [
            ('assets/js/jquery.min.js', "{% static 'assets/js/jquery.min.js' %}"),
            ('assets/js/bootstrap.bundle.min.js', "{% static 'assets/js/bootstrap.bundle.min.js' %}"),
            ('assets/js/modernizr.custom.js', "{% static 'assets/js/modernizr.custom.js' %}"),
            ('assets/js/jquery-plugin-collection.js', "{% static 'assets/js/jquery-plugin-collection.js' %}"),
            ('assets/js/gsap-script.js', "{% static 'assets/js/gsap-script.js' %}"),
            ('assets/js/script.js', "{% static 'assets/js/script.js' %}"),
        ]
        
        for old, new in replacements:
            content = content.replace(old, new)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        print(f'Обновлены пути в {file_path}')
    except Exception as e:
        print(f'Ошибка в {file_path}: {e}')
