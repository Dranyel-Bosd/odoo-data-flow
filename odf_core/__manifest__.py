{
    'name': 'ODF Core',
    'version': '16.0.1.0.0',
    'category': 'Generic Modules',
    'author': 'Jules',
    'website': 'https://github.com/the-agent-protocol/odoo-data-flow',
    'license': 'AGPL-3',
    'summary': 'Core module for Odoo Data Flow integration.',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'views/odf_connection_views.xml',
        'views/odf_flow_project_views.xml',
        'data/ir_cron_data.xml',
    ],
    'installable': True,
    'application': False,
}
