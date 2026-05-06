# -*- coding: utf-8 -*-
{
    'name': 'helpdesk_project_task_link',
    'version': '17.0.1.1.0',
    'category': 'Services/Helpdesk',
    'summary': "Crea task di progetto da ticket Helpdesk con link bidirezionale",
    'description': """
Helpdesk - Project Task Link
============================

Aggiunge al modulo Helpdesk EE un'azione per creare task di progetto a partire
da un ticket, mantenendo una relazione bidirezionale.

Funzionalita':
--------------
* Bottone "Crea task di progetto" nell'header del ticket Helpdesk e azione
  contestuale dal menu Azione.
* Wizard che chiede il progetto (lista dei progetti esistenti), il nome del
  task (default = nome ticket, modificabile) e crea il task copiando:
    - cliente (partner_id)
    - descrizione
    - x_studio_cliente_indiretto (campo custom Studio)
* Smart button su helpdesk.ticket che mostra i task collegati (con contatore).
* Smart button su project.task che apre il ticket Helpdesk di origine.
* Dopo la creazione il wizard apre direttamente il task appena generato.

Note di installazione:
----------------------
Il campo ``x_studio_cliente_indiretto`` e' un campo custom creato di norma con
Odoo Studio su helpdesk.ticket. Il modulo dichiara il campo omonimo anche su
project.task in modo da poter ricevere il valore. Se Studio ha gia' creato lo
stesso campo su project.task, rimuovere la dichiarazione in
``models/project_task.py`` per evitare conflitti.
""",
    'author': 'Progetti e Soluzioni',
    'website': 'https://www.progettiesoluzioni.it',
    'license': 'LGPL-3',
    'depends': [
        'helpdesk',
        'project',
    ],
    'data': [
        'security/helpdesk_project_task_link_security.xml',
        'security/ir.model.access.csv',
        'wizard/helpdesk_create_task_wizard_views.xml',
        'views/helpdesk_ticket_views.xml',
        'views/project_task_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
