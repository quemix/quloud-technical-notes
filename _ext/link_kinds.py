"""Tell keyword links apart from references that name a section.

A ``:ref:`` link with its own text in running prose (``:ref:`格子定数<lattice-metric>```)
puts a link on a keyword of the sentence. Such keyword links are wrapped in
``<span class="keyword-link">`` so that a stylesheet can show them apart from the
other links: with ``QULOUD_PLAIN_KEYWORD_LINKS`` (conf.py) they take the text color
until the reader points at them. By default they keep the link color like the rest.

These ``:ref:`` links name a section and keep the usual link color:

* a link without its own text (``:ref:`lattice```), which shows the section title;
* a link in the **前提知識** (Prerequisites) line;
* a link at the start of a bullet item, as in the lists of related articles;
* a link written with ``:secref:``, which works like ``:ref:`` but marks a reference
  that names a section in a sentence, such as 「…は\\ :secref:`構造因子と回折強度<structure-factor>`\\ で扱う」.

The classification runs on the read doctree, after the English translation has
replaced the paragraphs, so the English edition follows the same rules as long as
its catalogs keep ``:secref:`` where the original has it.

With ``link_kinds_autolink`` (conf.py), the text of every keyword link becomes a term:
in each item of the page's table of contents (このページでは), that is, each h2 section
up to its first h3 and each h3 section, the first occurrence of a term gets the same
link, marked ``<span class="keyword-link auto-link">``. The lead of the article before
the first h2 is left alone. A term is not linked again in an item that already has a
keyword link with the same text, nor linked to the item itself or a section that
contains it. A term that links to more than one place is linked only where the
article itself uses a single one of them. A match must not continue a word: the
characters on both sides of it must not be of the same kind (kanji, katakana, or
letters and digits) as the ends of the term, so 格子 does not match inside 逆格子 or
格子点. Headings, captions, math, code, bold text, citations, footnotes and existing
links are not searched, nor the 関連資料 (related materials) and 参考文献 (references)
sections.
"""
import collections
import re

from docutils import nodes
from sphinx import addnodes

from cjk_linebreak import CJK

PREREQUISITE_LABELS = {'前提知識', 'Prerequisites'}
# Sections that list links and sources; automatic links are not added there.
LIST_SECTIONS = {'関連資料', '参考文献', 'Related Materials', 'Related Resources', 'References'}


def secref_role(name, rawtext, text, lineno, inliner, options=None, content=None):
    env = inliner.document.settings.env
    role = env.get_domain('std').role('ref')
    result, messages = role('ref', rawtext, text, lineno, inliner, options or {}, content or [])
    for node in result:
        for xref in node.findall(addnodes.pending_xref):
            xref['section_ref'] = True
    return result, messages


def _paragraph(node):
    while node is not None and not isinstance(node, nodes.paragraph):
        node = node.parent
    return node


def _names_section(xref):
    if not xref.get('refexplicit') or xref.get('section_ref'):
        return True
    paragraph = _paragraph(xref)
    if paragraph is None or not paragraph.children:
        return False
    first = paragraph.children[0]
    if isinstance(first, nodes.strong) and first.astext().strip() in PREREQUISITE_LABELS:
        return True
    if (isinstance(paragraph.parent, nodes.list_item)
            and isinstance(paragraph.parent.parent, nodes.bullet_list)
            and paragraph.parent.children[0] is paragraph
            and isinstance(first, addnodes.pending_xref)):
        return True
    return False


def _term(text):
    text = ' '.join(text.split())
    return re.sub(f'(?<=[{CJK}]) (?=[{CJK}])', '', text)


def mark_keyword_links(app, doctree):
    env = app.env
    if not hasattr(env, 'link_kinds_terms'):
        env.link_kinds_terms = {}
    terms = env.link_kinds_terms[env.docname] = []
    for xref in list(doctree.findall(addnodes.pending_xref)):
        if xref.get('refdomain') != 'std' or xref.get('reftype') != 'ref':
            continue
        if _names_section(xref):
            continue
        terms.append((_term(xref.astext()), xref['reftarget'].lower()))
        wrapper = nodes.inline(classes=['keyword-link'])
        xref.replace_self(wrapper)
        wrapper += xref


def purge_terms(app, env, docname):
    getattr(env, 'link_kinds_terms', {}).pop(docname, None)


def merge_terms(app, env, docnames, other):
    if not hasattr(env, 'link_kinds_terms'):
        env.link_kinds_terms = {}
    for docname in docnames:
        env.link_kinds_terms[docname] = getattr(other, 'link_kinds_terms', {}).get(docname, [])


# Text under these nodes is never linked automatically.
SKIPPED = (
    nodes.reference, addnodes.pending_xref, nodes.literal, nodes.FixedTextElement, nodes.math,
    nodes.math_block, nodes.raw, nodes.title, nodes.subtitle, nodes.rubric, nodes.caption,
    nodes.citation, nodes.footnote, nodes.footnote_reference, nodes.citation_reference,
    nodes.comment, nodes.strong, nodes.target, nodes.term, nodes.field_name,
    nodes.substitution_definition, addnodes.toctree,
)


