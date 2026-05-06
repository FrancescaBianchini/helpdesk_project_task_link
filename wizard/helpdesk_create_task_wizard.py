# -*- coding: utf-8 -*-
from odoo import models, fields, _
from odoo.exceptions import UserError


class HelpdeskCreateTaskWizard(models.TransientModel):
    _name = 'helpdesk.create.task.wizard'
    _description = "Wizard creazione Task di progetto da Ticket Helpdesk"

    ticket_id = fields.Many2one(
        comodel_name='helpdesk.ticket',
        string='Ticket di origine',
        required=True,
        readonly=True,
        ondelete='cascade',
    )
    project_id = fields.Many2one(
        comodel_name='project.project',
        string='Progetto',
        required=True,
        domain=[('active', '=', True)],
        help="Seleziona il progetto in cui creare il nuovo task.",
    )
    task_name = fields.Char(
        string='Nome task',
        required=True,
        help="Per default coincide con il nome del ticket; modificabile.",
    )
    partner_id = fields.Many2one(
        comodel_name='res.partner',
        string='Cliente',
        readonly=True,
    )
    description = fields.Html(
        string='Descrizione',
        readonly=True,
    )

    def action_create_task(self):
        """Crea il task nel progetto scelto e lo apre."""
        self.ensure_one()
        if not self.project_id:
            raise UserError(_("Seleziona un progetto in cui creare il task."))

        Task = self.env['project.task']
        ticket = self.ticket_id

        vals = {
            'name': self.task_name or ticket.name,
            'project_id': self.project_id.id,
            'partner_id': (self.partner_id or ticket.partner_id).id or False,
            'description': self.description or ticket.description,
            'helpdesk_ticket_id': ticket.id,
        }

        # Copia il campo custom x_studio_cliente_indiretto se presente
        # su entrambi i modelli (helpdesk.ticket -> project.task).
        field_name = 'x_studio_cliente_indiretto'
        if field_name in ticket._fields and field_name in Task._fields:
            value = ticket[field_name]
            # Many2one -> .id; tipi semplici (char, integer, ecc.) tal quale
            if hasattr(value, '_name') and hasattr(value, 'id'):
                vals[field_name] = value.id or False
            else:
                vals[field_name] = value

        task = Task.create(vals)

        # Notifica nel chatter del ticket
        ticket.message_post(
            body=_(
                "Creato task di progetto "
                "<a href=# data-oe-model=project.task data-oe-id=%(task_id)d>%(task_name)s</a> "
                "nel progetto <b>%(project_name)s</b>."
            ) % {
                'task_id': task.id,
                'task_name': task.name,
                'project_name': self.project_id.display_name,
            }
        )

        return {
            'name': _('Task'),
            'type': 'ir.actions.act_window',
            'res_model': 'project.task',
            'view_mode': 'form',
            'res_id': task.id,
            'target': 'current',
        }
