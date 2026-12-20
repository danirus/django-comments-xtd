from django.contrib import admin
from django.contrib.auth import logout
from django.contrib.staticfiles.urls import staticfiles_urlpatterns
from django.http.response import HttpResponseRedirect
from django.urls import include, path, reverse

from django_comments_xtd.conf import settings
from django_comments_xtd.views import ReactToCommentView, VoteOnCommentView

from .views import (
    AltReactToCommentView,
    AltVoteOnCommentView,
    BadFormView,
    FormJsView,
    HomepageView,
    MockupView,
    ModeratedJsView,
    ModeratedView,
    MutedView,
    PostedJsView,
    PostedView,
    PublishedJsView,
    ReplyComment2View,
    ReplyComment3View,
    discard_comment_v,
    preview_v,
    prose_v,
    redirect_flag,
)


def path_to_template(url_path):
    return path(
        url_path,
        MockupView.as_view(
            template_name=f"fixed/{url_path}.html",
            extra_context={"title": url_path},
        ),
        name=url_path,
    )


def logout_and_redirect(url_name):
    def _redirect(request):
        response = HttpResponseRedirect(reverse(url_name))
        logout(request)
        return response

    return _redirect


urlpatterns = [
    path("admin/", admin.site.urls),
    path("__cypress__/", include("django_cypress.urls")),
    path("comments/", include("django_comments_xtd.urls")),
    path("user/", include("shared.users.urls")),
    path("", include("prose.urls")),
    # The following is a very long entry, because it includes
    # all the URLs declared after.
    path(
        "",
        HomepageView.as_view(
            extra_context={
                # Step 1. Add an entry here if it's a mockup using the default theme.
                #         Otherwise scroll to find the appropriate list.
                "standard_views": [
                    {
                        "title": "01: Comments not allowed",
                        "url1": "01-def-light--comments-not-allowed",
                        "url2": "01-def-dark--comments-not-allowed",
                    },
                    {
                        "title": "02: form.html",
                        "url1": "02-def-light--comment-form",
                        "url2": "02-def-dark--comment-form",
                    },
                    {
                        "title": "03: form_js.html (does logout)",
                        "url1": "03-logout-and-def-light--comment-form-js",
                        "url2": "03-logout-and-def-dark--comment-form-js",
                    },
                    {
                        "title": "04: preview.html level 0 (does logout)",
                        "url1": "04-logout-and-def-light--preview-level-0",
                        "url2": "04-logout-and-def-dark--preview-level-0",
                    },
                    {
                        "title": "05: preview.html level 1 (does logout)",
                        "url1": "05-logout-and-def-light--preview-level-1",
                        "url2": "05-logout-and-def-dark--preview-level-1",
                    },
                    {
                        "title": "06: reply.html (without options)",
                        "url1": "06-def-light--reply",
                        "url2": "06-def-dark--reply",
                    },
                    {
                        "title": "07: reply.html (with votes, flags, reactions)",
                        "url1": "07-def-light--reply-ii",
                        "url2": "07-def-dark--reply-ii",
                    },
                    {
                        "title": "08: bad_form.html (JS)",
                        "url1": "08-def-light--bad-form",
                        "url2": "08-def-dark--bad-form",
                    },
                    {
                        "title": "09: discarded.html",
                        "url1": "09-def-light--discarded",
                        "url2": "09-def-dark--discarded",
                    },
                    {
                        "title": "10: flag.html, and return to comment",
                        "url1": "10-def-light--flag-comment",
                        "url2": "10-def-dark--flag-comment",
                    },
                    {
                        "title": "11: moderated.html",
                        "url1": "11-def-light--moderated",
                        "url2": "11-def-dark--moderated",
                    },
                    {
                        "title": "12: moderated_js.html (requires login)",
                        "url1": "12-def-light--moderated_js",
                        "url2": "12-def-dark--moderated_js",
                    },
                    {
                        "title": "13: muted.html",
                        "url1": "13-def-light--muted",
                        "url2": "13-def-dark--muted",
                    },
                    {
                        "title": "14: posted.html",
                        "url1": "14-def-light--posted",
                        "url2": "14-def-dark--posted",
                    },
                    {
                        "title": "15: posted_js.html (does logout)",
                        "url1": "15-logout-and-def-light--comment-posted-js",
                        "url2": "15-logout-and-def-dark--comment-posted-js",
                    },
                    {
                        "title": "16: published_js.html (requires login)",
                        "url1": "16-def-light--comment-published-js",
                        "url2": "16-def-dark--comment-published-js",
                    },
                    {
                        "title": "17: react.html & reacted.html (req login)",
                        "url1": "17-def-light--react-to-comment",
                        "url2": "17-def-dark--react-to-comment",
                    },
                    {
                        "title": "18: react.html & back to comment (req login)",
                        "url1": "18-def-light--react-to-comment",
                        "url2": "18-def-dark--react-to-comment",
                    },
                    {
                        "title": "19: vote.html and voted.html (req login)",
                        "url1": "19-def-light--vote-on-comment",
                        "url2": "19-def-dark--vote-on-comment",
                    },
                    {
                        "title": "20: vote.html & back to comment (req login)",
                        "url1": "20-def-light--vote-on-comment",
                        "url2": "20-def-dark--vote-on-comment",
                    },
                ],
                "default_theme_mockups": [
                    {
                        "title": "1 comment, level 0, options off",
                        "url1": "def-light--1-comment-level-0-options-off",
                        "url2": "def-dark--1-comment-level-0-options-off",
                    },
                    {
                        "title": "1 comment, level 0, options on",
                        "url1": "def-light--1-comment-level-0-options-on",
                        "url2": "def-dark--1-comment-level-0-options-on",
                    },
                    {
                        "title": "1 comment, level 0, options on, JS",
                        "url1": "def-light--1-comment-level-0-options-on-js",
                        "url2": "def-dark--1-comment-level-0-options-on-js",
                    },
                    {
                        "title": "N comments, level 0, options off",
                        "url1": "def-light--n-comments-level-0-options-off",
                        "url2": "def-dark--n-comments-level-0-options-off",
                    },
                    {
                        "title": "N comments, level 0, options on",
                        "url1": "def-light--n-comments-level-0-options-on",
                        "url2": "def-dark--n-comments-level-0-options-on",
                    },
                    {
                        "title": "N comments, level 0, options on, JS",
                        "url1": "def-light--n-comments-level-0-options-on-js",
                        "url2": "def-dark--n-comments-level-0-options-on-js",
                    },
                    {
                        "title": "N comments, levels 0-1, options off",
                        "url1": "def-light--n-comments-levels-0-1-options-off",
                        "url2": "def-dark--n-comments-levels-0-1-options-off",
                    },
                    {
                        "title": "N comments, levels 0-1, options on",
                        "url1": "def-light--n-comments-levels-0-1-options-on",
                        "url2": "def-dark--n-comments-levels-0-1-options-on",
                    },
                    {
                        "title": "N comments, levels 0-1, options on, JS",
                        "url1": "def-light--n-comments-levels-0-1-opts-on-js",
                        "url2": "def-dark--n-comments-levels-0-1-opts-on-js",
                    },
                    {
                        "title": "N comments, levels 0-2, options off",
                        "url1": "def-light--n-comments-levels-0-2-options-off",
                        "url2": "def-dark--n-comments-levels-0-2-options-off",
                    },
                    {
                        "title": "N comments, levels 0-2, options on",
                        "url1": "def-light--n-comments-levels-0-2-options-on",
                        "url2": "def-dark--n-comments-levels-0-2-options-on",
                    },
                    {
                        "title": "N comments, levels 0-2, options on, JS",
                        "url1": "def-light--n-comments-levels-0-2-opts-on-js",
                        "url2": "def-dark--n-comments-levels-0-2-opts-on-js",
                    },
                    {
                        "title": "N comments, levels 0-3, options off",
                        "url1": "def-light--n-comments-levels-0-3-options-off",
                        "url2": "def-dark--n-comments-levels-0-3-options-off",
                    },
                    {
                        "title": "N comments, levels 0-3, options on",
                        "url1": "def-light--n-comments-levels-0-3-options-on",
                        "url2": "def-dark--n-comments-levels-0-3-options-on",
                    },
                    {
                        "title": "N comments, levels 0-3, options on, JS",
                        "url1": "def-light--n-comments-levels-0-3-opts-on-js",
                        "url2": "def-dark--n-comments-levels-0-3-opts-on-js",
                    },
                ],
                "avatar_in_thread_theme_mockups": [
                    {
                        "title": "preview.html level 0 (does logout)",
                        "url1": "logout-and-ait-light--preview-level-0",
                        "url2": "logout-and-ait-dark--preview-level-0",
                    },
                    {
                        "title": "preview.html level 1 (does logout)",
                        "url1": "logout-and-ait-light--preview-level-1",
                        "url2": "logout-and-ait-dark--preview-level-1",
                    },
                    {
                        "title": "reply.html (without options)",
                        "url1": "ait-light--reply",
                        "url2": "ait-dark--reply",
                    },
                    {
                        "title": "reply.html (with votes, flags, reactions)",
                        "url1": "ait-light--reply-ii",
                        "url2": "ait-dark--reply-ii",
                    },
                    {
                        "title": "1 comment, level 0, options off",
                        "url1": "ait-light--1-comment-level-0-options-off",
                        "url2": "ait-dark--1-comment-level-0-options-off",
                    },
                    {
                        "title": "1 comment, level 0, options on",
                        "url1": "ait-light--1-comment-level-0-options-on",
                        "url2": "ait-dark--1-comment-level-0-options-on",
                    },
                    {
                        "title": "1 comment, level 0, options on, JS",
                        "url1": "ait-light--1-comment-level-0-options-on-js",
                        "url2": "ait-dark--1-comment-level-0-options-on-js",
                    },
                    {
                        "title": "N comments, level 0, options off",
                        "url1": "ait-light--n-comments-level-0-options-off",
                        "url2": "ait-dark--n-comments-level-0-options-off",
                    },
                    {
                        "title": "N comments, level 0, options on",
                        "url1": "ait-light--n-comments-level-0-options-on",
                        "url2": "ait-dark--n-comments-level-0-options-on",
                    },
                    {
                        "title": "N comments, level 0, options on, JS",
                        "url1": "ait-light--n-comments-level-0-options-on-js",
                        "url2": "ait-dark--n-comments-level-0-options-on-js",
                    },
                    {
                        "title": "N comments, levels 0-1, options off",
                        "url1": "ait-light--n-comments-levels-0-1-options-off",
                        "url2": "ait-dark--n-comments-levels-0-1-options-off",
                    },
                    {
                        "title": "N comments, levels 0-1, options on",
                        "url1": "ait-light--n-comments-levels-0-1-options-on",
                        "url2": "ait-dark--n-comments-levels-0-1-options-on",
                    },
                    {
                        "title": "N comments, levels 0-1, options on, JS",
                        "url1": "ait-light--n-comments-levels-0-1-opts-on-js",
                        "url2": "ait-dark--n-comments-levels-0-1-opts-on-js",
                    },
                    {
                        "title": "N comments, levels 0-2, options off",
                        "url1": "ait-light--n-comments-levels-0-2-options-off",
                        "url2": "ait-dark--n-comments-levels-0-2-options-off",
                    },
                    {
                        "title": "N comments, levels 0-2, options on",
                        "url1": "ait-light--n-comments-levels-0-2-options-on",
                        "url2": "ait-dark--n-comments-levels-0-2-options-on",
                    },
                    {
                        "title": "N comments, levels 0-2, options on, JS",
                        "url1": "ait-light--n-comments-levels-0-2-opts-on-js",
                        "url2": "ait-dark--n-comments-levels-0-2-opts-on-js",
                    },
                    {
                        "title": "N comments, levels 0-3, options off",
                        "url1": "ait-light--n-comments-levels-0-3-options-off",
                        "url2": "ait-dark--n-comments-levels-0-3-options-off",
                    },
                    {
                        "title": "N comments, levels 0-3, options on",
                        "url1": "ait-light--n-comments-levels-0-3-options-on",
                        "url2": "ait-dark--n-comments-levels-0-3-options-on",
                    },
                    {
                        "title": "N comments, levels 0-3, options on, JS",
                        "url1": "ait-light--n-comments-levels-0-3-opts-on-js",
                        "url2": "ait-dark--n-comments-levels-0-3-opts-on-js",
                    },
                ],
                "feedback_in_header_theme_mockups": [
                    {
                        "title": "preview.html level 0 (does logout)",
                        "url1": "logout-and-fih-light--preview-level-0",
                        "url2": "logout-and-fih-dark--preview-level-0",
                    },
                    {
                        "title": "preview.html level 1 (does logout)",
                        "url1": "logout-and-fih-light--preview-level-1",
                        "url2": "logout-and-fih-dark--preview-level-1",
                    },
                    {
                        "title": "reply.html (without options)",
                        "url1": "fih-light--reply",
                        "url2": "fih-dark--reply",
                    },
                    {
                        "title": "reply.html (with votes, flags, reactions)",
                        "url1": "fih-light--reply-ii",
                        "url2": "fih-dark--reply-ii",
                    },
                    {
                        "title": "1 comment, level 0, options off",
                        "url1": "fih-light--1-comment-level-0-options-off",
                        "url2": "fih-dark--1-comment-level-0-options-off",
                    },
                    {
                        "title": "1 comment, level 0, options on",
                        "url1": "fih-light--1-comment-level-0-options-on",
                        "url2": "fih-dark--1-comment-level-0-options-on",
                    },
                    {
                        "title": "1 comment, level 0, options on, JS",
                        "url1": "fih-light--1-comment-level-0-options-on-js",
                        "url2": "fih-dark--1-comment-level-0-options-on-js",
                    },
                    {
                        "title": "N comments, level 0, options off",
                        "url1": "fih-light--n-comments-level-0-options-off",
                        "url2": "fih-dark--n-comments-level-0-options-off",
                    },
                    {
                        "title": "N comments, level 0, options on",
                        "url1": "fih-light--n-comments-level-0-options-on",
                        "url2": "fih-dark--n-comments-level-0-options-on",
                    },
                    {
                        "title": "N comments, level 0, options on, JS",
                        "url1": "fih-light--n-comments-level-0-options-on-js",
                        "url2": "fih-dark--n-comments-level-0-options-on-js",
                    },
                    {
                        "title": "N comments, levels 0-1, options off",
                        "url1": "fih-light--n-comments-levels-0-1-options-off",
                        "url2": "fih-dark--n-comments-levels-0-1-options-off",
                    },
                    {
                        "title": "N comments, levels 0-1, options on",
                        "url1": "fih-light--n-comments-levels-0-1-options-on",
                        "url2": "fih-dark--n-comments-levels-0-1-options-on",
                    },
                    {
                        "title": "N comments, levels 0-1, options on, JS",
                        "url1": "fih-light--n-comments-levels-0-1-opts-on-js",
                        "url2": "fih-dark--n-comments-levels-0-1-opts-on-js",
                    },
                    {
                        "title": "N comments, levels 0-2, options off",
                        "url1": "fih-light--n-comments-levels-0-2-options-off",
                        "url2": "fih-dark--n-comments-levels-0-2-options-off",
                    },
                    {
                        "title": "N comments, levels 0-2, options on",
                        "url1": "fih-light--n-comments-levels-0-2-options-on",
                        "url2": "fih-dark--n-comments-levels-0-2-options-on",
                    },
                    {
                        "title": "N comments, levels 0-2, options on, JS",
                        "url1": "fih-light--n-comments-levels-0-2-opts-on-js",
                        "url2": "fih-dark--n-comments-levels-0-2-opts-on-js",
                    },
                    {
                        "title": "N comments, levels 0-3, options off",
                        "url1": "fih-light--n-comments-levels-0-3-options-off",
                        "url2": "fih-dark--n-comments-levels-0-3-options-off",
                    },
                    {
                        "title": "N comments, levels 0-3, options on",
                        "url1": "fih-light--n-comments-levels-0-3-options-on",
                        "url2": "fih-dark--n-comments-levels-0-3-options-on",
                    },
                    {
                        "title": "N comments, levels 0-3, options on, JS",
                        "url1": "fih-light--n-comments-levels-0-3-opts-on-js",
                        "url2": "fih-dark--n-comments-levels-0-3-opts-on-js",
                    },
                ],
                "avatar_in_header_theme_mockups": [
                    {
                        "title": "preview.html level 0 (does logout)",
                        "url1": "logout-and-aih-light--preview-level-0",
                        "url2": "logout-and-aih-dark--preview-level-0",
                    },
                    {
                        "title": "preview.html level 1 (does logout)",
                        "url1": "logout-and-aih-light--preview-level-1",
                        "url2": "logout-and-aih-dark--preview-level-1",
                    },
                    {
                        "title": "reply.html (without options)",
                        "url1": "aih-light--reply",
                        "url2": "aih-dark--reply",
                    },
                    {
                        "title": "reply.html (with votes, flags, reactions)",
                        "url1": "aih-light--reply-ii",
                        "url2": "aih-dark--reply-ii",
                    },
                    {
                        "title": "1 comment, level 0, options off",
                        "url1": "aih-light--1-comment-level-0-options-off",
                        "url2": "aih-dark--1-comment-level-0-options-off",
                    },
                    {
                        "title": "1 comment, level 0, options on",
                        "url1": "aih-light--1-comment-level-0-options-on",
                        "url2": "aih-dark--1-comment-level-0-options-on",
                    },
                    {
                        "title": "1 comment, level 0, options on, JS",
                        "url1": "aih-light--1-comment-level-0-options-on-js",
                        "url2": "aih-dark--1-comment-level-0-options-on-js",
                    },
                    {
                        "title": "N comments, level 0, options off",
                        "url1": "aih-light--n-comments-level-0-options-off",
                        "url2": "aih-dark--n-comments-level-0-options-off",
                    },
                    {
                        "title": "N comments, level 0, options on",
                        "url1": "aih-light--n-comments-level-0-options-on",
                        "url2": "aih-dark--n-comments-level-0-options-on",
                    },
                    {
                        "title": "N comments, level 0, options on, JS",
                        "url1": "aih-light--n-comments-level-0-options-on-js",
                        "url2": "aih-dark--n-comments-level-0-options-on-js",
                    },
                    {
                        "title": "N comments, levels 0-1, options off",
                        "url1": "aih-light--n-comments-levels-0-1-options-off",
                        "url2": "aih-dark--n-comments-levels-0-1-options-off",
                    },
                    {
                        "title": "N comments, levels 0-1, options on",
                        "url1": "aih-light--n-comments-levels-0-1-options-on",
                        "url2": "aih-dark--n-comments-levels-0-1-options-on",
                    },
                    {
                        "title": "N comments, levels 0-1, options on, JS",
                        "url1": "aih-light--n-comments-levels-0-1-opts-on-js",
                        "url2": "aih-dark--n-comments-levels-0-1-opts-on-js",
                    },
                    {
                        "title": "N comments, levels 0-2, options off",
                        "url1": "aih-light--n-comments-levels-0-2-options-off",
                        "url2": "aih-dark--n-comments-levels-0-2-options-off",
                    },
                    {
                        "title": "N comments, levels 0-2, options on",
                        "url1": "aih-light--n-comments-levels-0-2-options-on",
                        "url2": "aih-dark--n-comments-levels-0-2-options-on",
                    },
                    {
                        "title": "N comments, levels 0-2, options on, JS",
                        "url1": "aih-light--n-comments-levels-0-2-opts-on-js",
                        "url2": "aih-dark--n-comments-levels-0-2-opts-on-js",
                    },
                    {
                        "title": "N comments, levels 0-3, options off",
                        "url1": "aih-light--n-comments-levels-0-3-options-off",
                        "url2": "aih-dark--n-comments-levels-0-3-options-off",
                    },
                    {
                        "title": "N comments, levels 0-3, options on",
                        "url1": "aih-light--n-comments-levels-0-3-options-on",
                        "url2": "aih-dark--n-comments-levels-0-3-options-on",
                    },
                    {
                        "title": "N comments, levels 0-3, options on, JS",
                        "url1": "aih-light--n-comments-levels-0-3-opts-on-js",
                        "url2": "aih-dark--n-comments-levels-0-3-opts-on-js",
                    },
                ],
                "fixed": [
                    {
                        "title": "default theme, levels 0-1, options off",
                        "url1": "defn_light__n_comments_levels_0_1_options_off",
                        "url2": "defn_dark__n_comments_levels_0_1_options_off",
                    },
                    {
                        "title": "default theme, levels 0-2, options off",
                        "url1": "defn_light__n_comments_levels_0_2_options_off",
                        "url2": "defn_dark__n_comments_levels_0_2_options_off",
                    },
                    {
                        "title": "default theme, levels 0-3, options off",
                        "url1": "defn_light__n_comments_levels_0_3_options_off",
                        "url2": "defn_dark__n_comments_levels_0_3_options_off",
                    },
                    {
                        "title": "avatar_in_thread, levels 0-1, options off",
                        "url1": "aitn_light__n_comments_levels_0_1_options_off",
                        "url2": "aitn_dark__n_comments_levels_0_1_options_off",
                    },
                    {
                        "title": "avatar_in_thread, levels 0-2, options off",
                        "url1": "aitn_light__n_comments_levels_0_2_options_off",
                        "url2": "aitn_dark__n_comments_levels_0_2_options_off",
                    },
                    {
                        "title": "avatar_in_thread, levels 0-3, options off",
                        "url1": "aitn_light__n_comments_levels_0_3_options_off",
                        "url2": "aitn_dark__n_comments_levels_0_3_options_off",
                    },
                    {
                        "title": "feedback_in_header, levels 0-1, options off",
                        "url1": "fihn_light__n_comments_levels_0_1_options_off",
                        "url2": "fihn_dark__n_comments_levels_0_1_options_off",
                    },
                    {
                        "title": "feedback_in_header, levels 0-2, options off",
                        "url1": "fihn_light__n_comments_levels_0_2_options_off",
                        "url2": "fihn_dark__n_comments_levels_0_2_options_off",
                    },
                    {
                        "title": "feedback_in_header, levels 0-3, options off",
                        "url1": "fihn_light__n_comments_levels_0_3_options_off",
                        "url2": "fihn_dark__n_comments_levels_0_3_options_off",
                    },
                    {
                        "title": "avatar_in_header, levels 0-1, options off",
                        "url1": "aihn_light__n_comments_levels_0_1_options_off",
                        "url2": "aihn_dark__n_comments_levels_0_1_options_off",
                    },
                    {
                        "title": "avatar_in_header, levels 0-2, options off",
                        "url1": "aihn_light__n_comments_levels_0_2_options_off",
                        "url2": "aihn_dark__n_comments_levels_0_2_options_off",
                    },
                    {
                        "title": "avatar_in_header, levels 0-3, options off",
                        "url1": "aihn_light__n_comments_levels_0_3_options_off",
                        "url2": "aihn_dark__n_comments_levels_0_3_options_off",
                    },
                ],
            }
        ),
        name="homepage",
    ),
    # Default theme mockups.
    # Comments not allowed --------------------------------
    path(
        "01-def-light--comments-not-allowed",
        prose_v("ArticleCommentsL0", "comments-not-allowed"),
        {"theme": "", "cscheme": "light"},
        name="01-def-light--comments-not-allowed",
    ),
    path(
        "01-def-dark--comments-not-allowed",
        prose_v("ArticleCommentsL0", "comments-not-allowed"),
        {"theme": "", "cscheme": "dark"},
        name="01-def-dark--comments-not-allowed",
    ),
    # form.html -------------------------------------------
    path(
        "02-def-light--comment-form",
        prose_v("ArticleCommentsL0", "comment-form"),
        {"theme": "", "cscheme": "light"},
        name="02-def-light--comment-form",
    ),
    path(
        "02-def-dark--comment-form",
        prose_v("ArticleCommentsL0", "comment-form"),
        {"theme": "", "cscheme": "dark"},
        name="02-def-dark--comment-form",
    ),
    # form_js.html (does logout) --------------------------
    path(
        "03-def-light--comment-form-js",
        FormJsView.as_view(),
        {"theme": "", "cscheme": "light"},
        name="03-def-light--comment-form-js",
    ),
    path(
        "03-def-dark--comment-form-js",
        FormJsView.as_view(),
        {"theme": "", "cscheme": "dark"},
        name="03-def-dark--comment-form-js",
    ),
    path(
        "03-logout-and-def-light--comment-form-js",
        logout_and_redirect("03-def-light--comment-form-js"),
        name="03-logout-and-def-light--comment-form-js",
    ),
    path(
        "03-logout-and-def-dark--comment-form-js",
        logout_and_redirect("03-def-dark--comment-form-js"),
        name="03-logout-and-def-dark--comment-form-js",
    ),
    # preview.html level 0 (does logout) ------------------
    path(
        "04-def-light--preview-level-0",
        preview_v(reply_to=0),
        {"theme": "", "cscheme": "light"},
        name="04-def-light--preview-level-0",
    ),
    path(
        "04-def-dark--preview-level-0",
        preview_v(reply_to=0),
        {"theme": "", "cscheme": "dark"},
        name="04-def-dark--preview-level-0",
    ),
    path(
        "04-logout-and-def-light--preview-level-0",
        logout_and_redirect("04-def-light--preview-level-0"),
        name="04-logout-and-def-light--preview-level-0",
    ),
    path(
        "04-logout-and-def-dark--preview-level-0",
        logout_and_redirect("04-def-dark--preview-level-0"),
        name="04-logout-and-def-dark--preview-level-0",
    ),
    # preview.html level 1 (does logout) ------------------
    path(
        "05-def-light--preview-level-1",
        preview_v(reply_to=1),
        {"theme": "", "cscheme": "light"},
        name="05-def-light--preview-level-1",
    ),
    path(
        "05-def-dark--preview-level-1",
        preview_v(reply_to=1),
        {"theme": "", "cscheme": "dark"},
        name="05-def-dark--preview-level-1",
    ),
    path(
        "05-logout-and-def-light--preview-level-1",
        logout_and_redirect("05-def-light--preview-level-1"),
        name="05-logout-and-def-light--preview-level-1",
    ),
    path(
        "05-logout-and-def-dark--preview-level-1",
        logout_and_redirect("05-def-dark--preview-level-1"),
        name="05-logout-and-def-dark--preview-level-1",
    ),
    # reply.html (without options) ------------------------
    path(
        "06-def-light--reply",
        ReplyComment2View.as_view(),
        {"theme": "", "cscheme": "light"},
        name="06-def-light--reply",
    ),
    path(
        "06-def-dark--reply",
        ReplyComment2View.as_view(),
        {"theme": "", "cscheme": "dark"},
        name="06-def-dark--reply",
    ),
    # reply.html (with votes, flags, reactions) -----------
    path(
        "07-def-light--reply-ii",
        ReplyComment3View.as_view(),
        {"theme": "", "cscheme": "light"},
        name="07-def-light--reply-ii",
    ),
    path(
        "07-def-dark--reply-ii",
        ReplyComment3View.as_view(),
        {"theme": "", "cscheme": "dark"},
        name="07-def-dark--reply-ii",
    ),
    # bad_form.html (JS) ----------------------------------
    path(
        "08-def-light--bad-form",
        BadFormView.as_view(),
        {"theme": "", "cscheme": "light"},
        name="08-def-light--bad-form",
    ),
    path(
        "08-def-dark--bad-form",
        BadFormView.as_view(),
        {"theme": "", "cscheme": "dark"},
        name="08-def-dark--bad-form",
    ),
    # discarded.html --------------------------------------
    path(
        "09-def-light--discarded",
        discard_comment_v,
        {"theme": "", "cscheme": "light"},
        name="09-def-light--discarded",
    ),
    path(
        "09-def-dark--discarded",
        discard_comment_v,
        {"theme": "", "cscheme": "dark"},
        name="09-def-dark--discarded",
    ),
    # flag.html -------------------------------------------
    path(
        "10-def-light--flag-comment",
        redirect_flag,
        {"theme": "", "cscheme": "light"},
        name="10-def-light--flag-comment",
    ),
    path(
        "10-def-dark--flag-comment",
        redirect_flag,
        {"theme": "", "cscheme": "dark"},
        name="10-def-dark--flag-comment",
    ),
    # moderated.html --------------------------------------
    path(
        "11-def-light--moderated",
        ModeratedView.as_view(),
        {"theme": "", "cscheme": "light"},
        name="11-def-light--moderated",
    ),
    path(
        "11-def-dark--moderated",
        ModeratedView.as_view(),
        {"theme": "", "cscheme": "dark"},
        name="11-def-dark--moderated",
    ),
    # moderated_js.html -----------------------------------
    path(
        "12-def-light--moderated_js",
        ModeratedJsView.as_view(),
        {"theme": "", "cscheme": "light"},
        name="12-def-light--moderated_js",
    ),
    path(
        "12-def-dark--moderated_js",
        ModeratedJsView.as_view(),
        {"theme": "", "cscheme": "dark"},
        name="12-def-dark--moderated_js",
    ),
    # muted.html ------------------------------------------
    path(
        "13-def-light--muted",
        MutedView.as_view(),
        {"theme": "", "cscheme": "light"},
        name="13-def-light--muted",
    ),
    path(
        "13-def-dark--muted",
        MutedView.as_view(),
        {"theme": "", "cscheme": "dark"},
        name="13-def-dark--muted",
    ),
    # posted.html -----------------------------------------
    path(
        "14-def-light--posted",
        PostedView.as_view(),
        {"theme": "", "cscheme": "light"},
        name="14-def-light--posted",
    ),
    path(
        "14-def-dark--posted",
        PostedView.as_view(),
        {"theme": "", "cscheme": "dark"},
        name="14-def-dark--posted",
    ),
    # posted_js.html (does logout) ------------------------
    path(
        "15-def_light__comment_posted_js",
        PostedJsView.as_view(),
        {"theme": "", "cscheme": "light"},
        name="15-def_light__comment_posted_js",
    ),
    path(
        "15-def_dark__comment_posted_js",
        PostedJsView.as_view(),
        {"theme": "", "cscheme": "dark"},
        name="15-def_dark__comment_posted_js",
    ),
    path(
        "15-logout-and-def-light--comment-posted-js",
        logout_and_redirect("15-def_light__comment_posted_js"),
        name="15-logout-and-def-light--comment-posted-js",
    ),
    path(
        "15-logout-and-def-dark--comment-posted-js",
        logout_and_redirect("15-def_dark__comment_posted_js"),
        name="15-logout-and-def-dark--comment-posted-js",
    ),
    # published_js.html (requires login) ------------------
    path(
        "16-def-light--comment-published-js",
        PublishedJsView.as_view(),
        {"theme": "", "cscheme": "light"},
        name="16-def-light--comment-published-js",
    ),
    path(
        "16-def-dark--comment-published-js",
        PublishedJsView.as_view(),
        {"theme": "", "cscheme": "dark"},
        name="16-def-dark--comment-published-js",
    ),
    # react.html and reacted.html -------------------------
    path(
        "17-def-light--react-to-comment",
        ReactToCommentView.as_view(),
        {"theme": "", "cscheme": "light", "comment_id": 3},
        name="17-def-light--react-to-comment",
    ),
    path(
        "17-def-dark--react-to-comment",
        ReactToCommentView.as_view(),
        {"theme": "", "cscheme": "dark", "comment_id": 3},
        name="17-def-dark--react-to-comment",
    ),
    # react.html and back to comment -------------------------
    path(
        "18-def-light--react-to-comment",
        AltReactToCommentView.as_view(),
        {"theme": "", "cscheme": "light", "comment_id": 3},
        name="18-def-light--react-to-comment",
    ),
    path(
        "18-def-dark--react-to-comment",
        AltReactToCommentView.as_view(),
        {"theme": "", "cscheme": "dark", "comment_id": 3},
        name="18-def-dark--react-to-comment",
    ),
    # vote.html and voted.html ----------------------------
    path(
        "19-def-light--vote-on-comment",
        VoteOnCommentView.as_view(),
        {"theme": "", "cscheme": "light", "comment_id": 3},
        name="19-def-light--vote-on-comment",
    ),
    path(
        "19-def-dark--vote-on-comment",
        VoteOnCommentView.as_view(),
        {"theme": "", "cscheme": "dark", "comment_id": 3},
        name="19-def-dark--vote-on-comment",
    ),
    # vote.html and back to comment --------------------------
    path(
        "20-def-light--vote-on-comment",
        AltVoteOnCommentView.as_view(),
        {"theme": "", "cscheme": "light", "comment_id": 3},
        name="20-def-light--vote-on-comment",
    ),
    path(
        "20-def-dark--vote-on-comment",
        AltVoteOnCommentView.as_view(),
        {"theme": "", "cscheme": "dark", "comment_id": 3},
        name="20-def-dark--vote-on-comment",
    ),
    # ----------------------
    # -- 1 comment, level 0
    # -- options off
    path(
        "def-light--1-comment-level-0-options-off",
        prose_v("ArticleCommentsL0", "one-comment-options-off"),
        {"theme": "", "cscheme": "light"},
        name="def-light--1-comment-level-0-options-off",
    ),
    path(
        "def-dark--1-comment-level-0-options-off",
        prose_v("ArticleCommentsL0", "one-comment-options-off"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--1-comment-level-0-options-off",
    ),
    # -- options on
    path(
        "def-light--1-comment-level-0-options-on",
        prose_v("StoryCommentsL0", "one-comment-options-on"),
        {"theme": "", "cscheme": "light"},
        name="def-light--1-comment-level-0-options-on",
    ),
    path(
        "def-dark--1-comment-level-0-options-on",
        prose_v("StoryCommentsL0", "one-comment-options-on"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--1-comment-level-0-options-on",
    ),
    # -- options on-js
    path(
        "def-light--1-comment-level-0-options-on-js",
        prose_v("TaleCommentsL0", "one-comment-options-on-js"),
        {"theme": "", "cscheme": "light"},
        name="def-light--1-comment-level-0-options-on-js",
    ),
    path(
        "def-dark--1-comment-level-0-options-on-js",
        prose_v("TaleCommentsL0", "one-comment-options-on-js"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--1-comment-level-0-options-on-js",
    ),
    # -----------------------------
    # -- n-comments, level 0
    # -- options off
    path(
        "def-light--n-comments-level-0-options-off",
        prose_v("ArticleCommentsL0", "n-comments-options-off"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-level-0-options-off",
    ),
    path(
        "def-dark--n-comments-level-0-options-off",
        prose_v("ArticleCommentsL0", "n-comments-options-off"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-level-0-options-off",
    ),
    # -- options on
    path(
        "def-light--n-comments-level-0-options-on",
        prose_v("StoryCommentsL0", "n-comments-options-on"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-level-0-options-on",
    ),
    path(
        "def-dark--n-comments-level-0-options-on",
        prose_v("StoryCommentsL0", "n-comments-options-on"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-level-0-options-on",
    ),
    # -- options on-js
    path(
        "def-light--n-comments-level-0-options-on-js",
        prose_v("TaleCommentsL0", "n-comments-options-on-js"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-level-0-options-on-js",
    ),
    path(
        "def-dark--n-comments-level-0-options-on-js",
        prose_v("TaleCommentsL0", "n-comments-options-on-js"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-level-0-options-on-js",
    ),
    # -----------------------------
    # -- n-comments, levels 0-1
    # -- options off
    path(
        "def-light--n-comments-levels-0-1-options-off",
        prose_v("ArticleCommentsL1", "n-comments-options-off"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-levels-0-1-options-off",
    ),
    path(
        "def-dark--n-comments-levels-0-1-options-off",
        prose_v("ArticleCommentsL1", "n-comments-options-off"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-levels-0-1-options-off",
    ),
    # -- options on
    path(
        "def-light--n-comments-levels-0-1-options-on",
        prose_v("StoryCommentsL1", "n-comments-options-on"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-levels-0-1-options-on",
    ),
    path(
        "def-dark--n-comments-levels-0-1-options-on",
        prose_v("StoryCommentsL1", "n-comments-options-on"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-levels-0-1-options-on",
    ),
    # -- options on-js
    path(
        "def-light--n-comments-levels-0-1-opts-on-js",
        prose_v("TaleCommentsL1", "n-comments-options-on-js"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-levels-0-1-opts-on-js",
    ),
    path(
        "def-dark--n-comments-levels-0-1-opts-on-js",
        prose_v("TaleCommentsL1", "n-comments-options-on-js"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-levels-0-1-opts-on-js",
    ),
    # -----------------------------
    # -- n-comments, levels 0-2
    # -- options off
    path(
        "def-light--n-comments-levels-0-2-options-off",
        prose_v("ArticleCommentsL2", "n-comments-options-off"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-levels-0-2-options-off",
    ),
    path(
        "def-dark--n-comments-levels-0-2-options-off",
        prose_v("ArticleCommentsL2", "n-comments-options-off"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-levels-0-2-options-off",
    ),
    # -- options on
    path(
        "def-light--n-comments-levels-0-2-options-on",
        prose_v("StoryCommentsL2", "n-comments-options-on"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-levels-0-2-options-on",
    ),
    path(
        "def-dark--n-comments-levels-0-2-options-on",
        prose_v("StoryCommentsL2", "n-comments-options-on"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-levels-0-2-options-on",
    ),
    # -- options on-js
    path(
        "def-light--n-comments-levels-0-2-opts-on-js",
        prose_v("TaleCommentsL2", "n-comments-options-on-js"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-levels-0-2-opts-on-js",
    ),
    path(
        "def-dark--n-comments-levels-0-2-opts-on-js",
        prose_v("TaleCommentsL2", "n-comments-options-on-js"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-levels-0-2-opts-on-js",
    ),
    # -----------------------------
    # -- n-comments, levels 0-3
    # -- options off
    path(
        "def-light--n-comments-levels-0-3-options-off",
        prose_v("ArticleCommentsL3", "n-comments-options-off"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-levels-0-3-options-off",
    ),
    path(
        "def-dark--n-comments-levels-0-3-options-off",
        prose_v("ArticleCommentsL3", "n-comments-options-off"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-levels-0-3-options-off",
    ),
    # -- options on
    path(
        "def-light--n-comments-levels-0-3-options-on",
        prose_v("StoryCommentsL3", "n-comments-options-on"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-levels-0-3-options-on",
    ),
    path(
        "def-dark--n-comments-levels-0-3-options-on",
        prose_v("StoryCommentsL3", "n-comments-options-on"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-levels-0-3-options-on",
    ),
    # -- options on-js
    path(
        "def-light--n-comments-levels-0-3-opts-on-js",
        prose_v("TaleCommentsL3", "n-comments-options-on-js"),
        {"theme": "", "cscheme": "light"},
        name="def-light--n-comments-levels-0-3-opts-on-js",
    ),
    path(
        "def-dark--n-comments-levels-0-3-opts-on-js",
        prose_v("TaleCommentsL3", "n-comments-options-on-js"),
        {"theme": "", "cscheme": "dark"},
        name="def-dark--n-comments-levels-0-3-opts-on-js",
    ),
    ###########################
    # avatar_in_thread mockups.
    path(
        "ait_light__preview_level_0",
        preview_v(reply_to=0),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait_light__preview_level_0",
    ),
    path(
        "ait_dark__preview_level_0",
        preview_v(reply_to=0),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait_dark__preview_level_0",
    ),
    path(
        "logout-and-ait-light--preview-level-0",
        logout_and_redirect("ait_light__preview_level_0"),
        name="logout-and-ait-light--preview-level-0",
    ),
    path(
        "logout-and-ait-dark--preview-level-0",
        logout_and_redirect("ait_dark__preview_level_0"),
        name="logout-and-ait-dark--preview-level-0",
    ),
    # -------------------------------------------
    path(
        "ait_light__preview_level_1",
        preview_v(reply_to=1),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait_light__preview_level_1",
    ),
    path(
        "ait_dark__preview_level_1",
        preview_v(reply_to=1),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait_dark__preview_level_1",
    ),
    path(
        "logout-and-ait-light--preview-level-1",
        logout_and_redirect("ait_light__preview_level_1"),
        name="logout-and-ait-light--preview-level-1",
    ),
    path(
        "logout-and-ait-dark--preview-level-1",
        logout_and_redirect("ait_dark__preview_level_1"),
        name="logout-and-ait-dark--preview-level-1",
    ),
    # -------------------------------------------
    # Reply comment, avatar_in_thread.
    #
    path(
        "ait-light--reply",
        ReplyComment2View.as_view(),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--reply",
    ),
    path(
        "ait-dark--reply",
        ReplyComment2View.as_view(),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--reply",
    ),
    path(
        "ait-light--reply-ii",
        ReplyComment3View.as_view(),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--reply-ii",
    ),
    path(
        "ait-dark--reply-ii",
        ReplyComment3View.as_view(),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--reply-ii",
    ),
    # ----------------------
    # -- 1 comment, level 0
    # -- options off
    path(
        "ait-light--1-comment-level-0-options-off",
        prose_v("ArticleCommentsL0", "one-comment-options-off"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--1-comment-level-0-options-off",
    ),
    path(
        "ait-dark--1-comment-level-0-options-off",
        prose_v("ArticleCommentsL0", "one-comment-options-off"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--1-comment-level-0-options-off",
    ),
    # -- options on
    path(
        "ait-light--1-comment-level-0-options-on",
        prose_v("StoryCommentsL0", "one-comment-options-on"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--1-comment-level-0-options-on",
    ),
    path(
        "ait-dark--1-comment-level-0-options-on",
        prose_v("StoryCommentsL0", "one-comment-options-on"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--1-comment-level-0-options-on",
    ),
    # -- options on-js
    path(
        "ait-light--1-comment-level-0-options-on-js",
        prose_v("TaleCommentsL0", "one-comment-options-on-js"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--1-comment-level-0-options-on-js",
    ),
    path(
        "ait-dark--1-comment-level-0-options-on-js",
        prose_v("TaleCommentsL0", "one-comment-options-on-js"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--1-comment-level-0-options-on-js",
    ),
    # ------------------------------------------
    # -- avatar_in_thread, comment list, level 0
    path(
        "ait-light--n-comments-level-0-options-off",
        prose_v("ArticleCommentsL0", "n-comments-options-off"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-level-0-options-off",
    ),
    path(
        "ait-dark--n-comments-level-0-options-off",
        prose_v("ArticleCommentsL0", "n-comments-options-off"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-level-0-options-off",
    ),
    path(
        "ait-light--n-comments-level-0-options-on",
        prose_v("StoryCommentsL0", "n-comments-options-on"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-level-0-options-on",
    ),
    path(
        "ait-dark--n-comments-level-0-options-on",
        prose_v("StoryCommentsL0", "n-comments-options-on"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-level-0-options-on",
    ),
    # -- options on-js
    path(
        "ait-light--n-comments-level-0-options-on-js",
        prose_v("TaleCommentsL0", "n-comments-options-on-js"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-level-0-options-on-js",
    ),
    path(
        "ait-dark--n-comments-level-0-options-on-js",
        prose_v("TaleCommentsL0", "n-comments-options-on-js"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-level-0-options-on-js",
    ),
    # ---------------------------------------------
    # -- avatar_in_thread, comment list, levels 0-1
    path(
        "ait-light--n-comments-levels-0-1-options-off",
        prose_v("ArticleCommentsL1", "n-comments-options-off"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-levels-0-1-options-off",
    ),
    path(
        "ait-dark--n-comments-levels-0-1-options-off",
        prose_v("ArticleCommentsL1", "n-comments-options-off"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-levels-0-1-options-off",
    ),
    path(
        "ait-light--n-comments-levels-0-1-options-on",
        prose_v("StoryCommentsL1", "n-comments-options-on"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-levels-0-1-options-on",
    ),
    path(
        "ait-dark--n-comments-levels-0-1-options-on",
        prose_v("StoryCommentsL1", "n-comments-options-on"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-levels-0-1-options-on",
    ),
    # -- options on-js
    path(
        "ait-light--n-comments-levels-0-1-opts-on-js",
        prose_v("TaleCommentsL1", "n-comments-options-on-js"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-levels-0-1-opts-on-js",
    ),
    path(
        "ait-dark--n-comments-levels-0-1-opts-on-js",
        prose_v("TaleCommentsL1", "n-comments-options-on-js"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-levels-0-1-opts-on-js",
    ),
    # ---------------------------------------------
    # -- avatar_in_thread, comment list, levels 0-2
    path(
        "ait-light--n-comments-levels-0-2-options-off",
        prose_v("ArticleCommentsL2", "n-comments-options-off"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-levels-0-2-options-off",
    ),
    path(
        "ait-dark--n-comments-levels-0-2-options-off",
        prose_v("ArticleCommentsL2", "n-comments-options-off"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-levels-0-2-options-off",
    ),
    path(
        "ait-light--n-comments-levels-0-2-options-on",
        prose_v("StoryCommentsL2", "n-comments-options-on"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-levels-0-2-options-on",
    ),
    path(
        "ait-dark--n-comments-levels-0-2-options-on",
        prose_v("StoryCommentsL2", "n-comments-options-on"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-levels-0-2-options-on",
    ),
    # -- options on-js
    path(
        "ait-light--n-comments-levels-0-2-opts-on-js",
        prose_v("TaleCommentsL2", "n-comments-options-on-js"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-levels-0-2-opts-on-js",
    ),
    path(
        "ait-dark--n-comments-levels-0-2-opts-on-js",
        prose_v("TaleCommentsL2", "n-comments-options-on-js"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-levels-0-2-opts-on-js",
    ),
    # ---------------------------------------------
    # -- avatar_in_thread, comment list, levels 0-3
    path(
        "ait-light--n-comments-levels-0-3-options-off",
        prose_v("ArticleCommentsL3", "n-comments-options-off"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-levels-0-3-options-off",
    ),
    path(
        "ait-dark--n-comments-levels-0-3-options-off",
        prose_v("ArticleCommentsL3", "n-comments-options-off"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-levels-0-3-options-off",
    ),
    path(
        "ait-light--n-comments-levels-0-3-options-on",
        prose_v("StoryCommentsL3", "n-comments-options-on"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-levels-0-3-options-on",
    ),
    path(
        "ait-dark--n-comments-levels-0-3-options-on",
        prose_v("StoryCommentsL3", "n-comments-options-on"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-levels-0-3-options-on",
    ),
    # -- options on-js
    path(
        "ait-light--n-comments-levels-0-3-opts-on-js",
        prose_v("TaleCommentsL3", "n-comments-options-on-js"),
        {"theme": "avatar_in_thread", "cscheme": "light"},
        name="ait-light--n-comments-levels-0-3-opts-on-js",
    ),
    path(
        "ait-dark--n-comments-levels-0-3-opts-on-js",
        prose_v("TaleCommentsL3", "n-comments-options-on-js"),
        {"theme": "avatar_in_thread", "cscheme": "dark"},
        name="ait-dark--n-comments-levels-0-3-opts-on-js",
    ),
    # ##########################
    # feedback_in_header mockups.
    path(
        "fih_light__preview_level_0",
        preview_v(reply_to=0),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih_light__preview_level_0",
    ),
    path(
        "fih_dark__preview_level_0",
        preview_v(reply_to=0),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih_dark__preview_level_0",
    ),
    path(
        "logout-and-fih-light--preview-level-0",
        logout_and_redirect("fih_light__preview_level_0"),
        name="logout-and-fih-light--preview-level-0",
    ),
    path(
        "logout-and-fih-dark--preview-level-0",
        logout_and_redirect("fih_dark__preview_level_0"),
        name="logout-and-fih-dark--preview-level-0",
    ),
    # -------------------------------------------
    path(
        "fih_light__preview_level_1",
        preview_v(reply_to=1),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih_light__preview_level_1",
    ),
    path(
        "fih_dark__preview_level_1",
        preview_v(reply_to=1),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih_dark__preview_level_1",
    ),
    path(
        "logout-and-fih-light--preview-level-1",
        logout_and_redirect("fih_light__preview_level_1"),
        name="logout-and-fih-light--preview-level-1",
    ),
    path(
        "logout-and-fih-dark--preview-level-1",
        logout_and_redirect("fih_dark__preview_level_1"),
        name="logout-and-fih-dark--preview-level-1",
    ),
    # -------------------------------------------
    # Reply comment, feedback_in_header.
    #
    path(
        "fih-light--reply",
        ReplyComment2View.as_view(),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--reply",
    ),
    path(
        "fih-dark--reply",
        ReplyComment2View.as_view(),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--reply",
    ),
    path(
        "fih-light--reply-ii",
        ReplyComment3View.as_view(),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--reply-ii",
    ),
    path(
        "fih-dark--reply-ii",
        ReplyComment3View.as_view(),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--reply-ii",
    ),
    # ----------------------
    # -- 1 comment, level 0
    # -- options off
    path(
        "fih-light--1-comment-level-0-options-off",
        prose_v("ArticleCommentsL0", "one-comment-options-off"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--1-comment-level-0-options-off",
    ),
    path(
        "fih-dark--1-comment-level-0-options-off",
        prose_v("ArticleCommentsL0", "one-comment-options-off"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--1-comment-level-0-options-off",
    ),
    path(
        "fih-light--1-comment-level-0-options-on",
        prose_v("StoryCommentsL0", "one-comment-options-on"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--1-comment-level-0-options-on",
    ),
    path(
        "fih-dark--1-comment-level-0-options-on",
        prose_v("StoryCommentsL0", "one-comment-options-on"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--1-comment-level-0-options-on",
    ),
    # -- options on-js
    path(
        "fih-light--1-comment-level-0-options-on-js",
        prose_v("TaleCommentsL0", "one-comment-options-on-js"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--1-comment-level-0-options-on-js",
    ),
    path(
        "fih-dark--1-comment-level-0-options-on-js",
        prose_v("TaleCommentsL0", "one-comment-options-on-js"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--1-comment-level-0-options-on-js",
    ),
    # ------------------------------------------
    # -- feedback_in_header, comment list, level 0
    path(
        "fih-light--n-comments-level-0-options-off",
        prose_v("ArticleCommentsL0", "n-comments-options-off"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-level-0-options-off",
    ),
    path(
        "fih-dark--n-comments-level-0-options-off",
        prose_v("ArticleCommentsL0", "n-comments-options-off"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-level-0-options-off",
    ),
    path(
        "fih-light--n-comments-level-0-options-on",
        prose_v("StoryCommentsL0", "n-comments-options-on"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-level-0-options-on",
    ),
    path(
        "fih-dark--n-comments-level-0-options-on",
        prose_v("StoryCommentsL0", "n-comments-options-on"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-level-0-options-on",
    ),
    # -- options on-js
    path(
        "fih-light--n-comments-level-0-options-on-js",
        prose_v("TaleCommentsL0", "n-comments-options-on-js"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-level-0-options-on-js",
    ),
    path(
        "fih-dark--n-comments-level-0-options-on-js",
        prose_v("TaleCommentsL0", "n-comments-options-on-js"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-level-0-options-on-js",
    ),
    # ---------------------------------------------
    # -- feedback_in_header, comment list, levels 0-1
    path(
        "fih-light--n-comments-levels-0-1-options-off",
        prose_v("ArticleCommentsL1", "n-comments-options-off"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-levels-0-1-options-off",
    ),
    path(
        "fih-dark--n-comments-levels-0-1-options-off",
        prose_v("ArticleCommentsL1", "n-comments-options-off"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-levels-0-1-options-off",
    ),
    path(
        "fih-light--n-comments-levels-0-1-options-on",
        prose_v("StoryCommentsL1", "n-comments-options-on"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-levels-0-1-options-on",
    ),
    path(
        "fih-dark--n-comments-levels-0-1-options-on",
        prose_v(
            "StoryCommentsL1",
            "n-comments-options-on",
        ),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-levels-0-1-options-on",
    ),
    # -- options on-js
    path(
        "fih-light--n-comments-levels-0-1-opts-on-js",
        prose_v("TaleCommentsL1", "n-comments-options-on-js"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-levels-0-1-opts-on-js",
    ),
    path(
        "fih-dark--n-comments-levels-0-1-opts-on-js",
        prose_v("TaleCommentsL1", "n-comments-options-on-js"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-levels-0-1-opts-on-js",
    ),
    # ---------------------------------------------
    # -- feedback_in_header, comment list, levels 0-2
    path(
        "fih-light--n-comments-levels-0-2-options-off",
        prose_v("ArticleCommentsL2", "n-comments-options-off"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-levels-0-2-options-off",
    ),
    path(
        "fih-dark--n-comments-levels-0-2-options-off",
        prose_v("ArticleCommentsL2", "n-comments-options-off"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-levels-0-2-options-off",
    ),
    path(
        "fih-light--n-comments-levels-0-2-options-on",
        prose_v("StoryCommentsL2", "n-comments-options-on"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-levels-0-2-options-on",
    ),
    path(
        "fih-dark--n-comments-levels-0-2-options-on",
        prose_v("StoryCommentsL2", "n-comments-options-on"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-levels-0-2-options-on",
    ),
    # -- options on-js
    path(
        "fih-light--n-comments-levels-0-2-opts-on-js",
        prose_v("TaleCommentsL2", "n-comments-options-on-js"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-levels-0-2-opts-on-js",
    ),
    path(
        "fih-dark--n-comments-levels-0-2-opts-on-js",
        prose_v("TaleCommentsL2", "n-comments-options-on-js"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-levels-0-2-opts-on-js",
    ),
    # ---------------------------------------------
    # -- feedback_in_header, comment list, levels 0-3
    path(
        "fih-light--n-comments-levels-0-3-options-off",
        prose_v("ArticleCommentsL3", "n-comments-options-off"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-levels-0-3-options-off",
    ),
    path(
        "fih-dark--n-comments-levels-0-3-options-off",
        prose_v("ArticleCommentsL3", "n-comments-options-off"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-levels-0-3-options-off",
    ),
    path(
        "fih-light--n-comments-levels-0-3-options-on",
        prose_v("StoryCommentsL3", "n-comments-options-on"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-levels-0-3-options-on",
    ),
    path(
        "fih-dark--n-comments-levels-0-3-options-on",
        prose_v("StoryCommentsL3", "n-comments-options-on"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-levels-0-3-options-on",
    ),
    # -- options on-js
    path(
        "fih-light--n-comments-levels-0-3-opts-on-js",
        prose_v("TaleCommentsL3", "n-comments-options-on-js"),
        {"theme": "feedback_in_header", "cscheme": "light"},
        name="fih-light--n-comments-levels-0-3-opts-on-js",
    ),
    path(
        "fih-dark--n-comments-levels-0-3-opts-on-js",
        prose_v("TaleCommentsL3", "n-comments-options-on-js"),
        {"theme": "feedback_in_header", "cscheme": "dark"},
        name="fih-dark--n-comments-levels-0-3-opts-on-js",
    ),
    # ##########################
    # avatar_in_header mockups.
    path(
        "aih_light__preview_level_0",
        preview_v(reply_to=0),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih_light__preview_level_0",
    ),
    path(
        "aih_dark__preview_level_0",
        preview_v(reply_to=0),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih_dark__preview_level_0",
    ),
    path(
        "logout-and-aih-light--preview-level-0",
        logout_and_redirect("aih_light__preview_level_0"),
        name="logout-and-aih-light--preview-level-0",
    ),
    path(
        "logout-and-aih-dark--preview-level-0",
        logout_and_redirect("aih_dark__preview_level_0"),
        name="logout-and-aih-dark--preview-level-0",
    ),
    # -------------------------------------------
    path(
        "aih_light__preview_level_1",
        preview_v(reply_to=1),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih_light__preview_level_1",
    ),
    path(
        "aih_dark__preview_level_1",
        preview_v(reply_to=1),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih_dark__preview_level_1",
    ),
    path(
        "logout-and-aih-light--preview-level-1",
        logout_and_redirect("aih_light__preview_level_1"),
        name="logout-and-aih-light--preview-level-1",
    ),
    path(
        "logout-and-aih-dark--preview-level-1",
        logout_and_redirect("aih_dark__preview_level_1"),
        name="logout-and-aih-dark--preview-level-1",
    ),
    # -------------------------------------------
    # Reply comment, avatar_in_header.
    #
    path(
        "aih-light--reply",
        ReplyComment2View.as_view(),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--reply",
    ),
    path(
        "aih-dark--reply",
        ReplyComment2View.as_view(),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--reply",
    ),
    path(
        "aih-light--reply-ii",
        ReplyComment3View.as_view(),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--reply-ii",
    ),
    path(
        "aih-dark--reply-ii",
        ReplyComment3View.as_view(),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--reply-ii",
    ),
    # ----------------------
    # -- 1 comment, level 0
    # -- options off
    path(
        "aih-light--1-comment-level-0-options-off",
        prose_v("ArticleCommentsL0", "one-comment-options-off"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--1-comment-level-0-options-off",
    ),
    path(
        "aih-dark--1-comment-level-0-options-off",
        prose_v("ArticleCommentsL0", "one-comment-options-off"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--1-comment-level-0-options-off",
    ),
    path(
        "aih-light--1-comment-level-0-options-on",
        prose_v("StoryCommentsL0", "one-comment-options-on"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--1-comment-level-0-options-on",
    ),
    path(
        "aih-dark--1-comment-level-0-options-on",
        prose_v("StoryCommentsL0", "one-comment-options-on"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--1-comment-level-0-options-on",
    ),
    # -- options on-js
    path(
        "aih-light--1-comment-level-0-options-on-js",
        prose_v("TaleCommentsL0", "one-comment-options-on-js"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--1-comment-level-0-options-on-js",
    ),
    path(
        "aih-dark--1-comment-level-0-options-on-js",
        prose_v("TaleCommentsL0", "one-comment-options-on-js"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--1-comment-level-0-options-on-js",
    ),
    # ------------------------------------------
    # -- avatar_in_header, comment list, level 0
    path(
        "aih-light--n-comments-level-0-options-off",
        prose_v("ArticleCommentsL0", "n-comments-options-off"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-level-0-options-off",
    ),
    path(
        "aih-dark--n-comments-level-0-options-off",
        prose_v("ArticleCommentsL0", "n-comments-options-off"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-level-0-options-off",
    ),
    path(
        "aih-light--n-comments-level-0-options-on",
        prose_v("StoryCommentsL0", "n-comments-options-on"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-level-0-options-on",
    ),
    path(
        "aih-dark--n-comments-level-0-options-on",
        prose_v("StoryCommentsL0", "n-comments-options-on"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-level-0-options-on",
    ),
    # -- options on-js
    path(
        "aih-light--n-comments-level-0-options-on-js",
        prose_v("TaleCommentsL0", "n-comments-options-on-js"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-level-0-options-on-js",
    ),
    path(
        "aih-dark--n-comments-level-0-options-on-js",
        prose_v("TaleCommentsL0", "n-comments-options-on-js"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-level-0-options-on-js",
    ),
    # ---------------------------------------------
    # -- avatar_in_header, comment list, levels 0-1
    path(
        "aih-light--n-comments-levels-0-1-options-off",
        prose_v("ArticleCommentsL1", "n-comments-options-off"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-levels-0-1-options-off",
    ),
    path(
        "aih-dark--n-comments-levels-0-1-options-off",
        prose_v("ArticleCommentsL1", "n-comments-options-off"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-levels-0-1-options-off",
    ),
    path(
        "aih-light--n-comments-levels-0-1-options-on",
        prose_v("StoryCommentsL1", "n-comments-options-on"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-levels-0-1-options-on",
    ),
    path(
        "aih-dark--n-comments-levels-0-1-options-on",
        prose_v("StoryCommentsL1", "n-comments-options-on"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-levels-0-1-options-on",
    ),
    # -- options on-js
    path(
        "aih-light--n-comments-levels-0-1-opts-on-js",
        prose_v("TaleCommentsL1", "n-comments-options-on-js"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-levels-0-1-opts-on-js",
    ),
    path(
        "aih-dark--n-comments-levels-0-1-opts-on-js",
        prose_v("TaleCommentsL1", "n-comments-options-on-js"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-levels-0-1-opts-on-js",
    ),
    # ---------------------------------------------
    # -- avatar_in_header, comment list, levels 0-2
    path(
        "aih-light--n-comments-levels-0-2-options-off",
        prose_v("ArticleCommentsL2", "n-comments-options-off"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-levels-0-2-options-off",
    ),
    path(
        "aih-dark--n-comments-levels-0-2-options-off",
        prose_v("ArticleCommentsL2", "n-comments-options-off"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-levels-0-2-options-off",
    ),
    path(
        "aih-light--n-comments-levels-0-2-options-on",
        prose_v("StoryCommentsL2", "n-comments-options-on"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-levels-0-2-options-on",
    ),
    path(
        "aih-dark--n-comments-levels-0-2-options-on",
        prose_v("StoryCommentsL2", "n-comments-options-on"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-levels-0-2-options-on",
    ),
    # -- options on-js
    path(
        "aih-light--n-comments-levels-0-2-opts-on-js",
        prose_v("TaleCommentsL2", "n-comments-options-on-js"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-levels-0-2-opts-on-js",
    ),
    path(
        "aih-dark--n-comments-levels-0-2-opts-on-js",
        prose_v("TaleCommentsL2", "n-comments-options-on-js"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-levels-0-2-opts-on-js",
    ),
    # ---------------------------------------------
    # -- avatar_in_header, comment list, levels 0-3
    path(
        "aih-light--n-comments-levels-0-3-options-off",
        prose_v("ArticleCommentsL3", "n-comments-options-off"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-levels-0-3-options-off",
    ),
    path(
        "aih-dark--n-comments-levels-0-3-options-off",
        prose_v("ArticleCommentsL3", "n-comments-options-off"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-levels-0-3-options-off",
    ),
    path(
        "aih-light--n-comments-levels-0-3-options-on",
        prose_v(
            "StoryCommentsL3",
            "n-comments-options-on",
        ),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-levels-0-3-options-on",
    ),
    path(
        "aih-dark--n-comments-levels-0-3-options-on",
        prose_v("StoryCommentsL3", "n-comments-options-on"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-levels-0-3-options-on",
    ),
    # -- options on-js
    path(
        "aih-light--n-comments-levels-0-3-opts-on-js",
        prose_v("TaleCommentsL3", "n-comments-options-on-js"),
        {"theme": "avatar_in_header", "cscheme": "light"},
        name="aih-light--n-comments-levels-0-3-opts-on-js",
    ),
    path(
        "aih-dark--n-comments-levels-0-3-opts-on-js",
        prose_v("TaleCommentsL3", "n-comments-options-on-js"),
        {"theme": "avatar_in_header", "cscheme": "dark"},
        name="aih-dark--n-comments-levels-0-3-opts-on-js",
    ),
    # ##########################
    # Almost pure HTML mockups.
    path_to_template("defn_light__n_comments_levels_0_1_options_off"),
    path_to_template("defn_dark__n_comments_levels_0_1_options_off"),
    path_to_template("aitn_light__n_comments_levels_0_1_options_off"),
    path_to_template("aitn_dark__n_comments_levels_0_1_options_off"),
    path_to_template("fihn_light__n_comments_levels_0_1_options_off"),
    path_to_template("fihn_dark__n_comments_levels_0_1_options_off"),
    path_to_template("aihn_light__n_comments_levels_0_1_options_off"),
    path_to_template("aihn_dark__n_comments_levels_0_1_options_off"),
    path_to_template("defn_light__n_comments_levels_0_2_options_off"),
    path_to_template("defn_dark__n_comments_levels_0_2_options_off"),
    path_to_template("aitn_light__n_comments_levels_0_2_options_off"),
    path_to_template("aitn_dark__n_comments_levels_0_2_options_off"),
    path_to_template("fihn_light__n_comments_levels_0_2_options_off"),
    path_to_template("fihn_dark__n_comments_levels_0_2_options_off"),
    path_to_template("aihn_light__n_comments_levels_0_2_options_off"),
    path_to_template("aihn_dark__n_comments_levels_0_2_options_off"),
    path_to_template("defn_light__n_comments_levels_0_3_options_off"),
    path_to_template("defn_dark__n_comments_levels_0_3_options_off"),
    path_to_template("aitn_light__n_comments_levels_0_3_options_off"),
    path_to_template("aitn_dark__n_comments_levels_0_3_options_off"),
    path_to_template("fihn_light__n_comments_levels_0_3_options_off"),
    path_to_template("fihn_dark__n_comments_levels_0_3_options_off"),
    path_to_template("aihn_light__n_comments_levels_0_3_options_off"),
    path_to_template("aihn_dark__n_comments_levels_0_3_options_off"),
]

if settings.DEBUG:
    urlpatterns += staticfiles_urlpatterns()
