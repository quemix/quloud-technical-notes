.. _atomic-coordinate-transform:

原子座標の変換と超胞
====================

:secref:`格子基底の変換<lt-primitive-basis>`\ では、格子だけを見て胞の辺を取り直した。
結晶構造を別の胞で表すときは、それに加えて胞内の原子の\ :ref:`分率座標<coordinates>`\ を書き直し、新しい胞に入る原子を数え直す必要がある。
胞を小さくすると、元の胞では別々に数えていた原子が同じ原子の周期像として重なり、胞を大きくすると、周期像を新たに書き出さなければならない。
ここでは、格子に各元素の分率座標を加えた構造を出発点に、同じ結晶を別の原点、基本単位胞、超胞で表す。

**前提知識**: :ref:`分率座標<coordinates>`、:ref:`格子の基底変換<lt-primitive-basis>`、:ref:`超胞<lt-supercell>`、
:ref:`FCCの慣用単位胞と基本単位胞<lt-fcc-cell>`。

**学習目標**:

* 基底と原点を指定して、同じ原子の新しい分率座標を求める。
* 胞の縮小では周期的に重なる同種の原子をまとめ、超胞では必要な周期像を列挙する。
* 胞の体積比 :math:`|\det M|` と原子数の対応、周期境界をまたぐ原子間距離を用いて変換を検算する。

.. _lt-origin-shift:

原点移動と原子座標
------------------

元の胞の格子行列を :math:`A`、原子の分率座標を :math:`\boldsymbol s` とすると、原子の位置は :math:`\boldsymbol r=A\boldsymbol s` である。
新しい原点を旧基底の分率座標 :math:`\boldsymbol t` に置き、同時に基底を :math:`A'=AP` に変える。
新しい原点から見た位置 :math:`\boldsymbol r-A\boldsymbol t` を新しい基底で :math:`A'\boldsymbol s'` と書くと、

.. math::
   :label: act-origin-shift

   A(\boldsymbol s-\boldsymbol t)=AP\boldsymbol s'
   \quad\Longrightarrow\quad
   \boldsymbol s'=P^{-1}(\boldsymbol s-\boldsymbol t).

原点を動かさなければ :math:`\boldsymbol t=\boldsymbol 0` で、\ :ref:`ベクトルの成分の変換<lt-primitive-basis>` :math:`\boldsymbol u'=P^{-1}\boldsymbol u` と同じ形になる。
変換後の座標は、必要なら各成分から整数を引いて :math:`[0,1)` に折り返す（wrap）。
原点移動は原子間の変位や格子を変えないが、原子の分率座標の数値は変える。

例えば\ :ref:`CsCl型構造<atomic-motif>`\ で、胞の辺を保ったまま原点を頂点のCsから体心のClへ移す。新しい原点の旧分率座標 :math:`\boldsymbol t=(1/2,1/2,1/2)^{\mathsf T}` を両原子の座標から引くと、Clは原点に来る。Csは各成分が :math:`-1/2` になり、胞内に戻すと :math:`(1/2,1/2,1/2)` にある。原点の取り方を変えてもCsとClの相対配置は同じである。

原点移動の後に\ :ref:`Cartesian回転<lt-cartesian-rotation>` :math:`Q` も施すと、

.. math::

   A'=QAP,\qquad \boldsymbol r'=Q(\boldsymbol r-A\boldsymbol t),\qquad
   \boldsymbol s'=P^{-1}(\boldsymbol s-\boldsymbol t).

回転は分率座標を変えない。原点位置を回転後の座標系で表す場合は平行移動ベクトルの書き方が変わるため、変換の順序と原点の定義を明記する。

.. _act-cell-reduction:

胞の縮小と重なる原子
--------------------

慣用単位胞から基本単位胞へ移ると、胞に含まれる格子点は1個になる。
慣用単位胞で中心並進によって移り合っていた原子は、基本単位胞の基底では整数だけ異なる座標をもち、同じ原子の周期像として重なる。
そのため、式\ :eq:`act-origin-shift`\ で全原子を変換して :math:`[0,1)` に折り返したら、同じ元素で座標が一致する原子を1個にまとめる。
折り返すだけでは、同じ原子を何度も数えてしまう。

NaCl型構造で確かめる。\ :secref:`格子と原子の座標で結晶構造を書く<crystal-structure-coordinates>`\ で見たとおり、立方慣用単位胞には、F中心の4つの格子点 :math:`(0,0,0)`、:math:`(0,1/2,1/2)`、:math:`(1/2,0,1/2)`、:math:`(1/2,1/2,0)` にNa、
それぞれから :math:`(1/2,0,0)` だけずれた位置にClがあり、計8原子が入る。
\ :ref:`FCCの基本単位胞<lt-fcc-cell>`\ への行列 :math:`P_{\rm F}` の逆行列は

