.. _lattice-transform:

==================================
格子基底と座標系の変換
==================================

同じ格子であっても、基本単位胞と慣用単位胞の選択や、基底・座標軸の取り方を変えれば、格子ベクトルの数値は変わる。ここでは、格子基底の変更・超胞・Cartesian座標の回転を行列で定式化し、それに伴って格子基底でのベクトルの成分・逆格子ベクトル・結晶方向および格子面の指数がどう変換されるかを確認する。
この記事の変換は格子だけで決まる。単位胞内の原子の座標が原点の取り方や胞の大きさによってどう変わるかは、\ :ref:`原子座標の変換と超胞<atomic-coordinate-transform>`\ で扱う。

**前提知識**: 3次元線形代数、:ref:`格子行列<lattice-translations>` :math:`A`、
:ref:`逆格子行列<reciprocal-lattice>` :math:`B`、
:ref:`計量行列<lattice-metric>` :math:`g`、:ref:`方向指数とMiller指数<crystal-directions-planes>`。

**学習目標**:

* 同じ格子を保つ基本並進ベクトルの取り直しの条件を導き、慣用単位胞や超胞への変換と区別する。
* 超胞に入る元の格子点を、:math:`\mathbb Z^3/M\mathbb Z^3` の代表として求める。
* Cartesian回転に伴う格子行列とベクトルの成分の変換を求める。
* 逆格子ベクトル、結晶方向、Miller指数の変換を区別する。

格子の記述を変えるときの主な操作を下表にまとめる。

.. list-table:: 格子の記述を変えたときの主な量
   :name: lt-transform-summary
   :header-rows: 1
   :widths: 24 36 40

   * - 操作
     - 変換する量
     - 条件と保存されるもの
   * - 基本並進ベクトルの組の変更 :math:`A'=AP`
     - ベクトルの成分 :math:`\boldsymbol u'=P^{-1}\boldsymbol u`, :math:`B'=BP^{-\mathsf T}`
     - :math:`P\in GL(3,\mathbb Z)` なら並進格子、体積、距離を保つ。
   * - 慣用単位胞と基本単位胞の間の変更
     - 格子行列と、中心並進の有無
     - 同じ格子を大きさの違う胞で表す。胞に含まれる格子点の数が変わる。
   * - 超胞 :math:`A_{\rm sup}=AM`
     - 周期として扱う並進格子
     - :math:`M` が行列式0でない整数行列なら、元の格子の部分格子を生成する。胞の体積は :math:`|\det M|` 倍。
   * - Cartesian回転 :math:`A'=QA`
     - ベクトルのCartesian成分も :math:`Q` で回す
     - :math:`Q^{\mathsf T}Q=I` なら長さ・角度・体積を保つ。

格子基底の変更、胞の拡大・縮小、Cartesian空間全体の回転は別の操作である。これらを一つの「座標変換」として扱わないことが、誤入力や物理量の向きの取り違えを防ぐ。
原点の移動に伴う原子座標の変換は\ :ref:`原子座標の変換と超胞<atomic-coordinate-transform>`\ で、対称性を使った構造の理想化は\ :ref:`構造の標準化<lt-standardize-cell>`\ で扱う。

.. _lt-primitive-basis:

基本並進ベクトルの取り直し
---------------------------------------

正則行列 :math:`P` を用いて格子行列 :eq:`amat` を

.. math::

   A'=AP

のように変換することを考える。\ :math:`A`\ 系の基底での成分が :math:`\boldsymbol{u}`\ （実数の組）のベクトル :math:`A\boldsymbol{u}` を、
:math:`A'`\ 系で :math:`A'\boldsymbol{u}'` と書くと、成分の変換は

.. math::

   A\boldsymbol u=A'\boldsymbol u'
   \quad\Longrightarrow\quad
   \boldsymbol u'=P^{-1}\boldsymbol u,

となる。後述する\ :ref:`方向指数の変換<lt-index-transform>`\ はこの特別な場合である。計量行列と体積は

.. math::

   g'=P^{\mathsf T}gP,\qquad V'=|\det P|V

に変わる。

.. |same-lattice-condition| replace:: ユニモジュラ変換と格子の保存

.. _lt-same-lattice:

|same-lattice-condition|
------------------------