def _kind(char):
    if char is None:
        return None
    if '\u4e00' <= char <= '\u9fff' or '\u3400' <= char <= '\u4dbf' or char == '々':
        return 'kanji'
    if '\u30a0' <= char <= '\u30ff':
        return 'katakana'
    if char.isalnum() and not re.match(f'[{CJK}]', char):
        return 'alnum'
    return None


def _continues_word(text, start, end):
    before = text[start - 1] if start else None
    after = text[end] if end < len(text) else None
    first, last = _kind(text[start]), _kind(text[end - 1])
    return bool((first and _kind(before) == first) or (last and _kind(after) == last))


def _depth(section):
    depth = 1
    parent = section.parent
    while parent is not None:
        depth += isinstance(parent, nodes.section)
        parent = parent.parent
    return depth


def _in_list_section(section):
    while section is not None:
        if isinstance(section, nodes.section) and section.children and isinstance(section[0], nodes.title):
            if section[0].astext().strip() in LIST_SECTIONS:
                return True
        section = section.parent
    return False


def _item_nodes(section, depth):
    """Yield the body of one table-of-contents item: the section minus its title and h3 items."""
    for child in section.children:
        if isinstance(child, nodes.title):
            continue
        if depth == 2 and isinstance(child, nodes.section):
            continue
        yield child


def _texts(node):
    if isinstance(node, SKIPPED):
        return
    if isinstance(node, nodes.inline) and 'keyword-link' in node['classes']:
        return
    if isinstance(node, nodes.Text):
        yield node
        return
    for child in list(node.children):
        yield from _texts(child)


def _table(app):
    table = getattr(app, '_link_kinds_table', None)
    if table is None:
        table = collections.defaultdict(set)
        for terms in getattr(app.env, 'link_kinds_terms', {}).values():
            for term, label in terms:
                table[term].add(label)
        exclude = set(app.config.link_kinds_autolink_exclude)
        table = {term: labels for term, labels in table.items() if term and term not in exclude}
        app._link_kinds_table = table
        app._link_kinds_pattern = re.compile('|'.join(
            r'\s+'.join(map(re.escape, term.split(' '))) for term in sorted(table, key=len, reverse=True)
        )) if table else None
    return table, app._link_kinds_pattern


def add_auto_links(app, doctree, docname):
    if not app.config.link_kinds_autolink or app.builder.format != 'html':
        return
    table, pattern = _table(app)
    if pattern is None:
        return
    anonlabels = app.env.domaindata['std']['anonlabels']
    local = collections.defaultdict(set)
    for term, label in app.env.link_kinds_terms.get(docname, []):
        local[term].add(label)

    for section in list(doctree.findall(nodes.section)):
        depth = _depth(section)
        if depth not in (2, 3) or _in_list_section(section):
            continue
        body = list(_item_nodes(section, depth))
        forbidden = set()
        node = section
        while node is not None:
            forbidden.update(node.get('ids', []) if isinstance(node, nodes.Element) else [])
            node = node.parent
        done = set()
        for child in body:
            for element in child.findall(nodes.Element):
                forbidden.update(element.get('ids', []))
                if isinstance(element, nodes.inline) and 'keyword-link' in element['classes']:
                    done.add(_term(element.astext()))
        for child in body:
            for text in list(_texts(child)):
                _link_text(app, text, pattern, table, local, anonlabels, docname, forbidden, done)


def _target(term, table, local):
    labels = local.get(term) if len(local.get(term, ())) == 1 else None
    labels = labels or (table[term] if len(table[term]) == 1 else None)
    return next(iter(labels)) if labels else None


def _link_text(app, text, pattern, table, local, anonlabels, docname, forbidden, done):
    source = str(text)
    pieces = []
    position = 0
    for match in pattern.finditer(source):
        term = _term(match.group(0))
        if term in done or _continues_word(source, match.start(), match.end()):
            continue
        label = _target(term, table, local)
        if label not in anonlabels:
            continue
        todoc, labelid = anonlabels[label]
        if todoc == docname and labelid in forbidden:
            continue
        uri = '#' + labelid if todoc == docname else (
            app.builder.get_relative_uri(docname, todoc) + '#' + labelid)
        reference = nodes.reference('', '', internal=True, refuri=uri)
        reference += nodes.inline(match.group(0), match.group(0), classes=['std', 'std-ref'])
        pieces.append(nodes.Text(source[position:match.start()]))
        pieces.append(nodes.inline('', '', reference, classes=['keyword-link', 'auto-link']))
        position = match.end()
        done.add(term)
    if pieces:
        pieces.append(nodes.Text(source[position:]))
        parent = text.parent
        index = parent.index(text)
        parent[index:index + 1] = [piece for piece in pieces if not isinstance(piece, nodes.Text) or str(piece)]


def setup(app):
    app.add_role('secref', secref_role)
    app.add_config_value('link_kinds_autolink', False, 'env')
    app.add_config_value('link_kinds_autolink_exclude', [], 'env')
    app.connect('doctree-read', mark_keyword_links)
    app.connect('env-purge-doc', purge_terms)
    app.connect('env-merge-info', merge_terms)
    app.connect('doctree-resolved', add_auto_links)
    return {'parallel_read_safe': True, 'parallel_write_safe': True}
