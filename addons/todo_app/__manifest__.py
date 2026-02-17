{
    'name': 'My To-Do List',
    'version': '1.0',
    'summary': 'Simple To-Do Management',
    'category': 'Productivity',
    'author': 'YourName',
    'depends': ['base'],  # Dependencies (base คือ core ของ Odoo)
    'data': [
        'views/todo_view.xml', # บอกให้โหลดไฟล์ XML นี้
        'security/ir.model.access.csv', # เดี๋ยวเราจะเพิ่มไฟล์นี้ทีหลัง
    ],
    'installable': True,
    'application': True,
}