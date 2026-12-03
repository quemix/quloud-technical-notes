.. _coordinates-and-structure:

====================
分率座標と結晶構造
====================

:ref:`格子<lattice-points>`\ は繰り返しの規則だけを与え、格子点は繰り返しの基準点であって原子の位置と一致するとは限らない。
結晶構造を完全に指定するには、格子に加えて、単位構造をつくる原子の種類と、各原子の位置が必要になる。
ここでは、単位胞内の位置を格子ベクトルの係数で表す「分率座標」を導入し、結晶構造を格子と原子の座標の組として書く。
分率変位と計量行列から原子間の距離と結合角を求め、ある並進が中心並進になるかを原子の種類まで含めて判定する。
最後に、この二つの方法をペロブスカイト型構造に適用する。

**前提知識**: :ref:`格子行列<lattice-translations>` :math:`A`、:ref:`基本単位胞と慣用単位胞<lattice-unit-cells>`、
:ref:`中心並進<centring-translation>`、:ref:`計量行列<lattice-metric>` :math:`g`、:ref:`逆格子<reciprocal-lattice>` :math:`B`。

**学習目標**:

* 分率座標とCartesian座標を、格子行列を使って相互に変換できる。
* 結晶構造を、格子と各原子の種類・分率座標の組として書き表せる。
* 計量行列を使い、周期像まで含めて原子間の距離と結合角を求められる。
* 原子の種類まで含めて、ある並進が中心並進になるかを判定できる。

.. _coordinates:

格子座標（分率座標）
--------------------

結晶中の任意の位置は、直交座標（Cartesian座標、XYZ座標）の成分

.. math::
  \boldsymbol{r}
  =
  \begin{pmatrix}
  x \\
  y \\
  z
  \end{pmatrix}
  :label: rpos

で表すほかに、格子ベクトルを基底にとって

.. math::
  \boldsymbol{r}
  =
  s_1 \boldsymbol{a}_1 +
  s_2 \boldsymbol{a}_2 +
  s_3 \boldsymbol{a}_3
  :label: rlat

と表すこともできる。このときの係数 :math:`s_i` を格子座標、または分率座標（fractional coordinates）と呼ぶ。
列ベクトル :math:`\boldsymbol{s}=(s_1,s_2,s_3)^\top` にまとめれば、格子行列 :eq:`amat` を用いて
直交座標と分率座標を次のように相互変換できる。

.. math::
  \boldsymbol r=A\boldsymbol s,\qquad
  \boldsymbol s=A^{-1}\boldsymbol r
  :label: fractional-cartesian-matrix

本ノートでは格子ベクトルを格子行列の列に並べ、分率座標も列ベクトルで表す。そのため、\ :ref:`格子ベクトルを行に格納するAPI<lt-array-conventions>`\ へ渡す際は、
格子行列を転置して扱う必要がある。

:numref:`fig-lattice-fractional-coordinates`\ は二次元での具体例であり、斜めの基底に沿った二つの成分を
足し合わせて位置を決めている（点線はそれぞれの基底ベクトルに平行である）。

.. figure:: images/lattice_fractional_coordinates.svg
   :name: fig-lattice-fractional-coordinates
   :alt: 斜めに交わる格子ベクトルa1、a2を辺とする平行四辺形。a1の半分とa2の4分の3を足した位置を点で示す。
   :width: 90%
   :align: center

   二次元の例。矢印 :math:`\boldsymbol r` の終点は、分率座標 :math:`(1/2,3/4)` にある。

逆格子の関係 :math:`A^{-1}=B^\top/2\pi`\ （式\ :eq:`inverse`）を使うと、分率座標は :math:`\boldsymbol s=B^\top\boldsymbol r/2\pi` とも書ける。
その第 :math:`i` 成分 :math:`s_i=\boldsymbol b_i\cdot\boldsymbol r/2\pi` は、位置と逆格子ベクトルとの内積で取り出せる。

結晶の周期性により、格子ベクトルだけ離れた点どうしは物理的に同等である。そのため、同等な点の中から
単位胞内の代表点を1つだけ選ぶときは、\ :math:`s_i` の範囲を

.. math::
  0 \leq s_i < 1
  :label: alpha

という半開区間にとる。\ :math:`s_i = 1` の点は :math:`s_i = 0` の点から :math:`\boldsymbol a_i` だけずれた同等な点にあたるため、
重複を避ける目的で範囲から除いている。

なお、分率座標の数値は「どの単位胞の辺を基準にするか」によって変わる。:math:`A` の代わりに慣用単位胞の辺を並べた行列を使えば、
慣用単位胞を基準とした分率座標が得られる。

.. _crystal-structure-coordinates:

