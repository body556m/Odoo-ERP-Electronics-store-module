/** @odoo-module **/

console.log("ElectroStatistics module loaded");

import { Component, useState, onWillStart, onWillUnmount } from "@odoo/owl";
import { registry } from "@web/core/registry";
import { useService } from "@web/core/utils/hooks";

export class ElectroStatistics extends Component {
    setup() {
        this.orm = useService("orm");
        this.action = useService("action");

        this.state = useState({
            productsCount: 0,
            lastUpdated: "Never",
        });

        this.handleResize = () => {
            console.log("Current width: ", window.innerWidth);
        };

        onWillStart(async () => {
            this.state.productsCount = await this.orm.searchCount("product.template", []);
            const now = new Date();
            this.state.lastUpdated = now.toLocaleString();

            window.addEventListener('resize', this.handleResize);
        });

        onWillUnmount(() => {
            window.removeEventListener('resize', this.handleResize);
            console.log("Resize listener removed successfully");
        });
    }

    async incrementProducts() {
        await this.action.doAction({
            type: 'ir.actions.act_window',
            res_model: 'product.template',
            view_mode: 'form',
            views: [[false, 'form']],
            target: 'current',
        });
    }
}

ElectroStatistics.template = "electro_store.ElectroStatistics";

registry.category("actions").add("electro_store.electro_statistics", ElectroStatistics);
