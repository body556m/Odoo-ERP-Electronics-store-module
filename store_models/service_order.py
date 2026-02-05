from odoo import models, fields, api

class ElectroServiceOrder(models.Model):
    _name = 'electro.service.order'
    _description = 'Electronics Maintenance Service Order'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _rec_name = 'name'

    name = fields.Char(string='Service Reference', required=True, copy=False, readonly=True, default='New', tracking=True)
    customer_id = fields.Many2one('res.partner', string='Customer', required=True, tracking=True)
    product_name = fields.Char(string='Product Name / Model', required=True, tracking=True)
    description = fields.Text(string='Problem Description', required=True)
    start_date = fields.Date(string='Start Date', default=fields.Date.context_today)
    finish_date = fields.Date(string='Estimated Finish Date')
    state = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('finished', 'Finished'),
    ], default='new', tracking=True)

    def action_set_to_new(self):
        for rec in self:
            rec.state = 'new'

    def action_in_progress_service(self):
        for rec in self:
            rec.state = 'in_progress'

    def action_finish_service(self):
        for rec in self:
            rec.state = 'finished'


    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name', 'New') == 'New':
                vals['name'] = self.env['ir.sequence'].next_by_code('electro.service.order') or 'New'
        return super().create(vals_list)