格子と原子の座標で結晶構造を書く
--------------------------------

選んだ単位胞の格子行列を :math:`A` とし、胞内の原子 :math:`j` の元素を :math:`X_j`、分率座標を :math:`\boldsymbol s_j` とする。
結晶構造は組 :math:`\{A;\ (X_j,\boldsymbol s_j)\}` で指定でき、結晶中のすべての原子は、各原子を胞の辺の整数結合だけ平行移動した

.. math::
  :label: crystal-structure-positions

  \boldsymbol r_{j,\boldsymbol n}=A(\boldsymbol s_j+\boldsymbol n),\qquad \boldsymbol n\in\mathbb Z^3

の位置にある。各 :math:`\boldsymbol s_j` は式\ :eq:`alpha`\ の範囲にとり、同じ原子を二度数えないようにする。

基本単位胞を選べば、胞内の原子の組がそのまま1つの格子点に付随する単位構造になる。
慣用単位胞を選んだ場合、胞内の原子は、単位構造を胞内の各格子点に置いた複製の集まりになる。
例えばNaCl型構造の立方慣用単位胞（一辺 :math:`a`）には、F中心の4つの格子点 :math:`(0,0,0)`、:math:`(0,1/2,1/2)`、:math:`(1/2,0,1/2)`、:math:`(1/2,1/2,0)` にNaが、
それぞれから :math:`(1/2,0,0)` だけずれた位置にClがあり、計8原子が入る。
格子点1つあたりの単位構造は、Naとそこから :math:`a/2` だけ離れたClの2原子である。
同じ結晶を基本単位胞で書き直す手順は\ :secref:`原子座標の変換と超胞<act-cell-reduction>`\ で扱う。

.. _interatomic-distance:

原子間距離と結合角
------------------

2つの原子の分率座標の差 :math:`\Delta\boldsymbol s` は、直交座標では変位ベクトル :math:`A\Delta\boldsymbol s` に当たる。
\ :ref:`計量行列<lattice-metric>`\ を使うと、その長さ（原子間距離）は

.. math::
  :label: interatomic-distance

  d^2=|A\Delta\boldsymbol s|^2=\Delta\boldsymbol s^\top g\,\Delta\boldsymbol s

で求まる。原子 :math:`j` から見た2つの原子への変位を :math:`\Delta\boldsymbol s_1`、:math:`\Delta\boldsymbol s_2` とすれば、結合角 :math:`\phi` は

.. math::
  :label: bond-angle

  \cos\phi=\frac{\Delta\boldsymbol s_1^\top g\,\Delta\boldsymbol s_2}
  {\sqrt{\Delta\boldsymbol s_1^\top g\,\Delta\boldsymbol s_1}\sqrt{\Delta\boldsymbol s_2^\top g\,\Delta\boldsymbol s_2}}

である。どちらも分率変位と計量行列（格子定数）から決まり、結晶が空間でどちらを向いているかによらない。

ここで注意したいのは、単位胞内の代表点どうしの差が最も近い組を与えるとは限らないことである。
周期像も含めると、同じ2つの原子の間の変位は :math:`\Delta\boldsymbol s+\boldsymbol n`\ （:math:`\boldsymbol n\in\mathbb Z^3`）のすべてで表され、
最近接の距離はその中の最小値になる。

NaCl型構造の基本単位胞（\ :ref:`FCCの基本並進ベクトル<lt-fcc-cell>`\ を辺とする、辺どうしが60°の胞）で確かめる。
計量行列は

.. math::

  g=\frac{a^2}{4}
  \begin{pmatrix}
  2&1&1\\
  1&2&1\\
  1&1&2
  \end{pmatrix}

である。Naを原点に、Clを代表点 :math:`(1/2,1/2,1/2)` に置く（この座標は\ :secref:`胞の縮小と重なる原子<act-cell-reduction>`\ で慣用単位胞の座標から導く）と、式\ :eq:`interatomic-distance`\ から :math:`d^2=\tfrac{a^2}{16}(2\cdot3+1\cdot6)=3a^2/4`、
すなわち :math:`d=\sqrt3\,a/2` になる。
しかし、この代表点から :math:`(0,0,1)` を引いた周期像 :math:`(1/2,1/2,-1/2)` では :math:`d^2=a^2/4`、つまり :math:`d=a/2` となり、こちらが最近接のNa–Cl距離である。
同じClの別の周期像 :math:`(1/2,-1/2,1/2)` も距離 :math:`a/2` にあり、二つの変位から式\ :eq:`bond-angle`\ で求めた余弦は0になる。
Naを囲む六つの最近接Clは八面体の頂点をなす。Cl–Na–Clの角度は、隣り合うClの組では90°、Naを挟んで向かい合う組では180°である。

