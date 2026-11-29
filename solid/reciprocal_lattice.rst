.. _reciprocal-lattice:

======
逆格子
======

結晶中の波や回折を扱うときには、実空間の格子に対応する逆格子（reciprocal lattice）を使う。
ここでは逆格子の基本並進ベクトルを定義し、格子と同じ周期をもつ平面波の波数が逆格子ベクトルに
限られることを示す。最後に、中心並進のある慣用単位胞の辺から作ったベクトルのうち、どれが
逆格子ベクトルになるかの条件を導く。この条件は\ :ref:`回折<diffraction>`\ の反射条件になる。

**前提知識**: :ref:`格子行列<lattice-translations>` :math:`A`、:ref:`分率座標<coordinates>`、
:ref:`中心並進<centring-translation>`。

**学習目標**:

* 逆格子の基本並進ベクトルを定義し、格子行列との関係 :math:`B=2\pi A^{-\mathsf T}` を導く。
* 格子と同じ周期の関数が、逆格子ベクトルを波数とする平面波だけで展開できることを示す。
* 中心並進のある慣用単位胞で、どの整数の指数が逆格子ベクトルを表すかを判定する。

.. _reciprocal-basis:

逆格子の基本並進ベクトル
------------------------

実格子の基本並進ベクトル :math:`\boldsymbol a_1,\boldsymbol a_2,\boldsymbol a_3` から、逆格子の基本並進ベクトルを次の外積で定める。ここでは固体物理で一般的な :math:`2\pi` を含む規約を使う（結晶学では :math:`2\pi` を含めない定義も使われる）。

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

例えば、外積の向きから :math:`\boldsymbol b_1` は :math:`\boldsymbol a_2,\boldsymbol a_3` の両方に垂直である。
一方、:math:`\boldsymbol a_1` との内積では分子のスカラー三重積が分母と等しくなり、:math:`2\pi` が残る。
添字を巡回させれば、3組の関係をまとめて次のように書ける（:math:`\delta_{ij}` は :math:`i=j` で1、それ以外で0）。

.. math::
  \boldsymbol{a}_i \cdot \boldsymbol{b}_j = 2\pi\delta_{ij}
  :label: ortho

:numref:`fig-lattice-reciprocal-vectors`\ の二次元の例では、:math:`\boldsymbol b_1` は
:math:`\boldsymbol a_2` に垂直である。隣り合う平行線の間で :math:`\boldsymbol b_1\cdot\boldsymbol r`
は :math:`2\pi` ずつ変わる。この平行線の組は、格子点をすべて含む\ :ref:`格子面<lattice-planes-miller>`\ の
二次元版で、逆格子ベクトルが面の法線を向く。

.. figure:: images/lattice_reciprocal_vectors.svg
   :name: fig-lattice-reciprocal-vectors
   :alt: 斜めの格子点列をa2に平行な線で結んだ図。原点からの逆格子ベクトルb1が各線に垂直である。
   :width: 90%
   :align: center

   黒い点は実格子点。灰色の各線上では :math:`\boldsymbol b_1\cdot\boldsymbol r` が一定で、
   :math:`\boldsymbol a_1` の方向に一つ隣の線へ移ると内積が :math:`2\pi` 増える。
   逆格子ベクトルの矢印は向きを示す。

逆格子ベクトルも、式 :eq:`amat` の :math:`A` と同じように列に並べて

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

とおく。積 :math:`A^\top B` の :math:`(i,j)` 成分は式\ :eq:`ortho`\ の内積なので、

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

となる（:math:`I` は単位行列）。この式を逆行列について解くと、

.. math::
  A^{-1} = \frac{1}{2\pi}B^\top
  , \quad
  B^{-1} = \frac{1}{2\pi}A^\top
  :label: inverse

を得る。したがって格子行列 :math:`A` から逆格子行列 :math:`B=2\pi A^{-\top}` が求まる。
また、位置 :math:`\boldsymbol r` の分率座標（式\ :eq:`fractional-cartesian-matrix`）は
:math:`\boldsymbol s=A^{-1}\boldsymbol r=B^\top\boldsymbol r/2\pi` である。第 :math:`i` 成分は
:math:`s_i=\boldsymbol b_i\cdot\boldsymbol r/2\pi` と、逆格子ベクトルとの内積で取り出せる。

.. _reciprocal-lattice-vectors:

逆格子ベクトルと周期関数
------------------------

逆格子の基本並進ベクトルの整数結合 :math:`\boldsymbol g=B\boldsymbol h`\ （:math:`\boldsymbol h\in\mathbb Z^3`）を逆格子ベクトルと呼び、その全体が逆格子である。
実格子の並進を :math:`\boldsymbol R=A\boldsymbol n`\ （:math:`\boldsymbol n\in\mathbb Z^3`）と書くと、両者の内積は

.. math::
  \boldsymbol g\cdot\boldsymbol R=\boldsymbol h^\top B^\top A\,\boldsymbol n=2\pi\,\boldsymbol h^\top\boldsymbol n

と :math:`2\pi` の整数倍になる。したがって、波数が :math:`\boldsymbol g` の平面波に格子並進を施したときの位相因子は、どの :math:`\boldsymbol R` についても :math:`e^{i\boldsymbol g\cdot\boldsymbol R}=1` である。

