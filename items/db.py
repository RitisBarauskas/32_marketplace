

DATABASE = {
    'categories': [
        {
            'id': 1,
            'name': 'Электроника',
            'description': 'Бытовая техника и электроника'
        },
        {
            'id': 2,
            'name': 'Мебель',
            'description': 'Мебель для дома и офиса'
        }
    ],
    'tags': [
        {
            'id': 1,
            'name': 'Эко',
            'color': '#FF0000'
        },
        {
            'id': 2,
            'name': 'Для детей',
            'color': '#FF00FF'
        },
        {
            'id': 3,
            'name': 'Подходит для животных',
            'color': '#FFАА00'
        }
    ],
    'items': [
        {
            'id': 22,
            'name': 'Iphone 17 pro max',
            'description': 'Описание',
            'tags': [1, 2],
            'category_id': 1,
            'price': 2000,
            'details': 'ТТХ',
            'manufacture': 'Apple'
        },
        {
            'id': 222,
            'name': 'Диван-кровать',
            'description': 'Описание',
            'tags': [1, 2],
            'category_id': 1,
            'price': 2000,
            'details': 'ТТХ',
            'manufacture': 'Apple'
        },
{
            'id': 333,
            'name': 'Когтеточка',
            'description': 'Описание',
            'tags': [1, 2, 3],
            'category_id': 2,
            'price': 2000,
            'details': 'ТТХ',
            'manufacture': 'Apple'
        }
    ],
}