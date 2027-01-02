from odoo import http
from odoo.http import request


class FeminineForceFitness(http.Controller):
    """Read-only website. No payment, booking, record creation or personal data form."""

    @http.route("/fff", type="http", auth="public", website=True, sitemap=False, methods=["GET"])
    def home(self, **kwargs):
        response = request.render("fff_fitness_website.homepage")
        response.headers["X-Robots-Tag"] = "noindex, nofollow"
        response.headers["Cache-Control"] = "no-store"
        response.headers["Referrer-Policy"] = "no-referrer"
        return response
