from ast import literal_eval
from odoo import http
from odoo.http import request
import io
import xlsxwriter

class ExcelSaleOrder(http.Controller):
    @http.route('/electro_store/excel/sale/<string:order_ids>', type='http', auth='user')
    def download_excel_sale(self, order_ids):
        try:
            ids = literal_eval(order_ids)
        except (ValueError, SyntaxError):
            ids = order_ids
            
        orders = request.env['sale.order'].browse(ids)
        
        rep_file = io.BytesIO()
        workbook = xlsxwriter.Workbook(rep_file, {'in_memory': True})
        worksheet = workbook.add_worksheet('Sales Orders')
        
        header_format = workbook.add_format({'bold': True, 'bg_color': '#D3D3D3', 'border': 1, 'align': 'center'})
        string_format = workbook.add_format({'border': 1, 'align': 'center'})
        float_format = workbook.add_format({'num_format': '##,##0.00', 'border': 1, 'align': 'center'})
        date_format = workbook.add_format({'num_format': 'yyyy-mm-dd', 'border': 1, 'align': 'center'})

        headers = ['Order Ref', 'Customer', 'Order Date', 'Salesperson', 'Total Amount', 'Status']
        for col_num, header in enumerate(headers):
            worksheet.write(0, col_num, header, header_format)

        for row_num, order in enumerate(orders, start=1):
            worksheet.write(row_num, 0, order.name or '', string_format)
            worksheet.write(row_num, 1, order.partner_id.name or '', string_format)
            worksheet.write(row_num, 2, str(order.date_order.date()) if order.date_order else '', date_format)
            worksheet.write(row_num, 3, order.user_id.name or '', string_format)
            worksheet.write(row_num, 4, order.amount_total, float_format)
            worksheet.write(row_num, 5, dict(order._fields['state'].selection).get(order.state, order.state), string_format)

        workbook.close()
        rep_file.seek(0)
        
        file_name = 'sales_orders.xlsx'
        
        return request.make_response(
            rep_file.getvalue(),
            headers=[
                ('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'),
                ('Content-Disposition', f'attachment; filename={file_name}')])
