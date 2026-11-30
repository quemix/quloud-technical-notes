.. _lt-cell-shape-bravais:

胞の形とブラベー格子型
======================

構造ファイルに書かれた単位胞が直交・六方・菱面体・体心正方の形に見えても、それだけでは\ :ref:`ブラベー格子型<bravais-lattice-types>`\ は決まらない。
同じ格子点の集合を、見た目の異なる胞で何通りにも表せるからである。本稿では、胞の形と格子型が食い違う4つの具体例を通して、
同じ格子を別の胞で表す「胞の取り直し」と、計量を変えて対称性を上げる「格子の特殊化」を区別する。最後に、各例の格子点と計量を数値計算で確かめる。

**前提知識**: :ref:`格子の基底変換<lt-primitive-basis>`、:ref:`基本単位胞と慣用単位胞<lattice-unit-cells>`、
:ref:`中心並進<centring-translation>`、:ref:`ブラベー格子型<bravais-lattice-types>`、:ref:`計量行列<lattice-metric>`、
:ref:`FCCの慣用単位胞と基本単位胞<lt-fcc-cell>`。

**学習目標**:

* 同じ格子点の集合を別の胞で表す「胞の取り直し」と、計量を変えて対称性を上げる「格子の特殊化」を区別する。
* R格子の六方軸表示、六方P格子の直交C中心化胞、FCC格子の体心正方胞、菱面体形状の基本単位胞の例で、胞の形だけではブラベー格子型が決まらないことを説明する。
* 例に挙げた胞の格子点と計量を数値で求め、それぞれがどの格子を表しているかを確かめる。

.. _lt-special-cells:

胞の取り直しと格子の特殊化
--------------------------

.. _lattice-specialization:

:ref:`基本単位胞や慣用単位胞<lattice-unit-cells>`\ を取り直すと、同じ格子でも、選んだ辺の長さや角度は変わりうる。
中心の格子点と周期像まで含めて元と同じ格子点の集合を表していれば、格子点どうしの距離は保存され、ブラベー格子型も変わらない。

これに対し、格子そのものを変形する場合は、同じ格子点どうしの距離や格子ベクトルのなす角が変わる。
辺長や角度が特定の値に達すると、元の格子にはなかった対称性が現れて対称性が高まることがある。このように、変形によってより対称性の高い格子型へ移ることを\ **格子の特殊化**\ と呼ぶ。
格子型の間のこうした関係は `Grimmer (2015) <https://doi.org/10.1107/S2053273314027351>`_ が整理している。

以下の4つの例は、どれも胞の取り直しである。胞の形からは別の格子型に見えるが、格子点の集合とブラベー格子型は変わらない。

.. _lt-rhombohedral-hexagonal:

R格子の菱面体基本単位胞と六方軸表示
----------------------------------------------------

三方晶系のR格子は、菱面体基本単位胞を使う表示と、R中心化された六方軸の胞を使う表示の両方がある。六方軸で書いても六方P格子になるわけではない。IUCr International Tables for Crystallography, Volume A はR格子の菱面体基本単位胞と体積が3倍のR中心化六方軸セルを区別し、ブラベー格子型を格子系ごとに定義している（`§1.3.2.4 <https://it.iucr.org/Ac/ch1o3v0001/sec1o3o2o4.pdf>`_, `§1.3.4.4.3 <https://it.iucr.org/Ac/ch1o3v0001/sec1o3o4o4o3.pdf>`_）。

菱面体基本単位胞の辺を列に並べた格子行列を :math:`A_R=(\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3)` とし、各ベクトルの長さを :math:`a_R`、共通角を :math:`\alpha_R` とする。2本ずつの差を六方軸胞の底面の辺に、3本の和を高さ方向の辺に選ぶ。

.. math::

   \begin{aligned}
   \boldsymbol a_{R,H}&=\boldsymbol a_1-\boldsymbol a_2,\\
   \boldsymbol b_{R,H}&=\boldsymbol a_2-\boldsymbol a_3,\\
   \boldsymbol c_{R,H}&=\boldsymbol a_1+\boldsymbol a_2+\boldsymbol a_3.
   \end{aligned}

すると :math:`A_{R,H}=A_RP_{R,H}` で、

.. math::

   P_{R,H}=\begin{pmatrix}
   1&0&1\\-1&1&1\\0&-1&1
   \end{pmatrix},\qquad \det P_{R,H}=3.

:math:`q=\cos\alpha_R` とおくと、異なる2辺の内積はすべて :math:`a_R^2 q` である。
例えば差のベクトルの長さの2乗は :math:`|\boldsymbol a_1-\boldsymbol a_2|^2=2a_R^2-2a_R^2 q` となる。
同じ内積を使って3本の新しい辺の長さと角度を求めると、