.. math::

   P_{\rm F}^{-1}=
   \begin{pmatrix}
   -1&1&1\\
   1&-1&1\\
   1&1&-1
   \end{pmatrix}

である。4つのNaの座標に掛けると、成分はすべて整数になり、折り返すとどれも :math:`(0,0,0)` に重なる。
Clは :math:`(1/2,0,0)` が :math:`(-1/2,1/2,1/2)` に、:math:`(1/2,1/2,1/2)` が :math:`(1/2,1/2,1/2)` に移り、4つとも折り返すと :math:`(1/2,1/2,1/2)` に重なる。
したがって基本単位胞には、Naが :math:`(0,0,0)`、Clが :math:`(1/2,1/2,1/2)` に1個ずつ入る。
慣用単位胞の8原子は格子点4個分なので、格子点1個分の基本単位胞では2原子になり、数が合う。

数値の座標を比べるときは、計算の丸め誤差のために、折り返した値が :math:`0` と :math:`1` のすぐ近くに分かれることがある。
差を :math:`[-1/2,1/2)` に折り返してから許容差の範囲で0かどうかを判定すると、この取りこぼしを防げる。

.. _act-supercell-images:

超胞の周期像
------------

\ :ref:`超胞<lt-supercell>` :math:`A_{\rm sup}=AM`\ （:math:`M` は行列式0でない整数行列、:math:`|\det M|=N`）では、元の胞 :math:`N` 個分の原子を書き出す。
超胞に入る元の格子点は、\ :secref:`超胞に入る格子点<lt-supercell-points>`\ で求めたとおり、:math:`\mathbb Z^3/M\mathbb Z^3` の剰余類の代表 :math:`\boldsymbol n` に対応する :math:`N` 個の点 :math:`\boldsymbol t_{\boldsymbol n}=M^{-1}\boldsymbol n`\ （式\ :eq:`lt-supercell-points`）である。
この各格子点に単位構造を置くと、元の分率座標 :math:`\boldsymbol s_j` の原子の周期像の、超胞での分率座標は

.. math::
   :label: act-supercell-image

   \boldsymbol s'_{j,\boldsymbol n}=M^{-1}(\boldsymbol s_j+\boldsymbol n)=M^{-1}\boldsymbol s_j+\boldsymbol t_{\boldsymbol n}

である。これを :math:`[0,1)` に折り返し、元と同じ元素を割り当てる。
原子1個あたり :math:`N` 個の像ができ、原子数は :math:`N` 倍になる。例えば :math:`M=\mathrm{diag}(2,3,2)` なら :math:`N=12` で、原子数も12倍になる。
格子点を剰余類の代表から1つずつ選んでいれば像は重ならないため、\ :ref:`胞の縮小<act-cell-reduction>`\ のときのような重複の整理は不要である。

:numref:`fig-supercell-periodic-images`\ では、超胞で表し直しても原子の並びが保たれる。
繰り返す枠を大きくした分だけ、枠の内側に元の胞の周期像を入れている。
上段の :math:`2\times2` の超胞には元の胞4個分、正方格子をもとにした下段の非対角の変換 :math:`M=\bigl(\begin{smallmatrix}1&1\\-1&1\end{smallmatrix}\bigr)` の超胞には2個分の原子が入る。
下段の座標は、原子に加えた整数並進 :math:`\boldsymbol n` であり、\ :numref:`fig-supercell-lattice-points`\ で超胞に入る格子点として求めた :math:`(0,0)` と :math:`(1,0)` にあたる。

.. figure:: images/supercell_periodic_images.svg
   :name: fig-supercell-periodic-images
   :alt: 上段は元の単位胞4個分を含む2×2超胞と隣の周期像。下段は傾けた正方形の超胞で、元の単位胞2個分の原子を含む。
   :width: 55%
   :align: center

   上段の点線の小枠が元の単位胞、実線の大枠が :math:`2\times2` の超胞、破線の大枠が隣の周期像。
   下段では、元の正方形の単位胞に対して超胞の辺は :math:`\sqrt{2}` 倍である。
   青い丸は原子を表し、下段の座標は原子に加えた元の格子の整数並進を示す。白抜きの丸は原点である。

.. |act-numerical-check| replace:: NaClの胞の取り直しと超胞の検算

.. _act-numerical-check:

|act-numerical-check|
---------------------

