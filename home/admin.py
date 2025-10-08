from django.contrib import admin

from .models import Voters, Vote, Block, VoteBackup, PoliticalParty, MiningInfo

admin.site.site_url = '/admin_home/'
# Register your models here.
class VotersAdmin(admin.ModelAdmin):
    readonly_fields = ('vote_done',)  # Make vote_done field readonly in the admin

admin.site.register(Voters, VotersAdmin)

class VoteAdmin(admin.ModelAdmin):
    exclude = ('vote_party_id',)  # Exclude the vote_party_id field from being displayed in the admin

admin.site.register(Vote, VoteAdmin)
#admin.site.register(Voters)
#admin.site.register(Vote)
admin.site.register(Block)
admin.site.register(VoteBackup)
admin.site.register(PoliticalParty)
admin.site.register(MiningInfo)


# from django.contrib import admin
# from django.urls import reverse
# from django.utils.translation import gettext_lazy as _
# from .models import Voters, Vote, Block, VoteBackup, PoliticalParty, MiningInfo


# class MyAdminSite(admin.AdminSite):
#     site_header = _("Blockchain Voting Admin")
#     site_title = _("Admin Panel")
#     index_title = _("Welcome to Blockchain Voting Admin")

#     def get_site_url(self):
#         """Override the get_site_url method to redirect 'View Site' to admin home."""
#         return reverse('admin_home')  # Redirect to 'admin_home' URL

# # Create an instance of your custom AdminSite
# admin_site = MyAdminSite(name="custom_admin")

# # Register your models with the custom admin site
# admin_site.register(Voters)
# admin_site.register(Vote)
# admin_site.register(Block)
# admin_site.register(VoteBackup)
# admin_site.register(PoliticalParty)
# admin_site.register(MiningInfo)