:math:`A` を基本並進ベクトルの組とする。格子ベクトルはすべて :math:`A` の列の整数結合なので、
新しい胞の辺を格子ベクトルから選ぶ限り :math:`P` は整数行列になる。:math:`A'=AP` も同じ格子の基本並進ベクトルの
組となるには、:math:`P` が整数行列で :math:`\det P=\pm1` であることが必要十分である。
このような行列をユニモジュラ行列（:math:`P\in GL(3,\mathbb Z)`）と呼ぶ。

:math:`P` が整数行列であれば、新しい基底ベクトルは古い基底ベクトルの整数結合で表せる。
しかし同じ格子を保つには、逆に古い基底ベクトルも新しい基底ベクトルの整数結合で書ける必要があり、
そのためには :math:`P^{-1}` も整数行列でなければならない。整数行列の逆行列が再び整数行列になる必要十分条件は
:math:`\det P=\pm1` である。この条件を満たすとき、整数の組 :math:`\boldsymbol n` と
:math:`P^{-1}\boldsymbol n` が一対一に対応し、格子点の集合と単位胞の体積がともに保たれる。

また :math:`\det P=-1` なら、基底ベクトルの向き（右手系・左手系）は反転する。体積は絶対値で同じだが、右手系を要求する入力形式では、さらに1本の軸の符号を反転するなどして右手系へ戻す。

例えば2次元正方格子で :math:`\boldsymbol a'_1=\boldsymbol a_1`、:math:`\boldsymbol a'_2=\boldsymbol a_1+\boldsymbol a_2` としても格子点は同じである。基本平行四辺形の形だけが変わる。

.. figure:: images/lattice_basis_2d.svg
   :name: lt-basis-figure
   :alt: 2次元正方格子の同じ格子点を表す標準基底とユニモジュラ変換後の基底
   :width: 80%
   :align: center

   基底を :math:`P=\begin{pmatrix}1&1\\0&1\end{pmatrix}` で変えても、格子点の集合は変わらない。平行四辺形は選んだ基底が囲む胞を示す。

:math:`P` が整数行列で :math:`|\det P|=N>1` の場合、:math:`A'` の列の整数結合は元の格子の一部（部分格子）しか
生成せず、:math:`A'` が囲む胞は元の格子点を :math:`N` 個含むことになる。この大きな胞で元の結晶を表す方法は二つある。
一つ目は、胞内の :math:`N` 個の格子点への移動を\ :ref:`中心並進<centring-translation>`\ として明示的に加え、元の格子をそのまま表す方法である。慣用単位胞がこれにあたり、例えばFCCの基本単位胞から慣用単位胞へ移る行列 :math:`P_{\rm F}^{-1}`\ （:ref:`lt-fcc-cell`）は行列式4の整数行列である。
二つ目は、:math:`A'` の並進だけを周期とみなし、胞内の :math:`N` 個の格子点に置いた単位構造の複製をすべて周期像として胞の中に取り込む方法であり、次節の\ :ref:`超胞<lt-supercell>`\ がこれにあたる。

逆向きに、中心並進をもつ慣用単位胞から出発すると、基本単位胞への :math:`P` は整数行列にならず、
:math:`|\det P|<1` となる。例えば慣用単位胞から基本単位胞への :math:`P_{\rm F}` は成分に :math:`1/2` を含み、
:math:`\det P_{\rm F}=1/4` である。どの場合も :math:`|\det P|` は新しい胞と元の胞の体積の比である。

.. |supercell-periodic-images| replace:: 超胞（スーパーセル）

.. _lt-supercell:

|supercell-periodic-images|
---------------------------

基本並進ベクトルの組 :math:`A` と整数行列 :math:`M` で

.. math::

   A_{\rm sup}=AM

とすると、:math:`|\det M|=N` の超胞は元の胞の体積の :math:`N` 倍の胞となる。例えば、対角行列 :math:`M=\mathrm{diag}(2,3,2)` なら :math:`N=12` である。
超胞が囲む領域には元の格子点が :math:`N` 個入るが、超胞ベクトルの整数結合で原点から移れるのは、そのうち原点の1個だけである。
つまり、超胞ベクトルが生成する並進格子は元の格子より疎になる（元の格子の部分格子となる）。

.. _lt-supercell-points:

超胞に入る :math:`N` 個の格子点は、元の格子点 :math:`A\boldsymbol n`\ （:math:`\boldsymbol n\in\mathbb Z^3`）を超胞の基底で表した成分

.. math::
   :label: lt-supercell-points

   \boldsymbol t_{\boldsymbol n}=M^{-1}\boldsymbol n

