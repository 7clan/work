from odoo import http
from odoo.http import request
from ..catalog import PACKAGES, demo_context

def render_preview(template, values=None):
    response = request.render("saudi_fitness_website." + template, values or {})
    response.headers["X-Robots-Tag"] = "noindex, nofollow"
    response.headers["Cache-Control"] = "no-store"
    response.headers["Referrer-Policy"] = "no-referrer"
    return response

class SaudiFitnessWebsite(http.Controller):
    @http.route("/fitness", type="http", auth="public", website=True, sitemap=False, methods=["GET"])
    def fitness_home(self, **kwargs):
        return render_preview("home", {"packages": PACKAGES})

    @http.route("/fitness/checkout", type="http", auth="public", website=True, sitemap=False, methods=["GET"])
    def fitness_checkout(self, **kwargs):
        args = request.httprequest.args
        query = {key: args.getlist(key) for key in ("package", "provider", "result") if key in args}
        return render_preview("checkout", demo_context(query))

    @http.route("/fitness/policies", type="http", auth="public", website=True, sitemap=False, methods=["GET"])
    def fitness_policies(self, **kwargs):
        return render_preview("policies")
