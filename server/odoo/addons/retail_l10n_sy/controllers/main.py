from odoo import http


class RetailL10nSyWebsite(http.Controller):
    """Route /en_US/* (the pre-localization URL prefix) back to the canonical
    Arabic pages.

    Once en_US stopped being a website language, requests like /en_US/shop
    started 404-ing. 301 redirects keep bookmarks, search engines and any
    hard-coded links working: the language prefix is stripped and the page
    path is served under the canonical Arabic URL (e.g. /en_US/shop -> /shop).
    """

    @http.route('/en_US', type='http', auth='public', website=True)
    def redirect_en_root(self):
        return http.request.redirect('/', code=301)

    @http.route('/en_US/<path:path>', type='http', auth='public', website=True)
    def redirect_en(self, path):
        return http.request.redirect('/' + path, code=301)
