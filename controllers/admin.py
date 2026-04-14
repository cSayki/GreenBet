"""Admin controller — gestion des utilisateurs."""
from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
import models.user as UserModel

admin_bp = Blueprint("admin", __name__)


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if session.get("role") != "admin":
            flash("Accès réservé aux administrateurs.", "error")
            return redirect(url_for("main.index"))
        return f(*args, **kwargs)
    return decorated


@admin_bp.route("/admin/users")
@admin_required
def list_users():
    search = request.args.get("q", "").strip()
    users = UserModel.get_all(search=search)
    return render_template("admin/users.html", users=users, search=search)


@admin_bp.route("/admin/users/<int:user_id>/bannir", methods=["POST"])
@admin_required
def bannir(user_id: int):
    user = UserModel.get_by_id(user_id)
    if not user:
        flash("Utilisateur introuvable.", "error")
        return redirect(url_for("admin.list_users"))
    if user["role"] == "admin":
        flash("Impossible de bannir un administrateur.", "error")
        return redirect(url_for("admin.list_users"))

    new_statut = "actif" if user["statut"] == "banni" else "banni"
    UserModel.set_statut(user_id, new_statut)
    action = "débanni" if new_statut == "actif" else "banni"
    flash(f"Utilisateur {user['pseudo']} {action}.", "success")
    return redirect(url_for("admin.list_users"))


@admin_bp.route("/admin/users/<int:user_id>/supprimer", methods=["GET", "POST"])
@admin_required
def supprimer(user_id: int):
    user = UserModel.get_by_id(user_id)
    if not user:
        flash("Utilisateur introuvable.", "error")
        return redirect(url_for("admin.list_users"))
    if user["role"] == "admin":
        flash("Impossible de supprimer un administrateur.", "error")
        return redirect(url_for("admin.list_users"))

    if request.method == "POST":
        UserModel.delete(user_id)
        flash(f"Compte de {user['pseudo']} supprimé.", "success")
        return redirect(url_for("admin.list_users"))

    return render_template("admin/confirm_delete.html", user=user)


@admin_bp.route("/admin/users/<int:user_id>/role", methods=["POST"])
@admin_required
def changer_role(user_id: int):
    user = UserModel.get_by_id(user_id)
    if not user:
        flash("Utilisateur introuvable.", "error")
        return redirect(url_for("admin.list_users"))

    new_role = "admin" if user["role"] == "joueur" else "joueur"
    UserModel.set_role(user_id, new_role)
    flash(f"Rôle de {user['pseudo']} changé en {new_role}.", "success")
    return redirect(url_for("admin.list_users"))
