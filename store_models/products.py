from odoo import models, fields, api
from odoo.exceptions import UserError
import logging

_logger = logging.getLogger(__name__)

class ElectroProduct(models.Model):
    _inherit = 'product.template'

    brand_id = fields.Many2one('electronics.brand', string='Brand')
    features_ids = fields.Many2many('electronics.feature', string='Features')
    tag_ids = fields.Many2many('electronics.product.tag', string='Tags')
    vendor_id = fields.Many2one('res.partner', string='Vendor', domain=[('supplier_rank', '>', 0)])
    warranty = fields.Char(string='Warranty')
    maintenance_count = fields.Integer(compute='_compute_maintenance_count', string="Maintenance Count")

    def _compute_maintenance_count(self):
        for rec in self:
            rec.maintenance_count = self.env['electronics.maintenance'].search_count([('product_id', '=', rec.id)])

    def action_view_maintenance(self):
        self.ensure_one()
        return {
            'name': 'Maintenance Requests',
            'type': 'ir.actions.act_window',
            'res_model': 'electronics.maintenance',
            'view_mode': 'tree,form',
            'domain': [('product_id', '=', self.id)],
            'context': {'default_product_id': self.id},
        }

    @api.model
    def create(self, vals):
        return super(ElectroProduct, self).create(vals)

    def action_electro_statistics(self):
        return {
            'type': 'ir.actions.client',
            'tag': 'electro_store.electro_statistics',
            'name': 'Electro Store Statistics',
        }