を :math:`[0,1)` に折り返して求める。
:math:`\boldsymbol n` と :math:`\boldsymbol n+M\boldsymbol m`\ （:math:`\boldsymbol m\in\mathbb Z^3`）は超胞の並進 :math:`A_{\rm sup}\boldsymbol m` だけ異なるので、折り返すと同じ点になる。
したがって、超胞に入る格子点は、:math:`\mathbb Z^3/M\mathbb Z^3` の剰余類の代表 :math:`N` 個と一対一に対応する。

対角行列 :math:`M=\mathrm{diag}(m_1,m_2,m_3)` なら、:math:`0\le n_i<m_i` の3重ループで代表を漏れなく選べる。
一般の非対角の :math:`M` では、この範囲が代表の組になるとは限らない。その場合は、超胞の8頂点を元の基底で表した範囲を覆うように :math:`\boldsymbol n` を広めに動かし、
折り返した成分の重複を除く。残った点の数が :math:`N` に等しければ、代表を漏れなく選べている。
\ :ref:`胞の形とブラベー格子型の数値での確認<lt-cell-shape-numerical-check>`\ の ``lattice_points`` は、この手順で格子点を列挙する。

:numref:`fig-supercell-lattice-points`\ に二次元の例を示す。上段の :math:`2\times2` の超胞には、元の格子点が4個入る。
正方格子をもとにした下段の例では、非対角の変換 :math:`M=\bigl(\begin{smallmatrix}1&1\\-1&1\end{smallmatrix}\bigr)`
で面積が2倍になり、:math:`\boldsymbol n=(0,0)` と :math:`(1,0)` の2個の格子点が入る。
:math:`\boldsymbol n=(0,1)` は :math:`(1,0)` との差 :math:`(-1,1)` が超胞の並進 :math:`M(-1,0)^{\mathsf T}` に等しいので、:math:`(1,0)` と同じ点になる。

.. figure:: images/supercell_lattice_points.svg
   :name: fig-supercell-lattice-points
   :alt: 上段は正方格子の2×2超胞で、超胞に入る格子点4個を青、それ以外を灰色で示す。下段は傾けた正方形の超胞で、原点と中心の2個の格子点が入る。
   :width: 55%
   :align: center

   上段の点線の小枠が元の単位胞、実線の大枠が :math:`2\times2` の超胞、破線の大枠が隣の周期像。
   下段では、元の正方形の単位胞に対して超胞の辺は :math:`\sqrt{2}` 倍である。
   青い点は超胞に入る（半開区間で数える）元の格子点、灰色の点はそれ以外の格子点で、下段の座標は格子点の整数の組 :math:`\boldsymbol n` を示す。

この :math:`N` 個の格子点の集合は、同じ大きな胞を慣用単位胞とみなしたときの、零ベクトルと中心並進の集合 :math:`T`\ （式\ :eq:`centred-lattice`）と同じである。
違いは、これらを格子並進として扱うか（慣用単位胞）、単位構造の複製を置く位置として扱うか（超胞）だけである（\ :ref:`ユニモジュラ変換と格子の保存<lt-same-lattice>`）。

超胞で元の結晶を表し直すには、胞内の :math:`N` 個の格子点に置いた単位構造をすべて周期像として書き出す。こうすれば結晶としての原子配列の周期性自体は変わらないが、周期境界として使う並進格子は、上で見たとおり元の格子の部分格子になる。
したがって、「結晶の物理的な周期性が同じであること」と「計算のために選んだ周期境界の並進格子が同じであること」は明確に区別する必要がある。
各原子の周期像の座標は、この格子点の成分に単位構造の原子の座標を足して求める。その手順は\ :ref:`原子座標の変換と超胞<act-supercell-images>`\ で扱う。

.. _lt-cartesian-rotation:

Cartesian座標の回転
------------------------

右手系のまま向きの異なるCartesian座標系へ移り、格子ベクトルと任意のベクトル :math:`\boldsymbol v` のCartesian成分を回転行列 :math:`Q\in SO(3)` で変換するとき

.. math::

   A'=QA,\qquad \boldsymbol v'=Q\boldsymbol v.

座標軸のほうを回転 :math:`R` で回すと見るなら成分の変換は :math:`Q=R^{\mathsf T}` で、物体を :math:`R` で回すと見るなら :math:`Q=R` である。どちらの見方でも、以下の関係は成分を変換する行列 :math:`Q` で書ける。

