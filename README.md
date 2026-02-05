# Odoo-ERP-Electronics-store-module
An ERP-based Electronics Store Management System built with Odoo to manage products, inventory, sales, customers, vendors, and accounting workflows in a modular and scalable architecture.


## 📘 About

This repository contains a custom Odoo module that implements a complete **Electronics Store ERP System**.  
It is designed to help retail and wholesale electronics businesses manage core operations including product and inventory management, sales and POS workflows, customer and vendor records, financial transactions, and reporting — all within the Odoo ERP framework.


## 🚀 Features

### 📦 Product & Inventory
- Manage electronics products with categories, attributes, and pricing.
- Real-time inventory tracking with support for warehouses and locations.
- Automated stock updates on sales/purchases.

### 🛒 Sales & Point of Sale (POS)
- Manage quotations, sales orders, and POS transactions.
- Integrated barcode scanning support.
- Pricing rules, promotions, and discounts.

### 👥 Customers & Vendors
- Full CRM integration for customer profiles and communication.
- Supplier management and purchase orders.

### 📊 Accounting & Finance
- Invoicing, payments, and ledger tracking.
- Financial reports integration with Odoo accounting.

### 📄 Workflows & Automation
- Automated sequencing for documents.
- Workflow rules for stock reservations and order confirmations.


## 🧱 Module Structure

controllers/   — HTTP controllers (API endpoints / web interactions)
data/          — Default configuration data (e.g., sequences, default records)
i18n/          — Translation files for multi-language support
reports/       — QWeb reports (PDF/XLSX templates)
security/      — Access rights and record rules
static/        — Static assets (CSS / JS / images)
store_models/  — Python models defining ERP logic for products, partners, orders, etc.
views/         — XML views for forms, lists, menus, actions
wizards/       — Wizard dialogs (multi-step forms)
__manifest__.py— Module metadata and dependencies
