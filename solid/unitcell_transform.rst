.. _lt-cell-transform:

FCCで見る単位胞の取り直し
=========================

面心立方（FCC）格子の面心は、慣用単位胞では原点とは異なる位置にあるが、基本単位胞では原点の周期像として重なる。
ここでは二つの胞を結ぶ変換行列を用いて、原子の分率座標・方向指数・反射指数がどう書き換わるかを確認する。あわせて、同じ指数をもつ方向と面法線が平行になるかどうかも基底ごとに調べ、
最後にNumPyで一連の変換と超胞を検算する。なお、胞の形とブラベー格子型の関係は「\ :ref:`lt-cell-shape-bravais`\ 」で扱う。

**前提知識**: :ref:`格子の基底変換<lt-primitive-basis>`、:ref:`超胞<lt-supercell>`、
:ref:`逆格子の変換則<lt-reciprocal-transform>`、
:ref:`中心並進<centring-translation>`、:ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`、
:ref:`方向と格子面<crystal-directions-planes>`。

**学習目標**:

* FCCの慣用単位胞と基本単位胞の間で、原子位置・方向指数・反射指数を変換する。
* 同じ指数の方向と面法線が、基底によっては平行にならないことを確かめる。
* 単位胞の変換と超胞を数値で検算する。

.. _lt-fcc-cell:

FCCの慣用単位胞と基本単位胞
---------------------------------------

立方慣用単位胞の一辺を :math:`a` とし、各辺をCartesian軸に沿って置く。慣用単位胞の格子行列は :math:`A_{\rm c}=aI` である。
基本単位胞の格子行列を :math:`A_{\rm p}` とする。二つの胞を結ぶ変換行列 :math:`P_{\rm F}` は、例えば次のように選べる。

.. math::

   A_{\rm p}=A_{\rm c}P_{\rm F},\qquad
   P_{\rm F}=\frac12
   \begin{pmatrix}
   0&1&1\\
   1&0&1\\
   1&1&0
   \end{pmatrix}.

ここで :math:`A_{\rm p}` の3列は、原点から三つの面心に向かうベクトル
:math:`\frac a2(0,1,1)`、:math:`\frac a2(1,0,1)`、:math:`\frac a2(1,1,0)` である。
いずれも長さは :math:`a/\sqrt2` で、相互の角度は :math:`60^\circ` である。
:math:`\det P_{\rm F}=1/4` なので、慣用単位胞の体積 :math:`V_{\rm c}=a^3` に対し、基本単位胞の体積は :math:`V_{\rm p}=a^3/4` となる。

この体積比 :math:`1/4` は、各胞に含まれる格子点の数の違いに対応している。
慣用単位胞に含まれる格子点は、原点と\ :ref:`中心並進<centring-translation>`\ で移った
分率座標 :math:`(0,1/2,1/2)`、:math:`(1/2,0,1/2)`、:math:`(1/2,1/2,0)` の計4点であるのに対し、
基本単位胞に含まれる格子点は1点だけである。各格子点に1原子を置いたFCCでは、胞内の原子数もこれに対応してそれぞれ4個と1個になる。

.. figure:: images/fcc_conventional_primitive.svg
   :name: lt-fcc-cell-figure
   :alt: FCCの慣用立方胞と菱面体基本単位胞を同じCartesian軸上に重ねた図
   :width: 92%
   :align: center

   青線は慣用立方胞（破線は奥の辺）、赤線は同じFCC格子を張る基本単位胞。黒丸は立方体の頂点、白丸は6つの面心の格子点で、基本単位胞の頂点 :math:`\boldsymbol a_1+\boldsymbol a_2` などは反対側の面心に一致する。表示は三次元構造の正射影である。

.. |fcc-positions-and-directions| replace:: FCCの原子位置と結晶方向の変換

|fcc-positions-and-directions|
------------------------------

同じ原子位置を基本単位胞の分率座標で表すには、慣用単位胞の分率座標に :math:`P_{\rm F}^{-1}` を作用させる。
例えば、最初の基本並進ベクトルの先にある面心では、

.. math::

   P_{\rm F}^{-1}\begin{pmatrix}0\\1/2\\1/2\end{pmatrix}
   =\begin{pmatrix}1\\0\\0\end{pmatrix}
   \equiv\begin{pmatrix}0\\0\\0\end{pmatrix}
   \pmod{\mathbb Z^3}.

原点と整数格子並進だけ異なるため、基本単位胞内では同じ格子点に重なる。胞を小さくする際にはこの周期同値性を用いて重複を除く。

方向の指数も基底に依存する。慣用立方軸に沿う方向 :math:`[001]_{\rm c}` の旧基底成分は :math:`\boldsymbol u_{\rm c}=(0,0,1)^{\mathsf T}` であり、基本並進ベクトルの組では

.. math::

   \boldsymbol u_{\rm p}=P_{\rm F}^{-1}\boldsymbol u_{\rm c}
   =(1,1,-1)^{\mathsf T}.

したがって、慣用基底の :math:`[001]_{\rm c}` と基本基底の :math:`[11\bar{1}]_{\rm p}` は、空間上で同じCartesian :math:`z` 方向を指す。
逆に、二つの基底で同じ指数 :math:`[001]` を選ぶと、指し示す方向そのものが変わってしまう。:numref:`lt-fcc-direction-figure`\ の青い矢印は慣用単位胞の第3軸、
赤い矢印は基本単位胞の第3軸に沿っており、両者が平行でないことが分かる。

.. figure:: images/fcc_directions.svg
   :name: lt-fcc-direction-figure
   :alt: 慣用基底の[001]方向、Cartesianのz軸、基本並進ベクトルの組の[001]方向の違い
   :width: 80%
   :align: center

   青矢印は :math:`[001]_{\rm c}` で、Cartesian :math:`z` 軸に平行。基本並進ベクトルの組では :math:`\boldsymbol a_1+\boldsymbol a_2-\boldsymbol a_3`\ （灰色の破線）と書けるので :math:`[11\bar{1}]_{\rm p}` である。赤矢印の :math:`[001]_{\rm p}=\boldsymbol a_3=\frac a2(1,1,0)` は別の方向を指す。

また、同じ指数であっても、方向と面法線は基底の選び方によって平行になるとは限らない（\ :ref:`方向と面法線が平行になる条件<direction-and-plane-normal>`）。
立方晶の直交慣用基底では、方向 :math:`[001]_{\rm c}` と、FCCの格子面の組 :math:`(002)_{\rm c}`\ （\ :ref:`指数の共通因子<index-common-factor>`）の法線はともに :math:`z` 軸を向き平行になる。
これに対し、斜交する基本並進ベクトルの組では、方向 :math:`[11\bar{1}]_{\rm p}` が :math:`z` 軸を向くのに対し、
面 :math:`(11\bar{1})_{\rm p}` の法線は :math:`(-1,-1,3)` の向きをとり、両者のなす角の余弦は :math:`3/\sqrt{11}\simeq0.905` となって一致しない。

.. _lt-fcc-reciprocal:

FCCの反射指数と基本単位胞
--------------------------

原子位置や方向を基本基底で表すときは :math:`P_{\rm F}^{-1}` を使った。反射指数は逆格子基底の係数なので、変換が異なる。
慣用基底と基本基底で同じ散乱ベクトルを表す条件を、\ :ref:`逆格子の変換則<lt-reciprocal-transform>` :math:`B'=BP^{-\mathsf T}` で書くと、