基底ベクトルの番号の対応を変えない限り、回転しても格子基底での成分（方向指数など）の値は変わらない。また、直交性 :math:`Q^{\mathsf T}Q=I` により計量行列は :math:`g'=A'^{\mathsf T}A'=g` と不変に保たれるため（\ :ref:`格子ベクトルの独立な成分<lattice-dof>`）、距離・角度・体積もすべて保存される。このとき、Cartesian成分で表される磁化・磁場・電場・力・速度などの物理ベクトルも同様に変換し、2階テンソルは座標表現として :math:`T'=QTQ^{\mathsf T}` と変換する。

これは結晶と、全てのベクトル・テンソルを一緒に回して座標軸を取り替える場合である。実験室で、外部磁場を固定したまま結晶だけを回す操作では、相対方向が変わり、同じ物理条件とは見なせなくなる。

.. _lt-reciprocal-transform:

逆格子行列の変換
------------------------------

逆格子行列を :math:`B=2\pi A^{-\mathsf T}` とすると :math:`A^{\mathsf T}B=2\pi I`。基底変換 :math:`A'=AP` に対して

.. math::

   B'=B P^{-\mathsf T}.

Cartesian回転も含めれば :math:`B'=QBP^{-\mathsf T}` である。

.. |direction-and-plane-indices| replace:: 結晶方向と面指数の変換

.. _lt-index-transform:

|direction-and-plane-indices|
-----------------------------

:ref:`方向指数<crystal-direction-index>` :math:`\boldsymbol u` は基底ベクトルの係数なので、同じCartesian方向を保つ係数変換は

.. math::

   \boldsymbol u'=P^{-1}\boldsymbol u.

一方、\ :ref:`Miller指数<lattice-planes-miller>` :math:`\boldsymbol h` は逆格子ベクトル（面法線）\ :math:`\boldsymbol G=B\boldsymbol h` の係数なので、同じ :math:`\boldsymbol G` を保つ指数は

.. math::

   \boldsymbol h'=P^{\mathsf T}\boldsymbol h.

方向は基底ベクトルの係数、面指数は双対基底での係数であり、変換則が逆向きになる。

変換後の指数は整数になるとは限らない。方向や面の向きだけを表すなら、分母を払って
:ref:`互いに素な整数<index-common-factor>`\ にそろえてよい。回折指数のように同じ :math:`\boldsymbol G` を表す
:math:`\boldsymbol h'=P^{\mathsf T}\boldsymbol h` は、分数成分を含む場合も含めてそのまま保ち、共通因子で約分してはならない。

この変換則は、後の章の\ :ref:`等価な方向と面の族<equivalent-directions>`\ で扱う、点群操作による指数の変換と数学的に同じ形をしている。
実際、:math:`U=P^{-1}` と置けば :math:`\boldsymbol u'=U\boldsymbol u`、:math:`\boldsymbol h'=U^{-\mathsf T}\boldsymbol h` と書け、
点群操作を格子基底で表した行列を :math:`W` としたときの :math:`\boldsymbol u\mapsto W\boldsymbol u`、:math:`\boldsymbol h\mapsto W^{-\mathsf T}\boldsymbol h`\ （式 :eq:`equivalent-direction-family`）と
形式上まったく同じである。ただし物理的な意味は異なり、基底変換は「空間上の同じベクトルを別の基底で書き直す操作」であるのに対し、点群操作 :math:`W` は「同じ基底を保ったままベクトル自体を別の等価な方向へ移す操作」である。

.. _lt-transform-related:

関連資料
---------------

* :ref:`lattice` — 格子ベクトル、単位胞、中心並進。
* :ref:`lattice-parameters` — 計量行列と、格子定数から格子ベクトルを求める方法。
* :ref:`crystal-directions-planes` — 方向指数とMiller指数、面間隔。
* :ref:`lt-cell-transform` — FCCの慣用単位胞と基本単位胞の間の変換。
* :ref:`lt-cell-shape-bravais` — 胞の形だけではブラベー格子型が決まらない例。
* :ref:`pseudocubic-cell` — 歪んだ結晶を高対称相の軸で表す。
* :ref:`atomic-coordinate-transform` — 原点移動、胞の縮小、超胞での原子座標の変換。
* :ref:`lt-structure-input` — 構造の標準化、ファイル形式、配列規約。

.. raw:: html

   <script src="../_static/js/legacy-anchors.js" defer></script>
