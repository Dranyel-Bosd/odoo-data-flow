# -*- coding: utf-8 -*-
import base64
from odoo import models, fields, api

class OdfConnection(models.Model):
    """Model to store database connection details."""
    _name = 'odf.connection'
    _description = 'ODF Connection'

    name = fields.Char(required=True, help="A user-friendly name for the connection.")
    host = fields.Char(required=True, help="The hostname or IP address of the database server.")
    port = fields.Integer(required=True, help="The port number of the database server.")
    dbname = fields.Char(string="Database Name", required=True, help="The name of the database.")
    user = fields.Char(required=True, help="The username for connecting to the database.")
    password = fields.Char(
        compute='_compute_password',
        inverse='_inverse_password',
        help="The password for the database user. Stored encoded.",
    )
    password_stored = fields.Binary(string='Password (encoded)')

    @api.depends('password_stored')
    def _compute_password(self):
        for rec in self:
            rec.password = base64.b64decode(rec.password_stored).decode('utf-8') if rec.password_stored else False

    def _inverse_password(self):
        for rec in self:
            rec.password_stored = base64.b64encode(rec.password.encode('utf-8')) if rec.password else False
