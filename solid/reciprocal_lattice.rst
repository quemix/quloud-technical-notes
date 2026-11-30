.. _reciprocal-lattice:

======
逆格子
======

結晶中の波や回折を扱うときには、実空間の格子に対応する\ **逆格子（reciprocal lattice）**\ を用いる。
ここでは、まず逆格子の基本並進ベクトルを定義し、格子と同じ周期をもつ平面波の波数が逆格子ベクトルに限られることを示す。
最後に、中心並進をもつ慣用単位胞の辺から作ったベクトルのうち、どれが逆格子ベクトルになるかの条件を導く。
この条件は、のちに学ぶ\ :ref:`回折<diffraction>`\ の反射条件にそのまま結びつく。

**前提知識**: :ref:`格子行列<lattice-translations>` :math:`A`、:ref:`分率座標<coordinates>`、
:ref:`中心並進<centring-translation>`。

**学習目標**:

* 逆格子の基本並進ベクトルを定義し、格子行列との関係 :math:`B=2\pi A^{-\mathsf T}` を導ける。
* 格子と同じ周期をもつ関数が、逆格子ベクトルを波数とする平面波だけで展開できることを説明できる。
* 中心並進のある慣用単位胞において、どの整数の指数が逆格子ベクトルを表すかを判定できる。

.. _reciprocal-basis:

逆格子の基本並進ベクトル
------------------------

実格子の基本並進ベクトル :math:`\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3` から、逆格子の基本並進ベクトルを次の外積で定める。
ここでは固体物理で一般的な :math:`2\pi` を含む規約を用いる（結晶学では :math:`2\pi` を含めない定義も使われる）。

.. math::
  \begin{aligned}
  \boldsymbol{b}_1 &= 2\pi\frac{\boldsymbol{a}_2\times\boldsymbol{a}_3}
  {\boldsymbol{a}_1\cdot \left(\boldsymbol{a}_2\times\boldsymbol{a}_3\right)},\\
  \boldsymbol{b}_2 &= 2\pi\frac{\boldsymbol{a}_3\times\boldsymbol{a}_1}
  {\boldsymbol{a}_1\cdot \left(\boldsymbol{a}_2\times\boldsymbol{a}_3\right)},\\
  \boldsymbol{b}_3 &= 2\pi\frac{\boldsymbol{a}_1\times\boldsymbol{a}_2}
  {\boldsymbol{a}_1\cdot \left(\boldsymbol{a}_2\times\boldsymbol{a}_3\right)}.
  \end{aligned}
  :label: bvec

この定義から、外積の性質により :math:`\boldsymbol b_1` は :math:`\boldsymbol a_2,\boldsymbol a_3` の両方に垂直になる。
一方、:math:`\boldsymbol a_1` との内積をとると分子のスカラー三重積が分母と等しくなり、:math:`2\pi` が残る。
添字を巡回させれば、3組の関係はクロネッカーのデルタ（:math:`\delta_{ij}` は :math:`i=j` で1、それ以外で0）を用いて次のようにまとめられる。

.. math::
  \boldsymbol{a}_i \cdot \boldsymbol{b}_j = 2\pi\delta_{ij}
  :label: ortho

:numref:`fig-lattice-reciprocal-vectors`\ に二次元の例を示す。:math:`\boldsymbol b_1` は
:math:`\boldsymbol a_2` に垂直であり、隣り合う平行線の間で内積 :math:`\boldsymbol b_1\cdot\boldsymbol r`
が :math:`2\pi` ずつ変化する。この平行線の組は、格子点をすべて含む\ :ref:`格子面<lattice-planes-miller>`\ の
二次元版に当たり、逆格子ベクトルはその面の法線方向を向く。

.. figure:: images/lattice_reciprocal_vectors.svg
   :name: fig-lattice-reciprocal-vectors
   :alt: 斜めの格子点列をa2に平行な線で結んだ図。原点からの逆格子ベクトルb1が各線に垂直である。
   :width: 90%
   :align: center

   黒い点は実格子点。灰色の各線上では :math:`\boldsymbol b_1\cdot\boldsymbol r` が一定で、
   :math:`\boldsymbol a_1` の方向に一つ隣の線へ移ると内積が :math:`2\pi` 増える。
   逆格子ベクトルの矢印は向きを示す。

次に、実格子の格子行列 :eq:`amat` と同様に、逆格子の基本並進ベクトルを列に並べた行列

.. math::
  B \equiv
  (\boldsymbol b_1,\boldsymbol b_2,\boldsymbol b_3)
  =
  \begin{pmatrix}
  b_{1}^x & b_{2}^x & b_{3}^x \\
  b_{1}^y & b_{2}^y & b_{3}^y \\
  b_{1}^z & b_{2}^z & b_{3}^z
  \end{pmatrix}
  :label: bmat