.. math::

   a_{R,H}=b_{R,H}=a_R\sqrt{2(1-q)},\qquad
   c_{R,H}=a_R\sqrt{3(1+2q)},

.. math::

   \alpha_{R,H}=\beta_{R,H}=90^\circ,\qquad \gamma_{R,H}=120^\circ.

となる。:math:`\det P_{R,H}=3` であるため、この六方軸胞の体積は菱面体基本単位胞の3倍になり、胞内に3個の格子点を含む。
具体的には、原点 :math:`(0,0,0)` に加えて、六方軸胞の辺の係数で :math:`(2/3,1/3,1/3)` と :math:`(1/3,2/3,2/3)` の位置にR中心並進による格子点が現れる。六方軸表示をうっかり六方P格子と読み替えてしまうと、この2つの格子点を取り落としてしまう。

:numref:`fig-rhombohedral-hexagonal-layers`\ では、六方軸胞を底面に平行な三つの
高さで切って、R中心並進による格子点の横方向のずれを示す。

.. figure:: images/rhombohedral_hexagonal_layers.svg
   :name: fig-rhombohedral-hexagonal-layers
   :alt: R中心化六方軸胞の高さ0、1/3、2/3の三つの断面で、底面内の格子点の位置を六方軸胞の辺の係数で表すとそれぞれ(0,0)、(2/3,1/3)、(1/3,2/3)になる。
   :width: 100%
   :align: center

   各パネルの :math:`s_3` は六方軸胞の第3の辺の係数で表した高さ。丸が格子点、下の座標は底面内の位置を
   第1・第2の辺の係数で表した :math:`(s_1,s_2)` である。整数の並進で移る格子点は省略した。

.. _lt-hexagonal-orthogonal:

六方P格子を直交C中心化胞で表す
--------------------------------------------

六方P格子では、六方軸の胞そのものが基本単位胞である。その基本並進ベクトルの組を :math:`A_{\rm hexP}` とし、底面の2辺の長さを :math:`a`、なす角を :math:`120^\circ`、高さを :math:`c` とする。底面の2辺の和と差を使って、次の胞を作る。

.. math::

   \begin{aligned}
   \boldsymbol a_o&=\boldsymbol a_1+\boldsymbol a_2,\\
   \boldsymbol b_o&=-\boldsymbol a_1+\boldsymbol a_2,\\
   \boldsymbol c_o&=\boldsymbol a_3.
   \end{aligned}

.. math::

   A_o=A_{\rm hexP}M_{\rm hexP},\qquad
   M_{\rm hexP}=\begin{pmatrix}
   1&-1&0\\1&1&0\\0&0&1
   \end{pmatrix},\qquad \det M_{\rm hexP}=2.

底面の2辺は等長なので、和と差の内積は :math:`|\boldsymbol a_2|^2-|\boldsymbol a_1|^2=0` である。新しい胞の辺は互いに直交し、長さは :math:`a_o=a`、:math:`b_o=\sqrt3a`、:math:`c_o=c` となる。

この直交胞の体積は基本単位胞の2倍であり、胞内に2個の格子点を含む。実際、:math:`\boldsymbol a_2=(\boldsymbol a_o+\boldsymbol b_o)/2` なので、元の格子点の一つが新しい胞の底面の中心 :math:`(1/2,1/2,0)` に現れる。
このC中心の格子点と周期像を併せて考えれば、直交胞は元の六方P格子をそのまま表している。これを直交P格子と誤解して頂点だけを繰り返すと、底面の中心に当たる格子点が抜け落ちてしまう。

.. _lt-fcc-tetragonal:

FCC格子を体心正方胞で表す
------------------------------------

一辺 :math:`a` のFCC慣用単位胞 :math:`A_c=aI` に対し、次の辺を選ぶ。

.. math::

   \begin{aligned}
   \boldsymbol a_t&=\tfrac a2(1,1,0),\\
   \boldsymbol b_t&=\tfrac a2(-1,1,0),\\
   \boldsymbol c_t&=a(0,0,1).
   \end{aligned}

.. math::

   A_t=A_cP_{F,t},\qquad
   P_{F,t}=\begin{pmatrix}
   1/2&-1/2&0\\1/2&1/2&0\\0&0&1
   \end{pmatrix},\qquad \det P_{F,t}=1/2.

この胞は :math:`a_t=b_t=a/\sqrt2`、:math:`c_t=a`\ （軸比 :math:`c_t/a_t=\sqrt2`）の正方形状をもつ。さらに、FCCの面心並進 :math:`\tfrac a2(0,1,1)` が新しい胞の辺の係数で :math:`(1/2,1/2,1/2)_t` と表されるため、体心正方胞の形になる。この体心点を含めれば、FCC慣用単位胞の半分の体積で同じFCC格子を表せるが、この特殊な軸比におけるブラベー格子型はあくまで立方Fである。