.. math::

   \boldsymbol h_{\rm p}=P_{\rm F}^{\mathsf T}\boldsymbol h_{\rm c},
   \qquad B_{\rm c}\boldsymbol h_{\rm c}=B_{\rm p}\boldsymbol h_{\rm p}.

となる。基本単位胞では :math:`B_{\rm p}` の列の整数結合がそのまま逆格子ベクトルを与えるため、:math:`\boldsymbol h_{\rm p}` の3成分がすべて整数であれば対応する散乱ベクトルは逆格子ベクトルになる。
慣用指数 :math:`(hkl)` に :math:`P_{\rm F}^{\mathsf T}` を掛けると、各成分は
:math:`(k+l)/2`、:math:`(h+l)/2`、:math:`(h+k)/2` となる。これら3成分がすべて整数になるのは、
:math:`h,k,l` がすべて偶数か、すべて奇数のときに限られる。この結果は\ :ref:`中心並進のある胞の逆格子<centred-reciprocal-lattice>`\ で
面心並進から導いた条件\ :eq:`centred-reciprocal-condition`\ と完全に一致する。

例えば :math:`(100)_{\rm c}` は :math:`\boldsymbol h_{\rm p}=(0,1/2,1/2)` となり、逆格子ベクトルに対応しない。
:math:`(200)_{\rm c}` は :math:`\boldsymbol h_{\rm p}=(0,1,1)` となり、逆格子ベクトルに対応する。

.. |numerical-check| replace:: FCCの単位胞変換と超胞の検算

.. _lt-numerical-check:

|numerical-check|
-----------------

NumPyの例では、FCCの胞を取り直したときの体積と座標、回転の前後の計量行列、逆格子との双対関係、超胞内の周期像と原子間距離を検算する。
式と同じく格子ベクトルを行列の\ **列**\ に並べ、原子座標も列ベクトルとして扱う。
格子ベクトルを行に並べるAPIへ渡す場合は、\ :ref:`配列規約<lt-array-conventions>`\ に合わせて転置する。