NumPyの例では、NaClの慣用単位胞を基本単位胞に縮め、原点をClへ移し、対角と非対角の超胞を作る。
各段階で原子数と、周期境界をまたぐ組も含めた最短のNa–Cl距離を確かめる。
式と同じく格子ベクトルを行列の\ **列**\ に並べ、分率座標も列ベクトルとして扱う。
格子ベクトルを行に並べるAPIへ渡す場合は、\ :ref:`配列規約<lt-array-conventions>`\ に合わせて転置する。

.. code-block:: python

   from itertools import product
   import numpy as np

   def wrap(s, tol=1e-8):
       """各成分を [0,1) に折り返す（1に極めて近い値は0にそろえる）。"""
       s = np.mod(s, 1.0)
       s[np.isclose(s, 1.0, atol=tol)] = 0.0
       return s

   def unique_atoms(atoms, tol=1e-6):
       """周期像として重なる同種の原子を1個にまとめる。"""
       kept = []
       for el, s in atoms:
           s = wrap(s)
           same = any(el == e and np.allclose(wrap(s - t + 0.5) - 0.5, 0, atol=tol)
                      for e, t in kept)
           if not same:
               kept.append((el, s))
       return kept

   def lattice_points(M):
       """超胞 A M に入る元の格子点の、超胞での分率座標（剰余類の代表）。"""
       M = np.asarray(M, dtype=float)
       Minv = np.linalg.inv(M)
       N = round(abs(np.linalg.det(M)))
       # 超胞の8頂点を元の基底で表し、その範囲の整数の組 n をすべて試す
       corners = np.array([M @ c for c in product((0, 1), repeat=3)])
       ranges = [range(int(np.floor(lo)) - 1, int(np.ceil(hi)) + 1)
                 for lo, hi in zip(corners.min(axis=0), corners.max(axis=0))]
       # 格子点も unique_atoms で重複を除く（元素の欄には目印を入れる）
       points = unique_atoms([("lattice", Minv @ np.array(n)) for n in product(*ranges)])
       assert len(points) == N
       return [t for _, t in points]

   def supercell(atoms, M):
       """各原子の周期像を、超胞に入る格子点ごとに M^{-1} s + t として並べる。"""
       Minv = np.linalg.inv(np.asarray(M, dtype=float))
       return [(el, wrap(Minv @ s + t)) for el, s in atoms for t in lattice_points(M)]

   def min_distance(A, atoms, el1, el2):
       """周期境界をまたぐ組も含めた、el1 と el2 の最短距離。"""
       return min(np.linalg.norm(A @ (t - s + np.array(n)))
                  for e1, s in atoms for e2, t in atoms if (e1, e2) == (el1, el2)
                  for n in product((-1, 0, 1), repeat=3)
                  if not np.allclose(A @ (t - s + np.array(n)), 0))

   a = 5.64  # NaClの慣用単位胞の辺（Angstrom）
   Ac = a * np.eye(3)
   F = [np.array(t) for t in [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]]
   conv = ([("Na", t) for t in F]
           + [("Cl", t + np.array([.5, 0, 0])) for t in F])

   # 慣用単位胞から基本単位胞へ：s' = P^{-1} s で書き直し、重なる原子をまとめる
   P = 0.5 * np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
   Ap = Ac @ P
   prim = unique_atoms([(el, np.linalg.solve(P, s)) for el, s in conv])
   assert [el for el, _ in prim] == ["Na", "Cl"]
   assert np.allclose(prim[1][1], [0.5, 0.5, 0.5])

   # 原点をClへ移す：s' = s - t
   t = prim[1][1]
   shifted = [(el, wrap(s - t)) for el, s in prim]
   assert np.allclose(shifted[0][1], [0.5, 0.5, 0.5]) and np.allclose(shifted[1][1], 0)

   # 最近接のNa–Cl距離は胞の取り方によらない
   d0 = min_distance(Ac, conv, "Na", "Cl")
   assert np.isclose(d0, a / 2)
   assert np.isclose(min_distance(Ap, prim, "Na", "Cl"), d0)

   # 対角の超胞（2×2×2）：原子数は8倍、最近接距離は同じ
   sup = supercell(prim, np.diag([2, 2, 2]))
   assert len(sup) == 16
   assert np.isclose(min_distance(Ap @ np.diag([2, 2, 2]), sup, "Na", "Cl"), d0)

   # 非対角の超胞 M = P^{-1}（行列式4）は慣用単位胞に戻る
   M = np.round(np.linalg.inv(P))
   back = supercell(prim, M)
   assert np.allclose(Ap @ M, Ac)
   # 超胞に入る4個の格子点は、慣用単位胞のF中心の格子点と同じ
   assert sorted(tuple(np.round(t, 6)) for t in lattice_points(M)) == sorted(tuple(t) for t in F)
   assert sorted(map(lambda x: (x[0], tuple(np.round(x[1], 6))), back)) == \
          sorted(map(lambda x: (x[0], tuple(np.round(wrap(x[1]), 6))), conv))

