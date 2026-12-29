from django.contrib import admin
from django.utils.translation import gettext_lazy as _

from mycomments.models import MyComment

from django_comments_xtd.admin import XtdCommentsAdmin


class MyCommentAdmin(XtdCommentsAdmin):
    list_display = (
        "thread_level",
        "title",
        "cid",
        "name",
        "content_type",
        "object_pk",
        "submit_date",
        "followup",
        "is_public",
        "is_removed",
    )
    list_display_links = ("cid", "title")
    fieldsets = (
        (None, {"fields": ("content_type", "object_pk", "site")}),
        (
            _("Content"),
            {
                "fields": (
                    "title",
                    "user",
                    "user_name",
                    "user_email",
                    "user_url",
                    "comment",
                    "followup",
                )
            },
        ),
        (
            _("Metadata"),
            {
                "fields": (
                    "submit_date",
                    "ip_address",
                    "is_public",
                    "is_removed",
                )
            },
        ),
    )


admin.site.register(MyComment, MyCommentAdmin)
