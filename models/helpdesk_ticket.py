# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class HelpdeskTicket(models.Model):
    _inherit = 'helpdesk.ticket'

    project_task_ids = fields.One2many(
        comodel_name='project.task',
        inverse_name='helpdesk_ticket_id',
        string='Task di progetto collegati',
    )
    project_task_count = fields.Integer(
        string='Numero task collegati',
        compute='_compute_project_task_count',
    )

    @api.depends('project_task_ids')
    def _compute_project_task_count(self):
        for ticket in self:
            ticket.project_task_count = len(ticket.project_task_ids)

    def action_open_create_task_wizard(self):
        """Apre il wizard di creazione task partendo dal ticket corrente."""
        self.ensure_one()
        return {
            'name': _('Crea task di progetto'),
            'type': 'ir.actions.act_window',
            'res_model': 'helpdesk.create.task.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_ticket_id': self.id,
                'default_task_name': self.name,
                'default_partner_id': self.partner_id.id,
                'default_description': self.description,
            },
        }

    def action_view_project_tasks(self):
        """Smart button: apre i task di progetto collegati al ticket."""
        self.ensure_one()
        action = self.env['ir.actions.act_window']._for_xml_id(
            'project.action_view_task'
        )
        action['domain'] = [('helpdesk_ticket_id', '=', self.id)]
        action['context'] = {
            'default_helpdesk_ticket_id': self.id,
            'default_partner_id': self.partner_id.id,
        }
        # Se esiste un solo task collegato apriamolo direttamente in form
        if len(self.project_task_ids) == 1:
            action.update({
                'view_mode': 'form',
                'res_id': self.project_task_ids.id,
                'views': [(False, 'form')],
            })
        return action
