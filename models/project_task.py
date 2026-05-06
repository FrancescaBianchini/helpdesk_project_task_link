# -*- coding: utf-8 -*-
from odoo import models, fields, _


class ProjectTask(models.Model):
    _inherit = 'project.task'

    helpdesk_ticket_id = fields.Many2one(
        comodel_name='helpdesk.ticket',
        string='Ticket Helpdesk',
        ondelete='set null',
        index=True,
        copy=False,
        help="Ticket Helpdesk dal quale e' stato generato questo task.",
    )

    # ------------------------------------------------------------------
    # Campo custom replicato dal ticket Helpdesk.
    # Se Odoo Studio ha gia' creato lo stesso campo su project.task,
    # rimuovere la dichiarazione qui sotto per evitare conflitti.
    # ------------------------------------------------------------------
    x_studio_cliente_indiretto = fields.Many2one(
        comodel_name='res.partner',
        string='Cliente indiretto',
        help="Cliente indiretto ereditato dal ticket Helpdesk di origine.",
    )

    def action_view_helpdesk_ticket(self):
        """Smart button: apre il ticket Helpdesk di origine."""
        self.ensure_one()
        if not self.helpdesk_ticket_id:
            return False
        return {
            'name': _('Ticket Helpdesk'),
            'type': 'ir.actions.act_window',
            'res_model': 'helpdesk.ticket',
            'view_mode': 'form',
            'res_id': self.helpdesk_ticket_id.id,
            'target': 'current',
        }
