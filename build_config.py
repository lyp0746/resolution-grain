# -*- coding: utf-8 -*-
"""resolution-grain 的构建配置（引擎见 _series/tools/bookkit/book.py）。"""

ROOT_NAME = 'resolution-grain'

FRONT = [
    ('题记', 'front_epigraph.html', 'epigraph'),
    ('前言\u3000把“粗”变成一个可以算的量', 'front_preface.html', 'preface'),
    ('怎么读这本书：两条轨，三条路线', 'front_quickstart.html', 'quickstart'),
    ('五个人，五张脸（故事轨）', 'front_cast.html', 'cast'),
    ('术语与符号', 'front_terms.html', 'terms'),
    ('全书地图　一条原理，十一个量', 'front_map.html', 'map'),
    ('路线图：八部分，三十九章', 'front_roadmap.html', 'roadmap'),
]

BACK = [
    ('通俗导读：五种读者，五条路', 'back_popular_guide.html', 'apxp'),
    ('后记', 'back_postscript.html', 'apxq'),
    ('本系列', 'back_series.html', 'apxs'),
    ('术语表', 'back_glossary.html', 'apxg'),
    ('附录 A\u3000形式化与证明', 'appendix_a.html', 'apxA'),
    ('附录 B\u3000数据与复现', 'appendix_b.html', 'apxB'),
    ('附录 C\u3000协议与稳健性', 'appendix_c.html', 'apxC'),
    ('附录 D\u3000可证伪登记簿', 'appendix_d.html', 'apxD'),
    ('附录 E\u3000工具与清单', 'appendix_e.html', 'apxE'),
    ('附录 F\u3000否证线总表', 'appendix_f.html', 'apxF'),
    ('参考文献', 'back_references.html', 'apxr'),
]

# 特性开关：默认全关；打开即改变版式，改前先量页数
MERGE_PARAGRAPHS = False
FORMULA_LAB = False
FLOW_TABLES = False
PART_ART = True
EXTRA_TERMS = True

# 引擎读取的键名（小写）
merge_paragraphs = MERGE_PARAGRAPHS
formula_lab = FORMULA_LAB
flow_tables = FLOW_TABLES
part_art = PART_ART
extra_terms = EXTRA_TERMS
front = FRONT
back = BACK
