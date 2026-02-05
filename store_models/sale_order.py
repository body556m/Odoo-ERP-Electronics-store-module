from odoo import models, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    def action_excel_sale_report(self):
        return {
            'type': 'ir.actions.act_url',
            'url': '/electro_store/excel/sale/%s' % (self.ids),
            'target': 'new',
        }
