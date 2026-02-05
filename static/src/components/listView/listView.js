/** @odoo-module **/

import { Component, useState, onWillStart } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class ElectroListView extends Component {
    static template = "electro_store.ListView";

    setup() {
        this.orm = useService("orm");
        this.state = useState({
            products: [],
            newProduct: {
                name: "",
                price: 0,
                reference: "",
                brand: "",
                vendor: "",
                warranty: "",
            },
        });

        onWillStart(async () => {
            await this.loadProducts();
        });
    }

    async loadProducts() {
        const result = await this.orm.searchRead(
            "product.template",
            [],
            ["name", "list_price", "brand_id", "vendor_id", "warranty", "qty_available", "default_code", "features_ids", "tag_ids"],
            { limit: 50, order: "create_date desc" }
        );
        this.state.products = result;
    }

    async addProduct() {
        if (!this.state.newProduct.name) {
            alert("Please enter a product name!");
            return;
        }

        const productData = {
            name: this.state.newProduct.name,
            list_price: parseFloat(this.state.newProduct.price) || 0,
            detailed_type: 'product',
        };

        // Add reference code if provided
        if (this.state.newProduct.reference) {
            productData.default_code = this.state.newProduct.reference;
        }

        // Add warranty if provided
        if (this.state.newProduct.warranty) {
            productData.warranty = this.state.newProduct.warranty;
        }

        // Add brand if provided (simplified - just store as text for now)
        // In production, you might want to search/create brand records
        if (this.state.newProduct.brand) {
            // For now we'll skip brand_id to avoid complexity
            // You can enhance this later to search for existing brands
        }

        await this.orm.create("product.template", [productData]);

        // Reset form
        this.state.newProduct = {
            name: "",
            price: 0,
            reference: "",
            brand: "",
            vendor: "",
            warranty: "",
        };
        await this.loadProducts();
    }

    async deleteProduct(productId) {
        await this.orm.unlink("product.template", [productId]);
        await this.loadProducts();
    }
}

registry.category("actions").add("electro_store.action_products_list_view", ElectroListView);