.. code-block:: python

   from itertools import product
   import numpy as np

   a = 4.0  # Angstrom
   A = a * np.eye(3)
   P = 0.5 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
   Ap = A @ P
   assert np.isclose(np.linalg.det(A), 64.0)
   assert np.isclose(abs(np.linalg.det(Ap)), 16.0)

   # 基本並進ベクトルの長さと相互の角度
   G = Ap.T @ Ap
   assert np.allclose(np.sqrt(np.diag(G)), 2 * np.sqrt(2))
   assert np.isclose(np.degrees(np.arccos(G[0, 1] / G[0, 0])), 60.0)

   # 面心位置と方向の基本並進ベクトルの組表示
   s_primitive = np.linalg.solve(P, np.array([0.0, 0.5, 0.5]))
   u_primitive = np.linalg.solve(P, np.array([0.0, 0.0, 1.0]))
   assert np.allclose(s_primitive, [1, 0, 0])
   assert np.allclose(u_primitive, [1, 1, -1])

   # 逆格子と、同じ指数の方向・面法線のなす角
   Bp = 2 * np.pi * np.linalg.inv(Ap).T
   assert np.allclose(Ap.T @ Bp, 2 * np.pi * np.eye(3))
   d, n = Ap @ [1, 1, -1], Bp @ [1, 1, -1]
   assert np.isclose(d @ n / np.linalg.norm(d) / np.linalg.norm(n), 3 / np.sqrt(11))

   # z軸まわりの任意角の回転
   theta = 0.37
   Q = np.array([[np.cos(theta), -np.sin(theta), 0],
                 [np.sin(theta),  np.cos(theta), 0],
                 [0, 0, 1]])
   assert np.allclose(Q.T @ Q, np.eye(3))
   assert np.allclose((Q @ Ap).T @ (Q @ Ap), G)

   # 超胞: 12個の周期像と、周期境界込みの最短原子間距離
   M = np.diag([2, 3, 2])
   As = Ap @ M
   assert np.isclose(abs(np.linalg.det(As)), 12 * 16.0)
   S = [np.linalg.solve(M, n) for n in product(range(2), range(3), range(2))]
   assert len(S) == 12
   d_min = min(np.linalg.norm(As @ (sj - si + np.array(n)))
               for i, si in enumerate(S) for j, sj in enumerate(S)
               for n in product(range(-1, 2), repeat=3)
               if not (i == j and n == (0, 0, 0)))
   assert np.isclose(d_min, 2 * np.sqrt(2))

一辺 :math:`a=4\,\mathrm{\mathring{A}}` の例では、慣用単位胞と基本単位胞の体積はそれぞれ
:math:`64\,\mathrm{\mathring{A}}^3`、:math:`16\,\mathrm{\mathring{A}}^3` である。
基本並進ベクトルの長さは :math:`4/\sqrt2=2\sqrt2\,\mathrm{\mathring{A}}`、相互の角度は :math:`60^\circ` になる。
基本基底で表すと、面心の分率座標は :math:`(1,0,0)`、:math:`[001]_{\rm c}` 方向の指数は :math:`(1,1,-1)` になる。

回転で基底の向きを変えても、計量行列は保たれる（例では :math:`\theta=0.37` rad）。
また、逆格子との双対関係 :math:`A_{\rm p}^{\mathsf T}B_{\rm p}=2\pi I` が成り立ち、
:math:`[11\bar1]_{\rm p}` 方向と :math:`(11\bar1)_{\rm p}` の法線のなす角の余弦は :math:`3/\sqrt{11}` である。

基本単位胞を :math:`2\times3\times2` 個並べた超胞では、体積は :math:`192\,\mathrm{\mathring{A}}^3`、原子数は12倍となる。
12個の周期像を入れ、超胞境界をまたぐ原子対も含めて求めた最短距離は :math:`2\sqrt2\,\mathrm{\mathring{A}}` であり、元のFCC格子の最近接距離に一致する。

なお、ここで検算したのは基底変換の代数関係と対角行列で作った超胞に限られる。
非対角行列による超胞での周期像の列挙や、特定の計算コードに読み込んだ構造の同一性については別途検証が必要である。
実際の計算入力として同じ結晶を表すには、格子と座標だけでなく、原子種・占有率・単位・境界条件もすべて整合していなければならない。

.. _lt-cell-related:

関連資料
----------

* :ref:`lt-cell-shape-bravais` — 胞の形だけではブラベー格子型が決まらない例。
* :ref:`pseudocubic-cell` — 歪んだ結晶を高対称相の軸で表す。
* :ref:`lt-structure-input` — 格子還元と結晶学的標準化。
* :ref:`periodic_boundary` — 超胞によるブリルアンゾーンとバンドの変化。

.. _lt-cell-references:

参考文献
------------

* IUCr, `Reflection conditions <https://dictionary.iucr.org/Reflection_conditions>`_.

.. raw:: html

   <script src="../_static/js/legacy-anchors.js" defer></script>
