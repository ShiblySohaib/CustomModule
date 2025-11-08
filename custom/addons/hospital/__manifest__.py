{
    'name': 'Hospital Management',
    'version': '1.0',
    'author': 'Shibly',
    'license': 'LGPL-3',
    'depends': ['mail'],
    'data': [
        'security/ir.model.access.csv',
        'views/patient_view_readonly.xml',
        'views/patient_view.xml',
        'views/appointment_view.xml',
        'data/sequence.xml',
        'views/menu.xml'
    ]
}