一般の体心正方格子でも、軸比が :math:`c_t/a_t=1` になると立方I（BCC）、:math:`c_t/a_t=\sqrt2` になると立方F（FCC）に対応する。ただし、一般の体心正方格子をこれらの軸比へ\ **変形**\ する操作は、同じ格子の単位胞を取り直すことではなく、対称性を高める格子の特殊化にあたる。

.. _lt-rhombohedral-cubic:

菱面体形状の基本単位胞から立方格子を見分ける
------------------------------------------------------------------

等長の3ベクトルが等しい相互角で張る菱面体形状は、三方晶R格子に限らない。角度が特別な値なら、より高い立方対称性を持つ基本単位胞にもなる。

.. list-table:: 菱面体形状の基本単位胞と対応する立方ブラベー格子
   :name: lt-rhombohedral-cubic-table
   :header-rows: 1
   :widths: 40 60

   * - 基本並進ベクトル間の角度
     - ブラベー格子型
   * - :math:`60^\circ`
     - 立方F（FCC）
   * - :math:`90^\circ`
     - 立方P（単純立方）
   * - :math:`\arccos(-1/3)\simeq109.47^\circ`
     - 立方I（BCC）

例えば\ :ref:`FCCの基本並進ベクトル<lt-fcc-cell>`\ は互いに :math:`60^\circ` で、菱面体形状を持つが、ブラベー格子型は三方Rではなく立方Fである。一般のR格子からこの角度条件へ計量を変える場合は、同一格子の基底変換ではなく格子の特殊化となる。

.. _lt-cell-shape-judgement:

胞の形から格子型を判断するとき
------------------------------

このように、胞の見た目だけから格子型を判断することはできず、その胞を空間に並べて得られる格子点の集合全体まで考える必要がある。
例えばFCCの体心正方胞では、軸比 :math:`c_t/a_t=\sqrt2` と体心点の存在を合わせて初めて、元の立方F格子を読み取れる。
格子点の集合を保ったまま胞を取り直す限り格子型は変わらないが、格子そのものを変形して軸比や角度を特殊な値にすれば格子型は変わりうる。

実際の構造ファイルを扱う場面では、格子還元や対称性探索によって\ :ref:`標準的な胞<lt-standardize-cell>`\ を求めれば、その標準表示から格子型を確実に読み取れる。ただし、結晶の空間群には格子だけでなく原子配置の対称性も関わるため、格子型の情報だけでは決まらない点には注意が必要である。

.. _lt-cell-shape-numerical-check:

数値での確認
------------

次のNumPy例では、最初の3例で中心並進を含む格子点の位置と胞の計量を、最後の例で立方格子の基本並進ベクトルの長さと角度を検算する。格子ベクトルは\ :ref:`基底変換<lt-primitive-basis>`\ の式と同様に行列の列に取る。

``lattice_points`` は、基本単位胞から整数行列 :math:`P` で作った胞に入る格子点を、新しい胞の辺の係数で返す。
\ :ref:`超胞に入る格子点<lt-supercell-points>`\ と同じく、整数の組 :math:`\boldsymbol n` に対する :math:`P^{-1}\boldsymbol n` を :math:`[0,1)` に折り返して求める。
胞に含まれる格子点の数は :math:`|\det P|` である。元の格子で探す範囲を :math:`P` の各行の成分の絶対値の和から決めるので、この探索範囲は掲載した例に限らず、行列式が0でない整数行列に適用できる。

