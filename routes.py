from flask import render_template, redirect, url_for, flash
from flask_login import login_required, current_user

from . import posts
from .forms import PostForm

from app import db
from app.models import Post


@posts.route("/create", methods=["GET", "POST"])
@login_required
def create_post():

    form = PostForm()

    if form.validate_on_submit():

        post = Post(
            title=form.title.data,
            content=form.content.data,
            author=current_user
        )

        db.session.add(post)
        db.session.commit()

        flash("Post Created Successfully!")

        return redirect(url_for("main.home"))

    return render_template(
        "posts/create_post.html",
        form=form
    )
from flask import abort


@posts.route("/edit/<int:post_id>", methods=["GET", "POST"])
@login_required
def edit_post(post_id):

    post = Post.query.get_or_404(post_id)

    if post.author != current_user:
        abort(403)

    form = PostForm()

    if form.validate_on_submit():

        post.title = form.title.data
        post.content = form.content.data

        db.session.commit()

        flash("Post Updated Successfully!")

        return redirect(url_for("main.home"))

    elif not form.is_submitted():

        form.title.data = post.title
        form.content.data = post.content

    return render_template(
        "posts/create_post.html",
        form=form
    )
@posts.route("/delete/<int:post_id>")
@login_required
def delete_post(post_id):

    post = Post.query.get_or_404(post_id)

    if post.author != current_user:
        abort(403)

    db.session.delete(post)
    db.session.commit()

    flash("Post Deleted Successfully!")

    return redirect(url_for("main.home"))
from app.comments.forms import CommentForm


@posts.route("/<int:post_id>")
def view_post(post_id):

    post = Post.query.get_or_404(post_id)

    form = CommentForm()

    return render_template(
        "posts/post.html",
        post=post,
        form= CommentForm()
    )
