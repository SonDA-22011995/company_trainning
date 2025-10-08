# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.
{
    'name': 'Company training',
    'author': 'Đào An Sơn',
    'version': '1.0',
    'summary': 'Manage internal company training programs',
    'sequence': 10,
    'description': """
Manage internal company training programs'
    """,
    'category': 'Other',
    'website': '',
    'depends': [
        'hr'
    ],
    'data': [
        'security/company_training_security.xml',
        'security/ir.model.access.csv',

        'views/training_feedback_views.xml',
        'views/training_employee_views.xml',
        'views/training_course_views.xml',
        'views/training_instructor_views.xml',
        'views/training_session_views.xml',
        'views/menu_company_training.xml',

    ],
    'demo': [],
    'installable': True,
    'application': True,
    'assets': {},
    'license': 'LGPL-3',
}
