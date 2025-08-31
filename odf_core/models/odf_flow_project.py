# -*- coding: utf-8 -*-
import logging
import os
from odoo import models, fields, api

_logger = logging.getLogger(__name__)

class OdfFlowProject(models.Model):
    """Model representing a project that links a source odf.connection to a
    destination odf.connection."""
    _name = 'odf.flow.project'
    _description = 'ODF Flow Project'

    name = fields.Char(required=True, help="The name of the flow project.")
    source_connection_id = fields.Many2one(
        'odf.connection',
        string="Source Connection",
        required=True,
        help="The source database connection for the flow."
    )
    destination_connection_id = fields.Many2one(
        'odf.connection',
        string="Destination Connection",
        required=True,
        help="The destination database connection for the flow."
    )
    flow_file_path = fields.Char(
        string="Flows YAML File Path",
        required=True,
        help="The absolute path to the flows.yml file on the server."
    )
    active = fields.Boolean(default=True, help="Whether this project is active and should be run by the cron job.")

    @api.model
    def _run_flow_projects(self):
        """
        Iterate through all active odf.flow.project records and execute the
        odoo-data-flow command.
        """
        projects = self.search([('active', '=', True)])
        for project in projects:
            command = f"odoo-data-flow --flow-file {project.flow_file_path}"
            _logger.info("Executing command: %s", command)
            exit_code = os.system(command)
            if exit_code != 0:
                _logger.error(
                    "Flow project '%s' failed with exit code %s.",
                    project.name,
                    exit_code
                )