を定義する。行列積 :math:`A^\top B` の :math:`(i,j)` 成分は式\ :eq:`ortho`\ の内積 :math:`\boldsymbol a_i\cdot\boldsymbol b_j` に等しいため、単位行列 :math:`I` を用いて

.. math::
  A^\top B
  =
  \begin{pmatrix}
  a_{1}^x & a_{1}^y & a_{1}^z \\
  a_{2}^x & a_{2}^y & a_{2}^z \\
  a_{3}^x & a_{3}^y & a_{3}^z \\
  \end{pmatrix}
  \begin{pmatrix}
  b_{1}^x & b_{2}^x & b_{3}^x \\
  b_{1}^y & b_{2}^y & b_{3}^y \\
  b_{1}^z & b_{2}^z & b_{3}^z \\
  \end{pmatrix}
  = 2\pi I
  :label: abortho

が成り立つ。この関係を逆行列について解くと、

.. math::
  A^{-1} = \frac{1}{2\pi}B^\top
  , \quad
  B^{-1} = \frac{1}{2\pi}A^\top
  :label: inverse

が得られる。したがって、格子行列 :math:`A` から逆格子行列 :math:`B=2\pi A^{-\top}` が直ちに求まる。
また、位置 :math:`\boldsymbol r` の分率座標（式\ :eq:`fractional-cartesian-matrix`）は
:math:`\boldsymbol s=A^{-1}\boldsymbol r=B^\top\boldsymbol r/2\pi` と書けるため、その第 :math:`i` 成分は
:math:`s_i=\boldsymbol b_i\cdot\boldsymbol r/2\pi` のように、逆格子ベクトルとの内積で取り出せる。

.. _reciprocal-lattice-vectors:

逆格子ベクトルと周期関数
------------------------

逆格子の基本並進ベクトルの整数結合 :math:`\boldsymbol g=B\boldsymbol h`\ （:math:`\boldsymbol h\in\mathbb Z^3`）を\ **逆格子ベクトル**\ と呼び、その全体が逆格子をなす。
実格子の並進ベクトルを :math:`\boldsymbol R=A\boldsymbol n`\ （:math:`\boldsymbol n\in\mathbb Z^3`）と書くと、両者の内積は式\ :eq:`abortho`\ より

.. math::
  \boldsymbol g\cdot\boldsymbol R=\boldsymbol h^\top B^\top A\,\boldsymbol n=2\pi\,\boldsymbol h^\top\boldsymbol n

となり、必ず :math:`2\pi` の整数倍になる。したがって、波数 :math:`\boldsymbol g` の平面波に格子並進を施したときの位相因子は、
どの :math:`\boldsymbol R` に対しても :math:`e^{i\boldsymbol g\cdot\boldsymbol R}=1` を満たす。

逆に、すべての格子並進に対して位相因子が1になる波数は、逆格子ベクトルに限られる。
実際、:math:`B` は正則なので、任意の波数はまず実数成分のベクトル :math:`\boldsymbol h` を用いて :math:`\boldsymbol g=B\boldsymbol h` と表せる。
ここで並進に :math:`\boldsymbol R=\boldsymbol a_i` を選ぶと、式\ :eq:`ortho`\ より :math:`\boldsymbol g\cdot\boldsymbol a_i=2\pi h_i` となる。
位相因子 :math:`e^{i\boldsymbol g\cdot\boldsymbol a_i}` が1になるには :math:`h_i` が整数でなければならず、3本の基本並進ベクトルすべてにこの条件を課すことで、:math:`\boldsymbol h` の全成分が整数に確定する。

.. _periodic:

結晶中の電子密度やポテンシャルは、任意の格子ベクトル :math:`\boldsymbol R` について

.. math::
   :label: periodic0

   \rho(\boldsymbol r+\boldsymbol R)=\rho(\boldsymbol r)

を満たす、格子と同じ周期の関数である。

.. _periodic-fourier-series:

このような周期関数を平面波の重ね合わせ（フーリエ級数）で表すと、格子並進で位相が変わらない波数だけが寄与する。
したがって、和をとる範囲は逆格子ベクトル :math:`\boldsymbol g` の全体に限られ、

.. math::
   :label: periodic-fourier

   \rho(\boldsymbol r)=\sum_{\boldsymbol g}\rho_{\boldsymbol g}\,e^{i\boldsymbol g\cdot\boldsymbol r}

と展開できる。ここで :math:`\rho_{\boldsymbol g}` は、平面波 :math:`e^{i\boldsymbol g\cdot\boldsymbol r}` がどれだけ含まれるかを表すフーリエ係数である。
:math:`\boldsymbol r` を格子ベクトル :math:`\boldsymbol R` だけ平行移動しても、各平面波に掛かる因子が :math:`e^{i\boldsymbol g\cdot\boldsymbol R}=1` となるため、和の各項は変わらず、式\ :eq:`periodic0`\ の周期性が保たれる。