逆に、すべての格子並進で位相因子が1になる波数は、逆格子ベクトルに限られる。:math:`B` は正則なので、任意の波数をまず実数成分の :math:`\boldsymbol h` で :math:`\boldsymbol g=B\boldsymbol h` と書ける。
並進に :math:`\boldsymbol R=\boldsymbol a_i` を選ぶと、式\ :eq:`ortho`\ より :math:`\boldsymbol g\cdot\boldsymbol a_i=2\pi h_i` である。
位相因子が1になるには :math:`h_i` が整数でなければならない。3本の基本並進ベクトルのそれぞれにこの条件を課すと、:math:`\boldsymbol h` の全成分が整数になる。

.. _periodic:

結晶の電子密度やポテンシャルは、任意の格子ベクトル :math:`\boldsymbol R` について

.. math::
   :label: periodic0

   \rho(\boldsymbol r+\boldsymbol R)=\rho(\boldsymbol r)

を満たす、格子と同じ周期の関数である。

.. _periodic-fourier-series:

格子と同じ周期の関数を平面波の重ね合わせ（フーリエ級数）で表すと、格子並進で位相が変わらない波数だけが現れる。
したがって和を取る範囲は逆格子ベクトル :math:`\boldsymbol g` の全体であり、

.. math::
   :label: periodic-fourier

   \rho(\boldsymbol r)=\sum_{\boldsymbol g}\rho_{\boldsymbol g}\,e^{i\boldsymbol g\cdot\boldsymbol r}

と書ける。:math:`\rho_{\boldsymbol g}` は、平面波 :math:`e^{i\boldsymbol g\cdot\boldsymbol r}` がどれだけ含まれるかを表すフーリエ係数である。
格子ベクトル :math:`\boldsymbol R` だけ平行移動すると、各平面波に :math:`e^{i\boldsymbol g\cdot\boldsymbol R}=1` が掛かるので、和の各項が元に戻り、式\ :eq:`periodic0`\ が成り立つ。

一次元の格子で、格子定数を :math:`a` とした例が\ :numref:`fig-periodic-fourier-components`\ である。第2高調波は基本波の
半分の周期をもつが、どちらも :math:`a` だけ平行移動すると元の値に戻る。
このため、二つの成分と定数項を足した密度も :math:`a` ごとに繰り返す。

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

慣用単位胞の辺 :math:`A_{\rm c}=(\boldsymbol c_1,\boldsymbol c_2,\boldsymbol c_3)` で周期性を表すときには、どの並進で位相因子が1になる必要があるだろうか。
辺から式\ :eq:`bvec`\ と同様に :math:`B_{\rm c}=2\pi A_{\rm c}^{-\top}` を作れば、その列の整数結合は胞の辺に沿う並進の条件を満たす。
ただし、\ :ref:`中心並進<centring-translation>`\ がある格子では、辺の整数結合だけでは表せない並進がある。したがって :math:`B_{\rm c}` の列をそのまま逆格子の基本並進ベクトルにはできない。

中心並進の分率座標に原点を含めた集合を :math:`T` とする。格子ベクトルは式\ :eq:`centred-lattice`\ のとおり
:math:`\boldsymbol R=A_{\rm c}(\boldsymbol n+\boldsymbol\tau)`\ （:math:`\boldsymbol n\in\mathbb Z^3`、:math:`\boldsymbol\tau\in T`）と書ける。
波数を :math:`\boldsymbol g=B_{\rm c}\boldsymbol h_{\rm c}` と書くと、:math:`A_{\rm c}^\top B_{\rm c}=2\pi I` から

.. math::
  \boldsymbol g\cdot\boldsymbol R=2\pi\,\boldsymbol h_{\rm c}^\top(\boldsymbol n+\boldsymbol\tau)

となる。これがすべての :math:`\boldsymbol n` と :math:`\boldsymbol\tau` について :math:`2\pi` の整数倍になるのは、:math:`\boldsymbol h_{\rm c}` が整数で、かつ

.. math::
  \boldsymbol h_{\rm c}^\top\boldsymbol\tau\in\mathbb Z\qquad\text{for all }\boldsymbol\tau\in T
  :label: centred-reciprocal-condition

が成り立つときである。:math:`\boldsymbol h_{\rm c}` が整数でも、この条件を満たさなければ :math:`B_{\rm c}\boldsymbol h_{\rm c}` は逆格子ベクトルではない。

指数を :math:`\boldsymbol h_{\rm c}=(h,k,l)^\top` と書く。体心立方格子（BCC）では :math:`T=\{(0,0,0),(1/2,1/2,1/2)\}` である。
体心並進との内積は :math:`(h+k+l)/2` なので、:math:`h+k+l` が偶数のときに逆格子ベクトルが得られる。

面心立方格子（FCC）では3つの面心並進から :math:`k+l`、:math:`h+l`、:math:`h+k` がすべて偶数という条件が得られる。
したがって :math:`h,k,l` はすべて偶数か、すべて奇数である。例えば :math:`B_{\rm c}(1,0,0)^\top` は条件を満たさず、:math:`B_{\rm c}(2,0,0)^\top` と :math:`B_{\rm c}(1,1,1)^\top` は逆格子ベクトルになる。

条件 :eq:`centred-reciprocal-condition` は、回折で中心並進が許す反射の指数の条件（反射条件）と一致する。中心並進で移り合う原子からの散乱波の位相和から同じ条件を導く過程は、\ :ref:`中心並進による打ち消し<sf-centring-extinction>`\ で示す。

参考文献
--------

* IUCr, `Reflection conditions <https://dictionary.iucr.org/Reflection_conditions>`_.
