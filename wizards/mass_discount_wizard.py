from odoo import models, fields, api

class MassDiscountWizard(models.TransientModel):
    _name = 'mass.discount.wizard'
    _description = 'Mass Discount Wizard'

    discount_percentage = fields.Float(string='Discount Percentage', required=True)

    def action_apply_discount(self):
        self.ensure_one()
        active_ids = self.env.context.get('active_ids', [])
        products = self.env['product.template'].browse(active_ids)
        for product in products:
            new_price = product.list_price * (1 - self.discount_percentage / 100)
            product.write({'list_price': new_price})
        return {'type': 'ir.actions.act_window_close'}