一次元の格子で格子定数を :math:`a` とした具体例を\ :numref:`fig-periodic-fourier-components`\ に示す。
第2高調波は基本波の半分の周期をもつが、どちらも :math:`a` だけ平行移動すると元の値に戻る。
このため、二つの波の成分と定数項を足し合わせた密度も、周期 :math:`a` ごとに同じ形を繰り返す。

.. figure:: images/periodic_fourier_components.svg
   :name: fig-periodic-fourier-components
   :alt: 基本波は距離aで1周期、第2高調波は同じ距離で2周期を描く。二つの波と定数を足した密度も距離aごとに同じ形を繰り返す。
   :width: 100%
   :align: center

   上段の :math:`0.35\cos(2\pi x/a)` は :math:`g=\pm2\pi/a`、
   中段の :math:`0.2\cos(4\pi x/a)` は :math:`g=\pm4\pi/a` の平面波の組に対応する。
   下段はこの二成分に :math:`g=0` の定数項1を足した密度の模式例。
   縦の破線が周期一つ分の境界を示す。

.. _centred-reciprocal-lattice:

中心並進のある胞の逆格子
------------------------

慣用単位胞の辺 :math:`A_{\rm c}=(\boldsymbol c_1,\boldsymbol c_2,\boldsymbol c_3)` を使って周期性を表す場合、どの並進に対して位相因子が1になる必要があるだろうか。
胞の辺から式\ :eq:`bvec`\ と同様に :math:`B_{\rm c}=2\pi A_{\rm c}^{-\top}` を作れば、その列の整数結合は胞の辺に沿う並進の条件を満たす。
しかし、\ :ref:`中心並進<centring-translation>`\ をもつ格子には、辺の整数結合だけでは表せない並進が存在する。
そのため、:math:`B_{\rm c}` の列をそのまま逆格子の基本並進ベクトルとみなすことはできない。

中心並進の分率座標に原点を含めた集合を :math:`T` とおくと、格子ベクトルは式\ :eq:`centred-lattice`\ のとおり
:math:`\boldsymbol R=A_{\rm c}(\boldsymbol n+\boldsymbol\tau)`\ （:math:`\boldsymbol n\in\mathbb Z^3`、:math:`\boldsymbol\tau\in T`）と書ける。
ここで波数を :math:`\boldsymbol g=B_{\rm c}\boldsymbol h_{\rm c}` と表せば、:math:`A_{\rm c}^\top B_{\rm c}=2\pi I` より

.. math::
  \boldsymbol g\cdot\boldsymbol R=2\pi\,\boldsymbol h_{\rm c}^\top(\boldsymbol n+\boldsymbol\tau)

となる。これがすべての :math:`\boldsymbol n` と :math:`\boldsymbol\tau` について :math:`2\pi` の整数倍になるのは、:math:`\boldsymbol h_{\rm c}` が整数であり、かつ

.. math::
  \boldsymbol h_{\rm c}^\top\boldsymbol\tau\in\mathbb Z\qquad\text{for all }\boldsymbol\tau\in T
  :label: centred-reciprocal-condition

が成り立つときに限られる。したがって、:math:`\boldsymbol h_{\rm c}` が整数であっても、式\ :eq:`centred-reciprocal-condition`\ を満たさない :math:`B_{\rm c}\boldsymbol h_{\rm c}` は逆格子ベクトルではない。

指数を :math:`\boldsymbol h_{\rm c}=(h,k,l)^\top` と書くと、代表的な立方格子における条件は次の通りである。

* **体心立方格子（BCC）**: :math:`T=\{(0,0,0),(1/2,1/2,1/2)\}` である。体心並進との内積は :math:`(h+k+l)/2` となるため、:math:`h+k+l` が偶数のときに逆格子ベクトルが得られる。
* **面心立方格子（FCC）**: 3つの面心並進から、:math:`k+l`、:math:`h+l`、:math:`h+k` がすべて偶数という条件が得られる。したがって、:math:`h,k,l` がすべて偶数、またはすべて奇数でなければならない。例えば :math:`B_{\rm c}(1,0,0)^\top` は条件を満たさず、:math:`B_{\rm c}(2,0,0)^\top` や :math:`B_{\rm c}(1,1,1)^\top` が逆格子ベクトルになる。

このようにして得られる条件 :eq:`centred-reciprocal-condition` は、回折において中心並進が許す反射の指数条件（反射条件）と一致する。
中心並進で移り合う原子からの散乱波の位相和から同じ条件を導く過程は、\ :ref:`中心並進による打ち消し<sf-centring-extinction>`\ で詳しく示す。

参考文献
--------

* IUCr, `Reflection conditions <https://dictionary.iucr.org/Reflection_conditions>`_.
