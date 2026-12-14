"""مولّد تلقائياً — مكتبة pipedrive لـ APL.

مكتبة pipedrive للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pipedrive، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIPEDRIVE_FUNCS = {
    "بيبيدريف_اكتيفيتيس_اكتيفيتيس": "pipedrive.activities.Activities",
    "بيبيدريف_اكتيفيتيس_اكتيفيتيس_إنشاء_اكتيفيتي": "pipedrive.activities.Activities.create_activity",
    "بيبيدريف_اكتيفيتيس_اكتيفيتيس_احذف_اكتيفيتي": "pipedrive.activities.Activities.delete_activity",
    "بيبيدريف_اكتيفيتيس_اكتيفيتيس_جلب_اكتيفيتي": "pipedrive.activities.Activities.get_activity",
    "بيبيدريف_اكتيفيتيس_اكتيفيتيس_جلب_اكتيفيتي_فيلدس": "pipedrive.activities.Activities.get_activity_fields",
    "بيبيدريف_اكتيفيتيس_اكتيفيتيس_جلب_كل_اكتيفيتيس": "pipedrive.activities.Activities.get_all_activities",
    "بيبيدريف_اكتيفيتيس_اكتيفيتيس_حدّث_اكتيفيتي": "pipedrive.activities.Activities.update_activity",
    "بيبيدريف_برودوكتس_برودوكتس": "pipedrive.products.Products",
    "بيبيدريف_برودوكتس_برودوكتس_إنشاء_ضرب": "pipedrive.products.Products.create_product",
    "بيبيدريف_برودوكتس_برودوكتس_احذف_ضرب": "pipedrive.products.Products.delete_product",
    "بيبيدريف_برودوكتس_برودوكتس_جلب_ضرب": "pipedrive.products.Products.get_product",
    "بيبيدريف_برودوكتس_برودوكتس_جلب_ضرب_ديل": "pipedrive.products.Products.get_product_deal",
    "بيبيدريف_برودوكتس_برودوكتس_جلب_ضرب_فيلدس": "pipedrive.products.Products.get_product_fields",
    "بيبيدريف_برودوكتس_برودوكتس_جلب_كل_برودوكتس": "pipedrive.products.Products.get_all_products",
    "بيبيدريف_برودوكتس_برودوكتس_حدّث_ضرب": "pipedrive.products.Products.update_product",
    "بيبيدريف_برودوكتس_برودوكتس_سيرتش_برودوكتس": "pipedrive.products.Products.search_products",
    "بيبيدريف_بيبيلينيس_بيبيلينيس": "pipedrive.pipelines.Pipelines",
    "بيبيدريف_بيبيلينيس_بيبيلينيس_جلب_بيبيلين": "pipedrive.pipelines.Pipelines.get_pipeline",
    "بيبيدريف_بيبيلينيس_بيبيلينيس_جلب_بيبيلين_ديلس": "pipedrive.pipelines.Pipelines.get_pipeline_deals",
    "بيبيدريف_بيبيلينيس_بيبيلينيس_جلب_كل_بيبيلينيس": "pipedrive.pipelines.Pipelines.get_all_pipelines",
    "بيبيدريف_بيرسونس_بيرسونس": "pipedrive.persons.Persons",
    "بيبيدريف_بيرسونس_بيرسونس_إنشاء_بيرسون": "pipedrive.persons.Persons.create_person",
    "بيبيدريف_بيرسونس_بيرسونس_احذف_بيرسون": "pipedrive.persons.Persons.delete_person",
    "بيبيدريف_بيرسونس_بيرسونس_جلب_بيرسون": "pipedrive.persons.Persons.get_person",
    "بيبيدريف_بيرسونس_بيرسونس_جلب_بيرسون_اكتيفيتيس": "pipedrive.persons.Persons.get_person_activities",
    "بيبيدريف_بيرسونس_بيرسونس_جلب_بيرسون_ديلس": "pipedrive.persons.Persons.get_person_deals",
    "بيبيدريف_بيرسونس_بيرسونس_جلب_بيرسون_فيلدس": "pipedrive.persons.Persons.get_person_fields",
    "بيبيدريف_بيرسونس_بيرسونس_جلب_كل_بيرسونس": "pipedrive.persons.Persons.get_all_persons",
    "بيبيدريف_بيرسونس_بيرسونس_حدّث_بيرسون": "pipedrive.persons.Persons.update_person",
    "بيبيدريف_بيرسونس_بيرسونس_سيرتش_بيرسونس": "pipedrive.persons.Persons.search_persons",
    "بيبيدريف_ديلس_ديلس": "pipedrive.deals.Deals",
    "بيبيدريف_ديلس_ديلس_أضف_بارتيسيبانتس_إلى_ديل": "pipedrive.deals.Deals.add_participants_to_deal",
    "بيبيدريف_ديلس_ديلس_أضف_ضرب_إلى_ديل": "pipedrive.deals.Deals.add_product_to_deal",
    "بيبيدريف_ديلس_ديلس_أضف_فولوير_إلى_ديل": "pipedrive.deals.Deals.add_follower_to_deal",
    "بيبيدريف_ديلس_ديلس_إنشاء_ديل": "pipedrive.deals.Deals.create_deal",
    "بيبيدريف_ديلس_ديلس_احذف_بارتيسيبانت_إلى_ديل": "pipedrive.deals.Deals.delete_participant_to_deal",
    "بيبيدريف_ديلس_ديلس_احذف_ديل": "pipedrive.deals.Deals.delete_deal",
    "بيبيدريف_ديلس_ديلس_احذف_فولوير_إلى_ديل": "pipedrive.deals.Deals.delete_follower_to_deal",
    "بيبيدريف_ديلس_ديلس_جلب_ديل": "pipedrive.deals.Deals.get_deal",
    "بيبيدريف_ديلس_ديلس_جلب_ديل_اكتيفيتيس": "pipedrive.deals.Deals.get_deal_activities",
    "بيبيدريف_ديلس_ديلس_جلب_ديل_بارتيسيبانتس": "pipedrive.deals.Deals.get_deal_participants",
    "بيبيدريف_ديلس_ديلس_جلب_ديل_برودوكتس": "pipedrive.deals.Deals.get_deal_products",
    "بيبيدريف_ديلس_ديلس_جلب_ديل_ديتيلس": "pipedrive.deals.Deals.get_deal_details",
    "بيبيدريف_ديلس_ديلس_جلب_ديل_فولويرس": "pipedrive.deals.Deals.get_deal_followers",
    "بيبيدريف_ديلس_ديلس_جلب_ديل_فيلدس": "pipedrive.deals.Deals.get_deal_fields",
    "بيبيدريف_ديلس_ديلس_جلب_ديل_ميل_ميساجيس": "pipedrive.deals.Deals.get_deal_mail_messages",
    "بيبيدريف_ديلس_ديلس_جلب_ديل_وبداتيس": "pipedrive.deals.Deals.get_deal_updates",
    "بيبيدريف_ديلس_ديلس_جلب_كل_ديلس": "pipedrive.deals.Deals.get_all_deals",
    "بيبيدريف_ديلس_ديلس_جلب_كل_ديلس_ويث_صفّي": "pipedrive.deals.Deals.get_all_deals_with_filter",
    "بيبيدريف_ديلس_ديلس_حدّث_ديل": "pipedrive.deals.Deals.update_deal",
    "بيبيدريف_ديلس_ديلس_دوبليكات_ديل": "pipedrive.deals.Deals.duplicate_deal",
    "بيبيدريف_ديلس_ديلس_سيرتش_ديلس": "pipedrive.deals.Deals.search_deals",
    "بيبيدريف_ريسينتس_ريسينتس": "pipedrive.recents.Recents",
    "بيبيدريف_ريسينتس_ريسينتس_جلب_ريسينت_تشانجيس": "pipedrive.recents.Recents.get_recent_changes",
    "بيبيدريف_ستاجيس_ستاجيس": "pipedrive.stages.Stages",
    "بيبيدريف_ستاجيس_ستاجيس_إنشاء_ستاج": "pipedrive.stages.Stages.create_stage",
    "بيبيدريف_ستاجيس_ستاجيس_احذف_ستاج": "pipedrive.stages.Stages.delete_stage",
    "بيبيدريف_ستاجيس_ستاجيس_جلب_ستاج": "pipedrive.stages.Stages.get_stage",
    "بيبيدريف_ستاجيس_ستاجيس_جلب_ستاج_ديلس": "pipedrive.stages.Stages.get_stage_deals",
    "بيبيدريف_ستاجيس_ستاجيس_جلب_كل_ستاجيس": "pipedrive.stages.Stages.get_all_stages",
    "بيبيدريف_ستاجيس_ستاجيس_حدّث_ستاج": "pipedrive.stages.Stages.update_stage",
    "بيبيدريف_سوبسكريبتيونس_سوبسكريبتيونس": "pipedrive.subscriptions.Subscriptions",
    "بيبيدريف_سوبسكريبتيونس_سوبسكريبتيونس_أضف_ريكورينج_سوبسكريبتيون": "pipedrive.subscriptions.Subscriptions.add_recurring_subscription",
    "بيبيدريف_سوبسكريبتيونس_سوبسكريبتيونس_أضف_ينستالمينت_سوبسكريبتيون": "pipedrive.subscriptions.Subscriptions.add_installment_subscription",
    "بيبيدريف_سوبسكريبتيونس_سوبسكريبتيونس_احذف_سوبسكريبتيون": "pipedrive.subscriptions.Subscriptions.delete_subscription",
    "بيبيدريف_سوبسكريبتيونس_سوبسكريبتيونس_جلب_ديل_سوبسكريبتيون": "pipedrive.subscriptions.Subscriptions.get_deal_subscription",
    "بيبيدريف_سوبسكريبتيونس_سوبسكريبتيونس_جلب_سوبسكريبتيون": "pipedrive.subscriptions.Subscriptions.get_subscription",
    "بيبيدريف_سوبسكريبتيونس_سوبسكريبتيونس_جلب_كل_بيمينتس": "pipedrive.subscriptions.Subscriptions.get_all_payments",
    "بيبيدريف_سوبسكريبتيونس_سوبسكريبتيونس_حدّث_ريكورينج_سوبسكريبتيون": "pipedrive.subscriptions.Subscriptions.update_recurring_subscription",
    "بيبيدريف_سوبسكريبتيونس_سوبسكريبتيونس_حدّث_ينستالمينت_سوبسكريبتيون": "pipedrive.subscriptions.Subscriptions.update_installment_subscription",
    "بيبيدريف_سوبسكريبتيونس_سوبسكريبتيونس_كانسيل_ريكورينج_سوبسكريبتيون": "pipedrive.subscriptions.Subscriptions.cancel_recurring_subscription",
    "بيبيدريف_عناصر_عناصر": "pipedrive.items.Items",
    "بيبيدريف_عناصر_عناصر_جلب_عنصر_سيرتش": "pipedrive.items.Items.get_item_search",
    "بيبيدريف_فيلتيرس_فيلتيرس": "pipedrive.filters.Filters",
    "بيبيدريف_فيلتيرس_فيلتيرس_إنشاء_صفّي": "pipedrive.filters.Filters.create_filter",
    "بيبيدريف_فيلتيرس_فيلتيرس_احذف_صفّي": "pipedrive.filters.Filters.delete_filter",
    "بيبيدريف_فيلتيرس_فيلتيرس_جلب_صفّي": "pipedrive.filters.Filters.get_filter",
    "بيبيدريف_فيلتيرس_فيلتيرس_جلب_كل_فيلتيرس": "pipedrive.filters.Filters.get_all_filters",
    "بيبيدريف_فيلتيرس_فيلتيرس_حدّث_صفّي": "pipedrive.filters.Filters.update_filter",
    "بيبيدريف_كلينت_كلينت": "pipedrive.client.Client",
    "بيبيدريف_كلينت_كلينت_اوثوريزاتيون_ورل": "pipedrive.client.Client.authorization_url",
    "بيبيدريف_كلينت_كلينت_ريفريش_توكين": "pipedrive.client.Client.refresh_token",
    "بيبيدريف_كلينت_كلينت_ضبط_ابي_توكين": "pipedrive.client.Client.set_api_token",
    "بيبيدريف_كلينت_كلينت_ضبط_اكسيس_توكين": "pipedrive.client.Client.set_access_token",
    "بيبيدريف_كلينت_كلينت_يكستشانج_كود": "pipedrive.client.Client.exchange_code",
    "بيبيدريف_ليدس_ليدس": "pipedrive.leads.Leads",
    "بيبيدريف_ليدس_ليدس_إنشاء_ليد": "pipedrive.leads.Leads.create_lead",
    "بيبيدريف_ليدس_ليدس_احذف_ليد": "pipedrive.leads.Leads.delete_lead",
    "بيبيدريف_ليدس_ليدس_جلب_كل_ليدس": "pipedrive.leads.Leads.get_all_leads",
    "بيبيدريف_ليدس_ليدس_جلب_ليد": "pipedrive.leads.Leads.get_lead",
    "بيبيدريف_ليدس_ليدس_جلب_ليد_ديتيلس": "pipedrive.leads.Leads.get_lead_details",
    "بيبيدريف_ليدس_ليدس_حدّث_ليد": "pipedrive.leads.Leads.update_lead",
    "بيبيدريف_ليدس_ليدس_سيرتش_ليدس": "pipedrive.leads.Leads.search_leads",
    "بيبيدريف_نوتيس_نوتيس": "pipedrive.notes.Notes",
    "بيبيدريف_نوتيس_نوتيس_إنشاء_نوت": "pipedrive.notes.Notes.create_note",
    "بيبيدريف_نوتيس_نوتيس_احذف_نوت": "pipedrive.notes.Notes.delete_note",
    "بيبيدريف_نوتيس_نوتيس_جلب_كل_نوتيس": "pipedrive.notes.Notes.get_all_notes",
    "بيبيدريف_نوتيس_نوتيس_جلب_نوت": "pipedrive.notes.Notes.get_note",
    "بيبيدريف_نوتيس_نوتيس_جلب_نوت_فيلدس": "pipedrive.notes.Notes.get_note_fields",
    "بيبيدريف_نوتيس_نوتيس_حدّث_نوت": "pipedrive.notes.Notes.update_note",
    "بيبيدريف_ورجانيزاتيونس_ورجانيزاتيونس": "pipedrive.organizations.Organizations",
    "بيبيدريف_ورجانيزاتيونس_ورجانيزاتيونس_إنشاء_ورجانيزاتيون": "pipedrive.organizations.Organizations.create_organization",
    "بيبيدريف_ورجانيزاتيونس_ورجانيزاتيونس_احذف_ورجانيزاتيون": "pipedrive.organizations.Organizations.delete_organization",
    "بيبيدريف_ورجانيزاتيونس_ورجانيزاتيونس_جلب_كل_ورجانيزاتيونس": "pipedrive.organizations.Organizations.get_all_organizations",
    "بيبيدريف_ورجانيزاتيونس_ورجانيزاتيونس_جلب_ورجانيزاتيون": "pipedrive.organizations.Organizations.get_organization",
    "بيبيدريف_ورجانيزاتيونس_ورجانيزاتيونس_جلب_ورجانيزاتيون_بيرسونس": "pipedrive.organizations.Organizations.get_organization_persons",
    "بيبيدريف_ورجانيزاتيونس_ورجانيزاتيونس_جلب_ورجانيزاتيون_فيلدس": "pipedrive.organizations.Organizations.get_organization_fields",
    "بيبيدريف_ورجانيزاتيونس_ورجانيزاتيونس_حدّث_ورجانيزاتيون": "pipedrive.organizations.Organizations.update_organization",
    "بيبيدريف_ورجانيزاتيونس_ورجانيزاتيونس_سيرتش_ورجانيزاتيونس": "pipedrive.organizations.Organizations.search_organizations",
    "بيبيدريف_وسيرس_وسيرس": "pipedrive.users.Users",
    "بيبيدريف_وسيرس_وسيرس_جلب_كل_وسيرس": "pipedrive.users.Users.get_all_users",
    "بيبيدريف_وسيرس_وسيرس_جلب_مي": "pipedrive.users.Users.get_me",
    "بيبيدريف_وسيرس_وسيرس_جلب_وسير": "pipedrive.users.Users.get_user",
    "بيبيدريف_ويبهوكس_ويبهوكس": "pipedrive.webhooks.Webhooks",
    "بيبيدريف_ويبهوكس_ويبهوكس_إنشاء_هوك_سوبسكريبتيون": "pipedrive.webhooks.Webhooks.create_hook_subscription",
    "بيبيدريف_ويبهوكس_ويبهوكس_احذف_هوك_سوبسكريبتيون": "pipedrive.webhooks.Webhooks.delete_hook_subscription",
    "بيبيدريف_ويبهوكس_ويبهوكس_جلب_هوكس_سوبسكريبتيون": "pipedrive.webhooks.Webhooks.get_hooks_subscription",
    "بيبيدريف_يكسيبتيونس_أساس_خطأ": "pipedrive.exceptions.BaseError",
    "بيبيدريف_يكسيبتيونس_باد_ريكويست_خطأ": "pipedrive.exceptions.BadRequestError",
    "بيبيدريف_يكسيبتيونس_تو_كثير_ريكويستس_خطأ": "pipedrive.exceptions.TooManyRequestsError",
    "بيبيدريف_يكسيبتيونس_جون_خطأ": "pipedrive.exceptions.GoneError",
    "بيبيدريف_يكسيبتيونس_سيرفيك_ونافيلابل_خطأ": "pipedrive.exceptions.ServiceUnavailableError",
    "بيبيدريف_يكسيبتيونس_فوربيدين_خطأ": "pipedrive.exceptions.ForbiddenError",
    "بيبيدريف_يكسيبتيونس_نوت_فاوند_خطأ": "pipedrive.exceptions.NotFoundError",
    "بيبيدريف_يكسيبتيونس_نوت_يمبليمينتيد_خطأ": "pipedrive.exceptions.NotImplementedError",
    "بيبيدريف_يكسيبتيونس_وناوثوريزيد_خطأ": "pipedrive.exceptions.UnauthorizedError",
    "بيبيدريف_يكسيبتيونس_ونبروسيسابل_ينتيتي_خطأ": "pipedrive.exceptions.UnprocessableEntityError",
    "بيبيدريف_يكسيبتيونس_ونسوبورتيد_ميديا_نوع_خطأ": "pipedrive.exceptions.UnsupportedMediaTypeError",
    "بيبيدريف_يكسيبتيونس_ونكنون_خطأ": "pipedrive.exceptions.UnknownError",
    "بيبيدريف_يكسيبتيونس_ينتيرنال_سيرفير_خطأ": "pipedrive.exceptions.InternalServerError",
}

PIPEDRIVE_CONSTS = {
    "بيبيدريف_كلينت_كلينت_BASE_URL": "pipedrive.client.Client.BASE_URL",
    "بيبيدريف_كلينت_كلينت_OAUTH_BASE_URL": "pipedrive.client.Client.OAUTH_BASE_URL",
}

IMPORT_MODULES = ['pipedrive', 'pipedrive.activities', 'pipedrive.client', 'pipedrive.deals', 'pipedrive.exceptions', 'pipedrive.filters', 'pipedrive.items', 'pipedrive.leads', 'pipedrive.notes', 'pipedrive.organizations', 'pipedrive.persons', 'pipedrive.pipelines', 'pipedrive.products', 'pipedrive.recents', 'pipedrive.stages', 'pipedrive.subscriptions', 'pipedrive.users', 'pipedrive.webhooks']
IMPORT_CHECK = r"(?<![\w.])(?:pipedrive)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIPEDRIVE_HELP = [
    "# pipedrive - مكتبة pipedrive للغة APL",
]

_PIPEDRIVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pipedrive_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIPEDRIVE_CONSTS:
        return PIPEDRIVE_CONSTS[word]
    if word in PIPEDRIVE_FUNCS:
        return PIPEDRIVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIPEDRIVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIPEDRIVE_TOKEN.sub(_pipedrive_replace, text)
