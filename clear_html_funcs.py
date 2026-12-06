"""مولّد تلقائياً — مكتبة clear_html لـ APL.

مكتبة clear_html للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clear_html، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLEAR_HTML_FUNCS = {
    "امسح_هتمل_بودي_انوتاتيونس_بودي_انوتاتيون": "clear_html.body_annotations.BodyAnnotation",
    "امسح_هتمل_بودي_انوتاتيونس_بودي_انوتاتيونس": "clear_html.body_annotations.BodyAnnotations",
    "امسح_هتمل_بودي_انوتاتيونس_بودي_انوتاتيونس_حمّل": "clear_html.body_annotations.BodyAnnotations.load",
    "امسح_هتمل_بودي_انوتاتيونس_بودي_انوتاتيونس_ساف": "clear_html.body_annotations.BodyAnnotations.save",
    "امسح_هتمل_فورماتيد_نص_فيجوريس_إنشاء_فيجوريس_فروم_يسولاتيد_فيجكابتيونس": "clear_html.formatted_text.figures.create_figures_from_isolated_figcaptions",
    "امسح_هتمل_فورماتيد_نص_فيجوريس_احذف_فيجوريس_ويثاوت_كونتينت": "clear_html.formatted_text.figures.remove_figures_without_content",
    "امسح_هتمل_فورماتيد_نص_فيجوريس_توب_ليفيل_ميديا_ويثين_فيجور": "clear_html.formatted_text.figures.top_level_media_within_figure",
    "امسح_هتمل_فورماتيد_نص_فيجوريس_فوس_فيجكابتيونس": "clear_html.formatted_text.figures.fuse_figcaptions",
    "امسح_هتمل_فورماتيد_نص_فيجوريس_كلين_داوبل_بر_ابوف_فيجكابتيون": "clear_html.formatted_text.figures.clean_double_br_above_figcaption",
    "امسح_هتمل_فورماتيد_نص_فيجوريس_كلين_فيجكابتيونس_هتمل": "clear_html.formatted_text.figures.clean_figcaptions_html",
    "امسح_هتمل_فورماتيد_نص_فيجوريس_ينفير_يمج_ورل_فروم_بيانات_سرك_اتر": "clear_html.formatted_text.figures.infer_img_url_from_data_src_attr",
    "امسح_هتمل_فورماتيد_نص_فيجوريس_ينكلوس_ميديا_ويثين_فيجور": "clear_html.formatted_text.figures.enclose_media_within_figure",
    "امسح_هتمل_فورماتيد_نص_كلينير_بودي_كلينير": "clear_html.formatted_text.cleaner.BodyCleaner",
    "امسح_هتمل_فورماتيد_نص_كلينير_بودي_كلينير_الو_يليمينت": "clear_html.formatted_text.cleaner.BodyCleaner.allow_element",
    "امسح_هتمل_فورماتيد_نص_مين_الموست_بريتي_فورمات": "clear_html.formatted_text.main.almost_pretty_format",
    "امسح_هتمل_فورماتيد_نص_مين_باراجرافي": "clear_html.formatted_text.main.paragraphy",
    "امسح_هتمل_فورماتيد_نص_مين_كلين_دوك": "clear_html.formatted_text.main.clean_doc",
    "امسح_هتمل_فورماتيد_نص_مين_ماك_لينكس_ابسولوت": "clear_html.formatted_text.main.make_links_absolute",
    "امسح_هتمل_فورماتيد_نص_هيدينجس_أدنى_هيدينج": "clear_html.formatted_text.headings.min_heading",
    "امسح_هتمل_فورماتيد_نص_هيدينجس_نورماليز_هيدينجس_ليفيل": "clear_html.formatted_text.headings.normalize_headings_level",
    "امسح_هتمل_فورماتيد_نص_هيدينجس_هيدينجس_نوديس": "clear_html.formatted_text.headings.headings_nodes",
    "امسح_هتمل_فورماتيد_نص_وتيلس_أسقط_تاج_بريسيرف_سباسينج": "clear_html.formatted_text.utils.drop_tag_preserve_spacing",
    "امسح_هتمل_فورماتيد_نص_وتيلس_احذف_يمبتي_تاجس": "clear_html.formatted_text.utils.remove_empty_tags",
    "امسح_هتمل_فورماتيد_نص_وتيلس_ترانسلات_تاجس": "clear_html.formatted_text.utils.translate_tags",
    "امسح_هتمل_فورماتيد_نص_وتيلس_جد_بريفياوس_نون_يمبتي_سيبلينج": "clear_html.formatted_text.utils.find_previous_non_empty_sibling",
    "امسح_هتمل_فورماتيد_نص_وتيلس_جمّع_ويث_بريفياوس_كونتينت_بلوك": "clear_html.formatted_text.utils.group_with_previous_content_block",
    "امسح_هتمل_فورماتيد_نص_وتيلس_داوبل_بر": "clear_html.formatted_text.utils.double_br",
    "امسح_هتمل_فورماتيد_نص_وتيلس_ضبط_ارتيكل_تاج_اس_روت": "clear_html.formatted_text.utils.set_article_tag_as_root",
    "امسح_هتمل_فورماتيد_نص_وتيلس_كلين_ينكومبليت_ستروكتوريس": "clear_html.formatted_text.utils.clean_incomplete_structures",
    "امسح_هتمل_فورماتيد_نص_وتيلس_كيل_تاج_كونتينت": "clear_html.formatted_text.utils.kill_tag_content",
    "امسح_هتمل_فورماتيد_نص_وتيلس_هل_فراسينج_كونتينت": "clear_html.formatted_text.utils.is_phrasing_content",
    "امسح_هتمل_فورماتيد_نص_وتيلس_هل_يمبتي": "clear_html.formatted_text.utils.is_empty",
    "امسح_هتمل_فورماتيد_نص_وتيلس_وراب_تاجس": "clear_html.formatted_text.utils.wrap_tags",
    "امسح_هتمل_فورماتيد_نص_وتيلس_يملك_نو_كونتينت": "clear_html.formatted_text.utils.has_no_content",
    "امسح_هتمل_كلين_ابلي_نص_يكسكلوسيونس": "clear_html.clean.apply_text_exclusions",
    "امسح_هتمل_كلين_استثناء_فيجكابتيون": "clear_html.clean.exclude_figcaption",
    "امسح_هتمل_كلين_كلين_نود": "clear_html.clean.clean_node",
    "امسح_هتمل_كلين_كلينيد_نود_إلى_نص": "clear_html.clean.cleaned_node_to_text",
    "امسح_هتمل_كلين_كلينيد_نود_إلى_هتمل": "clear_html.clean.cleaned_node_to_html",
    "امسح_هتمل_لكسمل_وتيلس_انسيستورس": "clear_html.lxml_utils.ancestors",
    "امسح_هتمل_لكسمل_وتيلس_بريف_نص": "clear_html.lxml_utils.prev_text",
    "امسح_هتمل_لكسمل_وتيلس_تشيلدرين_شريحة": "clear_html.lxml_utils.ChildrenSlice",
    "امسح_هتمل_لكسمل_وتيلس_تكرار_ديب_أول_بوست_وردير": "clear_html.lxml_utils.iter_deep_first_post_order",
    "امسح_هتمل_لكسمل_وتيلس_ديسيندانتس": "clear_html.lxml_utils.descendants",
    "امسح_هتمل_لكسمل_وتيلس_نص_يملك_كونتينت": "clear_html.lxml_utils.str_has_content",
    "امسح_هتمل_لكسمل_وتيلس_وراب_تشيلدرين_شريحة": "clear_html.lxml_utils.wrap_children_slice",
    "امسح_هتمل_لكسمل_وتيلس_وراب_يليمينت_كونتينت_ويث_تاج": "clear_html.lxml_utils.wrap_element_content_with_tag",
    "امسح_هتمل_لكسمل_وتيلس_وراب_يليمينت_ويث_تاج": "clear_html.lxml_utils.wrap_element_with_tag",
    "امسح_هتمل_لكسمل_وتيلس_يملك_ذيل": "clear_html.lxml_utils.has_tail",
    "امسح_هتمل_لكسمل_وتيلس_يملك_نص": "clear_html.lxml_utils.has_text",
    "امسح_هتمل_هتمل_يمبيدينجس_ينتيجرات_يمبيدينجس": "clear_html.html_embeddings.integrate_embeddings",
}

CLEAR_HTML_CONSTS = {
    "امسح_هتمل_بودي_انوتاتيونس_TYPE_تشيكينج": "clear_html.body_annotations.TYPE_CHECKING",
    "امسح_هتمل_فورماتيد_نص_فيجوريس_TYPE_تشيكينج": "clear_html.formatted_text.figures.TYPE_CHECKING",
    "امسح_هتمل_فورماتيد_نص_كلينير_TYPE_تشيكينج": "clear_html.formatted_text.cleaner.TYPE_CHECKING",
    "امسح_هتمل_فورماتيد_نص_مين_TYPE_تشيكينج": "clear_html.formatted_text.main.TYPE_CHECKING",
    "امسح_هتمل_فورماتيد_نص_هيدينجس_TYPE_تشيكينج": "clear_html.formatted_text.headings.TYPE_CHECKING",
    "امسح_هتمل_فورماتيد_نص_وتيلس_TYPE_تشيكينج": "clear_html.formatted_text.utils.TYPE_CHECKING",
    "امسح_هتمل_كلين_TYPE_تشيكينج": "clear_html.clean.TYPE_CHECKING",
    "امسح_هتمل_لكسمل_وتيلس_TYPE_تشيكينج": "clear_html.lxml_utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['clear_html', 'clear_html.body_annotations', 'clear_html.clean', 'clear_html.formatted_text.cleaner', 'clear_html.formatted_text.figures', 'clear_html.formatted_text.headings', 'clear_html.formatted_text.main', 'clear_html.formatted_text.utils', 'clear_html.html_embeddings', 'clear_html.lxml_utils']
IMPORT_CHECK = r"(?<![\w.])(?:clear_html)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLEAR_HTML_HELP = [
    "# clear_html - مكتبة clear_html للغة APL",
]

_CLEAR_HTML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clear_html_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLEAR_HTML_CONSTS:
        return CLEAR_HTML_CONSTS[word]
    if word in CLEAR_HTML_FUNCS:
        return CLEAR_HTML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLEAR_HTML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLEAR_HTML_TOKEN.sub(_clear_html_replace, text)
