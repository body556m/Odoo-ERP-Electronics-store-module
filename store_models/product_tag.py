from odoo import models, fields, api


class ElectronicsProductTag(models.Model):
    _name = 'electronics.product.tag'
    _description = 'Electronics Product Tag'
    _rec_name = 'name'

    name = fields.Char(string='Tag Name', required=True)
    product_ids = fields.Many2many('product.template', string='Products')
    product_count = fields.Integer(string='Product Count', compute='_compute_product_count', store=True)
    product_names = fields.Char(string='Product Names', compute='_compute_product_names')

    @api.depends('product_ids')
    def _compute_product_count(self):
        for rec in self:
            rec.product_count = len(rec.product_ids)

    @api.depends('product_ids')
    def _compute_product_names(self):
        for rec in self:
            if rec.product_ids:
                names = rec.product_ids.mapped('name')
                rec.product_names = ', '.join(names[:5])
                if len(names) > 5:
                    rec.product_names += f' ... (+{len(names) - 5} more)'
            else:
                rec.product_names = 'No products'

    def action_view_products(self):
        self.ensure_one()
        return {
            'name': f'{self.name} Products',
            'type': 'ir.actions.act_window',
            'res_model': 'product.template',
            'view_mode': 'tree,form',
            'domain': [('tag_ids', 'in', [self.id])],
            'context': {'default_tag_ids': [(4, self.id)]},
        }