一辺 :math:`a=5.64\,\mathrm{\mathring{A}}` の慣用単位胞の8原子は、基本単位胞ではNaとClの2原子にまとまり、Clは :math:`(1/2,1/2,1/2)` に来る。
原点をClへ移すと、NaとClの座標が入れ替わるだけで、相対配置は変わらない。
最近接のNa–Cl距離 :math:`a/2=2.82\,\mathrm{\mathring{A}}` は、慣用単位胞、基本単位胞、:math:`2\times2\times2` の超胞（16原子）のどれで求めても同じである。
最後に、非対角の :math:`M=P_{\rm F}^{-1}`\ （行列式4）で基本単位胞から超胞を作ると、格子行列は慣用単位胞の :math:`aI` に戻り、
周期像の8原子の座標も元の慣用単位胞の座標と一致する。
このとき超胞に入る4個の格子点は、F中心の格子点 :math:`(0,0,0)`、:math:`(0,1/2,1/2)`、:math:`(1/2,0,1/2)`、:math:`(1/2,1/2,0)` そのものであり、
慣用単位胞の中心並進と同じ集合になる。

なお、ここで検算したのは、原子を等価な位置に置いた理想構造の胞の取り直しに限られる。
特定の計算コードに読み込んだ構造が同じかどうかは、そのコードの配列規約と単位を含めて別に確かめる必要がある。

.. _act-transform-summary:

変換後の構造を計算に使うとき
----------------------------

原子を置いた構造の記述を変えるときの主な操作を下表にまとめる。変換した構造を計算に使うときは、
入力先の\ :ref:`格子ベクトルの配列規約<lt-array-conventions>`\ も必要になる。

.. list-table:: 構造の記述を変えたときの原子座標
   :name: act-transform-table
   :header-rows: 1
   :widths: 24 36 40

   * - 操作
     - 原子座標の変換
     - 条件と保存されるもの
   * - 基底の変更と原点移動
     - :math:`\boldsymbol s'=P^{-1}(\boldsymbol s-\boldsymbol t)` を折り返す
     - 原子間変位と格子は保つ。分率座標の数値は変わる。
   * - 慣用単位胞から基本単位胞への縮小
     - 変換後に、同じ元素で座標が一致する原子をまとめる
     - 胞あたりの原子数は格子点の数に比例して減る。
   * - 超胞 :math:`A_{\rm sup}=AM`
     - :math:`M^{-1}(\boldsymbol s_j+\boldsymbol n)` を剰余類の代表 :math:`\boldsymbol n` について並べる
     - 原子数は :math:`|\det M|` 倍。元の周期構造を再現するが、周期として扱う並進格子は粗くなる。
   * - Cartesian回転 :math:`A'=QA`
     - 分率座標は変わらない。Cartesian位置は :math:`\boldsymbol r'=Q\boldsymbol r`
     - 長さ・角度・体積を保つ。
   * - 対称性への理想化
     - 格子や原子座標を許容差に基づき調整する場合がある
     - 入力と厳密に同じ数値構造とは限らない。許容差と設定を記録する。

同じ結晶を表すには、格子と座標だけでなく、原子種・占有率・単位・境界条件もすべて整合していなければならない。
格子基底の変更、胞の拡大・縮小、Cartesian空間全体の回転、\ :ref:`対称性を使った構造の理想化<lt-standardize-cell>`\ は別の操作である。
これらを一つの「座標変換」とみなさないことが、誤入力や物理量の向きの取り違えを防ぐ。

関連資料
--------

* :ref:`lattice-transform` — 格子基底の変換、超胞の格子、Cartesian回転。
* :ref:`lt-cell-transform` — FCCの慣用単位胞と基本単位胞の間の変換。
* :ref:`asymmetric-unit-and-cif` — 対称操作で代表原子から等価な原子を展開する。
* :ref:`lt-structure-input` — 構造の標準化、ファイル形式、配列規約。
* :ref:`periodic_boundary` — 超胞によるブリルアンゾーンとバンドの変化。

参考文献
--------

* IUCr, *International Tables for Crystallography*, Vol. A (2006), Chapter 5.1 “Transformations of the coordinate system (unit-cell transformations)”.