.. code-block:: python

   from itertools import product
   import numpy as np


   def lattice_points(P):
       """整数行列 P で作った胞に入る、元の格子の格子点の、新しい胞の辺の係数。

       胞の中の点 t（0 <= t_j < 1）は元の格子で n = P t に来るので、
       n_i の範囲は P の i 行の絶対値の和で抑えられる。
       """
       Pinv = np.linalg.inv(P)
       bounds = np.abs(P).sum(axis=1).round().astype(int)
       points = {tuple(np.round((Pinv @ n) % 1.0, 6) % 1.0)
                 for n in product(*(range(-b, b + 1) for b in bounds))}
       assert len(points) == round(abs(np.linalg.det(P)))
       return sorted(points)


   def cell_parameters(A):
       g = A.T @ A
       lengths = np.sqrt(np.diag(g))
       cosines = [g[1, 2] / (lengths[1] * lengths[2]),
                  g[0, 2] / (lengths[0] * lengths[2]),
                  g[0, 1] / (lengths[0] * lengths[1])]
       return lengths, np.degrees(np.arccos(cosines))


   # R格子: 菱面体基本単位胞から六方軸の胞へ
   aR, alpha = 5.0, np.radians(50.0)
   q = np.cos(alpha)
   x = np.sqrt((1 + 2 * q) / 3)          # 3本が[111]となす角の余弦
   r = np.sqrt(1 - x**2)
   AR = aR * np.array([[r * np.cos(phi), r * np.sin(phi), x]
                       for phi in (0, 2 * np.pi / 3, 4 * np.pi / 3)]).T
   PRH = np.array([[1, 0, 1], [-1, 1, 1], [0, -1, 1]])
   lengths, angles = cell_parameters(AR @ PRH)
   assert np.isclose(round(np.linalg.det(PRH)), 3)
   assert np.allclose(lengths, [aR * np.sqrt(2 * (1 - q))] * 2 + [aR * np.sqrt(3 * (1 + 2 * q))])
   assert np.allclose(angles, [90, 90, 120])
   assert np.allclose(lattice_points(PRH), [(0, 0, 0), (1/3, 2/3, 2/3), (2/3, 1/3, 1/3)])

   # 六方P格子: 直交C中心化胞
   a, c = 3.0, 5.0
   Ahex = np.array([[a, -a / 2, 0], [0, np.sqrt(3) * a / 2, 0], [0, 0, c]])
   M = np.array([[1, -1, 0], [1, 1, 0], [0, 0, 1]])
   lengths, angles = cell_parameters(Ahex @ M)
   assert np.allclose(lengths, [a, np.sqrt(3) * a, c]) and np.allclose(angles, 90)
   assert np.allclose(lattice_points(M), [(0, 0, 0), (0.5, 0.5, 0)])

   # FCC格子: 体心正方胞（基本単位胞からの変換は整数行列）
   PF = 0.5 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
   PFt = np.array([[0.5, -0.5, 0], [0.5, 0.5, 0], [0, 0, 1]])
   Q = np.linalg.solve(PF, PFt)
   assert np.allclose(Q, np.round(Q))
   lengths, angles = cell_parameters(4.0 * PFt)
   assert np.isclose(lengths[2] / lengths[0], np.sqrt(2)) and np.allclose(angles, 90)
   assert np.allclose(lattice_points(np.round(Q)), [(0, 0, 0), (0.5, 0.5, 0.5)])

   # 菱面体形状の基本単位胞と立方格子
   bcc = 0.5 * np.array([[-1, 1, 1], [1, -1, 1], [1, 1, -1]])
   for P, expected in ((PF, 60.0), (np.eye(3), 90.0), (bcc, np.degrees(np.arccos(-1 / 3)))):
       lengths, angles = cell_parameters(P)
       assert np.allclose(lengths, lengths[0]) and np.allclose(angles, expected)

R格子の六方軸の胞には、原点と :math:`(2/3,1/3,1/3)`、:math:`(1/3,2/3,2/3)` の3つの格子点が入り、角度は :math:`90^\circ`、:math:`90^\circ`、:math:`120^\circ` になる。
六方P格子の直交胞には原点と :math:`(1/2,1/2,0)` の2つ、FCC格子の体心正方胞には原点と :math:`(1/2,1/2,1/2)` の2つが入る。
FCC格子の体心正方胞は、FCCの基本単位胞から整数行列で作れるので、格子の特殊化ではなく胞の取り直しである。
基本並進ベクトルの角度が :math:`60^\circ`、:math:`90^\circ`、:math:`109.47^\circ` の菱面体形状の胞は、それぞれFCC、単純立方、BCCの基本単位胞と同じ計量を持つ。

この例は格子点と計量の代数を確かめるものであり、対称性探索のプログラムの代わりにはならない。
実際の構造では、原子配置を含めて対称性を調べる。

.. _lt-cell-shape-related:

関連資料
--------

* :ref:`lt-cell-transform` — FCCの慣用単位胞と基本単位胞の間の変換。
* :ref:`pseudocubic-cell` — 歪んだ結晶を高対称相の軸で表す。R格子の六方軸の胞も使う。
* :ref:`lt-structure-input` — 格子還元と結晶学的標準化。

.. _lt-cell-shape-references:

参考文献
--------

* IUCr, *International Tables for Crystallography*, Vol. A, §§1.3.2.4 and 1.3.4.4.3, `Section 1.3.2.4 <https://it.iucr.org/Ac/ch1o3v0001/sec1o3o2o4.pdf>`_, `Section 1.3.4.4.3 <https://it.iucr.org/Ac/ch1o3v0001/sec1o3o4o4o3.pdf>`_.
* H\. Grimmer, “Partial order among the 14 Bravais types of lattices: basics and applications,” *Acta Crystallographica A* **71**, 143–149 (2015), `doi:10.1107/S2053273314027351 <https://doi.org/10.1107/S2053273314027351>`_.
