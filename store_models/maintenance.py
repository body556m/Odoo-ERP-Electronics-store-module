from odoo import models, fields, api

class ElectroMaintenance(models.Model):
    _name = 'electronics.maintenance'
    _description = 'Maintenance Request'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Request Title', required=True, tracking=True)
    product_id = fields.Many2one('product.template', string='Product', required=True, tracking=True)
    description = fields.Text(string='Description')
    date = fields.Date(string='Request Date', default=fields.Date.context_today)
    action_needed = fields.Text(string='Action Needed')
    completion_date = fields.Date(string='Completion Date')
    state = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ], default='new', string='Status', tracking=True)