.. _atomic-motif:

中心並進と原子の種類
--------------------

\ :ref:`中心並進<centring-translation>`\ は格子点についての性質である。
単位胞の中心に原子があるだけでは中心並進とはいえず、その並進によって結晶構造全体（原子の種類も含めて）が
自分自身に重ならなければならない。式\ :eq:`crystal-structure-positions`\ で書けば、並進 :math:`\boldsymbol\tau` が中心並進であるのは、
すべての原子 :math:`j` について :math:`\boldsymbol s_j+\boldsymbol\tau`\ （成分から整数を引いて胞内に戻した位置）に同じ元素 :math:`X_j` の原子があるときに限られる。

例えばCsCl型構造では、立方体の頂点 :math:`(0,0,0)` にCs、体心 :math:`(1/2,1/2,1/2)` にClが配置されている。
頂点から体心へ並進するとCsの位置にClが移ってしまい結晶構造が保たれないため、この構造はBCCではなく\ **単純立方格子**\ に分類される。
単位構造はCsとClの2原子で、格子点は立方体の頂点だけにある。

これに対し、NaCl型構造で面心への並進 :math:`(0,1/2,1/2)` を施すと、Naは別のNaの位置へ、Clは別のClの位置へ移る。
3つの面心並進のどれでも元素が保たれるので、NaCl型構造の格子はFCCであり、慣用単位胞の8原子は格子点4個分の単位構造（各2原子）からなる。

.. |cubic-perovskite| replace:: ペロブスカイト型構造

.. _perovskite-structure:

|cubic-perovskite|
----------------------

理想的なペロブスカイト型酸化物 ABO\ :sub:`3`\ は立方晶で、空間群は :math:`Pm\bar{3}m` である。
6個の酸素（O）がつくる正八面体の中心が\ **Bサイト**、八面体の網目の隙間でAが占める位置が\ **Aサイト**\ である。
例えば BaTiO\ :sub:`3`\ では、BサイトにTi、AサイトにBaが入る。

一辺 :math:`a` の立方体の頂点にAを置くと、Bは体心に、Oは各面の中心に来る（\ :numref:`fig-perovskite-octahedra`\ 左）。
各頂点のAは8つの胞に、各面の中心にあるOは2つの胞にまたがる。したがって1胞にはAが :math:`8/8=1` 個、Bが1個、Oが :math:`6/2=3` 個入る。計5原子で1化学式単位である。

.. figure:: images/perovskite_octahedra.svg
   :name: fig-perovskite-octahedra
   :alt: 左の立方胞では頂点にA、体心にB、各面の中心にOがある。右では隣り合う二つの八面体の中心Bを結ぶ線の中央に、両方の頂点を兼ねるOがある。
   :width: 95%
   :align: center

   左はAを原点に取った立方胞、右は隣り合う二つのBO\ :sub:`6`\ 八面体である。緑の四角はA、青のひし形はB、橙の丸はOを表す。
   右の輪で囲んだOは両方の八面体に属する。

Bを原点に取ると、Bを囲むOの位置が読みやすい。胞の辺はそのままで、すべての分率座標から
新しい原点の位置 :math:`\boldsymbol t=(1/2,1/2,1/2)^\top` を引き、各成分を :math:`[0,1)` に戻す（\ :secref:`原点移動と原子座標<lt-origin-shift>`）。
例えば :math:`(1/2,1/2,0)` にあったOの座標は :math:`(0,0,-1/2)` になり、胞内では :math:`(0,0,1/2)` に当たる。

.. list-table:: 同じ立方晶構造を二つの原点で表した分率座標
   :name: tbl-perovskite-origins
   :header-rows: 1

   * - 原子
     - Aを原点に取る
     - Bを原点に取る
   * - A
     - :math:`(0,0,0)`
     - :math:`(1/2,1/2,1/2)`
   * - B
     - :math:`(1/2,1/2,1/2)`
     - :math:`(0,0,0)`
   * - O
     - :math:`(1/2,1/2,0)`
     - :math:`(0,0,1/2)`
   * - O
     - :math:`(1/2,0,1/2)`
     - :math:`(0,1/2,0)`
   * - O
     - :math:`(0,1/2,1/2)`
     - :math:`(1/2,0,0)`

Bの最近接には、3本の軸の正負に1個ずつ、計6個のOがある。例えばBを原点に取った表の :math:`(1/2,0,0)` のOと、
式\ :eq:`crystal-structure-positions`\ で隣の胞に移した :math:`(-1/2,0,0)` のOが一対になる。Bはこの3対の中心にあり、理想構造の反転中心である。

