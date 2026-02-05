from odoo import models, api

class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    def action_excel_purchase_report(self):
        return {
            'type': 'ir.actions.act_url',
            'url': '/electro_store/excel/purchase/%s' % (self.ids),
            'target': 'new',
        }
