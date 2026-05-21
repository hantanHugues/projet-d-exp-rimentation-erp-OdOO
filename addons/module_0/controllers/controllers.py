# -*- coding: utf-8 -*-
# from odoo import http


# class Module0(http.Controller):
#     @http.route('/module_0/module_0', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/module_0/module_0/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('module_0.listing', {
#             'root': '/module_0/module_0',
#             'objects': http.request.env['module_0.module_0'].search([]),
#         })

#     @http.route('/module_0/module_0/objects/<model("module_0.module_0"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('module_0.object', {
#             'object': obj
#         })