Aを囲む最近接のOは12個である。Aを原点に取ると、Oへの最近接変位は :math:`(\pm1/2,\pm1/2,0)` とその成分を入れ替えたものである。
0となる成分には3通りの選び方があり、そのそれぞれに残る2成分の符号の組が4通りある。

最近接距離は、立方胞の計量行列 :math:`g=a^2 I` （:math:`I` は単位行列）と式\ :eq:`interatomic-distance`\ から求まる。
B–Oでは分率変位の1成分、A–Oでは2成分が絶対値 :math:`1/2` なので、

.. math::

   d_{\mathrm{B-O}}^2=a^2(1/2)^2=a^2/4,\qquad
   d_{\mathrm{A-O}}^2=a^2[(1/2)^2+(1/2)^2]=a^2/2.

したがってB–O距離は :math:`a/2`、A–O距離は :math:`a/\sqrt{2}` である。

413 Kの立方晶 BaTiO\ :sub:`3`\ について、Nakataniらは単結晶X線回折で格子定数 :math:`a=4.0097` Å（約4.0 Å）を得た。
この平均構造の最近接距離はTi–Oが :math:`4.0097/2\simeq 2.005` Å、Ba–Oが :math:`4.0097/\sqrt{2}\simeq 2.835` Åとなる（\ `Nakataniらの413 Kの構造データ <https://doi.org/10.1107/S2052520615022544/bp5079sup1.cif>`__）。

八面体の中心で測るO–B–O角は、Oが別の軸上にあれば90°、同じ軸の反対側にあれば180°である。
式\ :eq:`bond-angle`\ の分母はどちらの組でも :math:`(a/2)^2` である。BからOへ向かう2本の変位は、別の軸上では直交して内積は0、同じ軸上では逆向きで内積は :math:`-a^2/4` となり、余弦はそれぞれ0と :math:`-1` になる。

隣り合う二つの八面体は、中間にあるOを一つの頂点として共有する（\ :numref:`fig-perovskite-octahedra`\ 右）。
このOから両側のBに向かう変位は、同じ軸に沿う長さ :math:`a/2` の逆向きの2本なので、B–O–B角は180°である。
この\ **頂点共有**\ が3本の軸のどの方向にも続くため、BO\ :sub:`6`\ 八面体は三次元の網目をつくる（\ `HowardとStokes（1998） <https://doi.org/10.1107/S0108768198004200>`__）。

この構造の格子は単純立方（P）である。Aを原点に取ると、体心への並進 :math:`\boldsymbol\tau=(1/2,1/2,1/2)` はAをBの位置へ移す。
面心への並進 :math:`(1/2,1/2,0)` では、胞内に戻すと :math:`(1/2,0,1/2)` と :math:`(0,1/2,1/2)` のOが入れ替わる。
しかし、同じ並進でAはOの位置へ、Bは :math:`(0,0,1/2)` の空いた位置へ移る。
Aは立方体の頂点だけにあるため、Aを同種の原子に重ねる並進は胞の辺の整数結合に限られる。
したがって、\ :ref:`CsCl型と同じ判定<atomic-motif>`\ を使うと中心並進はなく、5原子が格子点1個に付随する。

BaTiO\ :sub:`3`\ の\ :ref:`強誘電相<ferroelectricity>`\ では、Tiが八面体の中心から変位する。
SrTiO\ :sub:`3`\ では、約105 K以下で、理想構造からの別のずれとして、隣り合う\ :ref:`八面体の回転<sm-octahedral-rotation>`\ が見られる。

関連資料
--------

* :ref:`lattice` — 格子と格子点、基本単位胞と慣用単位胞、中心並進。
* :ref:`periodic` — 格子と同じ周期をもつ関数とフーリエ級数。
* :ref:`crystal-symmetry-operations` — 分率座標で対称操作を表す。
* :ref:`atomic-coordinate-transform` — 原点や胞を取り替えたときの原子座標。

参考文献
--------

* C\. J. Howard and H. T. Stokes, “Group-theoretical analysis of octahedral tilting in perovskites,” *Acta Crystallographica B* **54**, 782–789 (1998), `doi:10.1107/S0108768198004200 <https://doi.org/10.1107/S0108768198004200>`__.
* T\. Nakatani, A. Yoshiasa, A. Nakatsuka, T. Hiratoko, T. Mashimo, M. Okube, and S. Sasaki, “Variable-temperature single-crystal X-ray diffraction study of tetragonal and cubic perovskite-type barium titanate phases,” *Acta Crystallographica B* **72**, 151–159 (2016), `doi:10.1107/S2052520615022544 <https://doi.org/10.1107/S2052520615022544>`__. 413 Kの格子定数・原子位置・結合長は付属の結晶構造データによる.
