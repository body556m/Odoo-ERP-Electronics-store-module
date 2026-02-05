from ast import literal_eval
from odoo import http
from odoo.http import request
import io
import xlsxwriter

class ExcelProducts(http.Controller):
    @http.route('/electro_store/excel/products/<string:product_ids>', type='http', auth='user')
    def download_excel_products(self, product_ids):
        try:
            ids = literal_eval(product_ids)
        except (ValueError, SyntaxError):
            ids = product_ids
            
        products = request.env['product.template'].browse(ids)
        
        rep_file = io.BytesIO()
        workbook = xlsxwriter.Workbook(rep_file, {'in_memory': True})
        worksheet = workbook.add_worksheet('Products')
        

        header_format = workbook.add_format({'bold': True, 'bg_color': 'yellow', 'border': 1, 'align': 'center'})
        string_format = workbook.add_format({'border': 1, 'align': 'center'})
        float_format = workbook.add_format({'num_format': '##,##0.00', 'border': 1, 'align': 'center'})
        int_format = workbook.add_format({'num_format': '##,##0', 'border': 1, 'align': 'center'})


        headers = ['Name', 'Internal Ref', 'Price', 'Qty Available', 'Brand', 'Vendor', 'Status', 'Warranty']
        for col_num, header in enumerate(headers):
            worksheet.write(0, col_num, header, header_format)

        for row_num, product in enumerate(products, start=1):
            status = 'Available' if product.qty_available > 0 else 'Out of Stock'
            
            worksheet.write(row_num, 0, product.name or '', string_format)
            worksheet.write(row_num, 1, product.default_code or '', string_format)
            worksheet.write(row_num, 2, product.list_price, float_format)
            worksheet.write(row_num, 3, product.qty_available, int_format)
            worksheet.write(row_num, 4, product.brand_id.name or '', string_format)
            worksheet.write(row_num, 5, product.vendor_id.name or '', string_format)
            worksheet.write(row_num, 6, status, string_format)
            worksheet.write(row_num, 7, product.warranty or '', string_format)

        workbook.close()
        rep_file.seek(0)
        
        file_name = 'products.xlsx'
        
        return request.make_response(
            rep_file.getvalue(),
            headers=[
                ('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'),
                ('Content-Disposition', f'attachment; filename={file_name}')])
