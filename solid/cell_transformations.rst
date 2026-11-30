単位胞と座標系の変換
====================

同じ結晶であっても、基本単位胞・慣用単位胞・超胞の選び方や、座標軸の向き・原点の取り方によって、格子ベクトルや
原子座標の数値は変わります。まず\ :ref:`格子基底と座標系の変換<lattice-transform>`\ で変換則を導き、
FCCで単位胞を取り直して原子位置や指数の変わり方を確かめます。次に、六方・菱面体などの格子を通して、胞の形だけではブラベー格子型が決まらないことを見ます。
続いてペロブスカイトの擬立方格子を扱い、最後にこれらの考え方を構造の標準化と計算ソフトへの入力に当てはめます。

.. toctree::
   :maxdepth: 1
   :titlesonly:

   lattice_transform
   unitcell_transform
   cell_shape_bravais
   pseudocubic
   crystal_structure_input
