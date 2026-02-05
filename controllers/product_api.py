from urllib.parse import parse_qs
from odoo import http
from odoo.http import request
import json


class ProductApi(http.Controller):

    @http.route("/products/api", type="http", auth="none", methods=["POST"], csrf=False)
    def create_product(self):
        rq = request.httprequest.data.decode()
        data = json.loads(rq)
        if not data.get('name'):
            return request.make_json_response({
                "create record": "what's the name of the product?"
            }, status=400)
        try:
            res = request.env['product.product'].sudo().create(data)
            if res:
                return request.make_json_response({
                    "create record": "done",
                    "id": res.id
                }, status=201)
        except Exception as error:
            return request.make_json_response({
                "create record": str(error)
            }, status=400)

    @http.route("/products/api/json", type="json", auth="none", methods=["POST"], csrf=False)
    def create_product_json(self):
        req = request.httprequest.data.decode()
        data = json.loads(req)
        res = request.env['product.product'].sudo().create(data)
        if res:
            return {
                "id": res.id,
                "name": res.name,
                "code": res.default_code,
                "price": res.list_price
            }

    @http.route("/products/api/http/<int:product_id>", type="http", auth="none", methods=["PUT"], csrf=False)
    def update_product_http(self, product_id):
        try:
            product = request.env['product.product'].sudo().browse(product_id)
            if not product.exists():
                return request.make_json_response({
                    "update record": "the product that you mentioned is not found"
                }, status=404)
            req = request.httprequest.data.decode()
            data = json.loads(req)
            product.write(data)
            return request.make_json_response({
                "update record": "done",
                "id": product.id,
                "name": product.name
            }, status=200)
        except Exception as error:
            return request.make_json_response({
                "update record": str(error)
            }, status=400)

    @http.route("/products/api/http/<int:product_id>", type="http", auth="none", methods=["GET"], csrf=False)
    def get_product_http(self, product_id):
        try:
            product = request.env['product.product'].sudo().browse(product_id)
            if not product.exists():
                return request.make_json_response({
                    "get record": "the product that you mentioned is not found"
                }, status=404)
            return request.make_json_response({
                "get record": "done",
                "id": product.id,
                "name": product.name,
                "code": product.default_code,
                "price": product.list_price,
                "quantity": product.qty_available,
                "state": 'available' if product.qty_available > 0 else 'out_of_stock' 
            }, status=200)
        except Exception as error:
            return request.make_json_response({
                "get record": str(error)
            }, status=400)

    @http.route("/products/api/http/<int:product_id>", type="http", auth="none", methods=["DELETE"], csrf=False)
    def delete_product_http(self, product_id):
        try:
            product = request.env['product.product'].sudo().browse(product_id)
            if not product.exists():
                return request.make_json_response({
                    "delete record": "the product that you mentioned is not found"
                }, status=404)
            product.unlink()
            return request.make_json_response({
                "delete record": "done"
            }, status=200)
        except Exception as error:
            return request.make_json_response({
                "delete record": str(error)
            }, status=400)

    @http.route("/electronics/products/search", type="http", auth="none", methods=["GET"], csrf=False)
    def search_products(self):
        try:
            params = parse_qs(request.httprequest.query_string.decode('utf-8'))
            domain = []
            limit = 10
            page = 1
            offset = 0
            
            if params:
                limit_val = params.get('limit')
                if limit_val:
                    limit = int(limit_val[0])
                    
                offset_val = params.get('offset')
                if offset_val:
                    offset = int(offset_val[0])
                    
                page_val = params.get('page')
                if page_val:
                    page = int(page_val[0])
                    offset = (page - 1) * limit
                brand_val = params.get('brand_id')
                if brand_val:
                    domain += [('brand_id', '=', int(brand_val[0]))]
            
            product_obj = request.env['product.product'].sudo()
            total_count = product_obj.search_count(domain)
            products = product_obj.search(domain, limit=limit, offset=offset)
            
            if not products:
                return request.make_json_response({
                    "search record": "no products found",
                    "total_count": total_count
                }, status=404)
            
            total_pages = (total_count + limit - 1) // limit if limit > 0 else 1
                
            return request.make_json_response({
                "search record": "done",
                "total_count": total_count,
                "limit": limit,
                "page": page,
                "total_pages": total_pages,
                "products": [
                    {
                        "id": p.id,
                        "name": p.name,
                        "code": p.default_code,
                        "price": p.list_price,
                        "qty": p.qty_available
                    }
                    for p in products
                ]
            }, status=200)
        except Exception as error:
            return request.make_json_response({
                "search record": str(error)
            }, status=400)
