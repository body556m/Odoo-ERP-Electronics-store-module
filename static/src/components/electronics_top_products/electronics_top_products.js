/** @odoo-module **/

import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";
import { Component, useState, onWillStart } from "@odoo/owl";

export class ElectronicsTopProducts extends Component {
    setup() {
        this.state = useState({
            products: [],
        });
        this.rpc = useService("rpc");

        onWillStart(async () => {
            await this.loadTopProducts();
        });
    }

    async loadTopProducts() {
        try {
            const products = await this.rpc("/web/dataset/call_kw/product.template/search_read", {
                model: "product.template",
                method: "search_read",
                args: [],
                kwargs: {
                    domain: [],
                    fields: ["name", "list_price"],
                    order: "list_price desc",
                    limit: 5,
                },
            });
            this.state.products = products;
        } catch (error) {
            console.error("Error fetching top products:", error);
        }
    }
}

ElectronicsTopProducts.template = "electro_store.ElectronicsTopProducts";

registry.category("actions").add("electro_store.top_products", ElectronicsTopProducts);
