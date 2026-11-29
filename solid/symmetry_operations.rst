.. _crystal-symmetry-operations:

結晶の対称操作
==============

結晶に回転や並進を施したとき、同じ種類の原子が同じ位置を占める配置に戻れば、
その変換は結晶の対称操作である。ここでは\ :ref:`格子行列<lattice-translations>` :math:`A`
と\ :ref:`分率座標<coordinates>`\ を使い、対称操作で原子がどこへ移るかを求める。

**前提知識**: :ref:`格子行列<lattice-translations>` :math:`A`、:ref:`分率座標<coordinates>`、:ref:`計量行列<lattice-metric>`、直交行列。

**学習目標**:

* 回転・鏡映・反転・並進を :math:`\{Q\mid\boldsymbol t\}` で表し、操作の合成と逆操作を求める。
* Cartesian座標の操作を分率座標の操作に書き直し、格子を保つ操作の線形部分が整数行列になることを示す。
* 分率座標で原子を移し、周期像まで含めて配置が重なるかで対称操作かどうかを判定する。

回転・鏡映・反転・並進
----------------------

.. _symmetry-operation-parts:

Cartesian座標では位置 :math:`\boldsymbol r` への操作を
直交行列 :math:`Q` と並進ベクトル :math:`\boldsymbol t` の組で表す。

.. math::
   :label: crystal-symmetry-affine

   g=\{Q\mid\boldsymbol t\},\qquad
   g\boldsymbol r=Q\boldsymbol r+\boldsymbol t

:math:`Q` は2点を結ぶベクトルの長さを保ち（:math:`Q^{\mathsf T}Q=I`）、並進は2点を同じだけ移す。
したがって、操作 :math:`g` の前後で2点間の距離は変わらない。
原点を通る :math:`z` 軸のまわりの90度回転は :math:`(x,y,z)\mapsto(-y,x,z)`、
:math:`xy` 面での鏡映は :math:`(x,y,z)\mapsto(x,y,-z)` である。
原点を中心とする反転は :math:`Q=-I`、純粋な並進は :math:`Q=I` に対応する。
:numref:`fig-crystal-symmetry-operations`\ の中央の鏡映では :math:`z` だけが符号を変え、
右の反転では3成分すべてが符号を変える。

.. figure:: images/crystal_symmetry_operations.svg
   :name: fig-crystal-symmetry-operations
   :alt: 左の90度回転ではzが変わらず、中央の鏡映ではzだけ符号が変わる。右の原点での反転ではx、y、zの符号がすべて変わり、xz面では右上から左下へ移る。
   :width: 100%
   :align: center

   白抜きの丸が変換前、塗りつぶした丸が変換後の点。左は :math:`z` 軸回りの90度回転を
   :math:`xy` 面に投影した図。中央と右は :math:`xz` 面への投影で、中央の水平の破線は
   鏡映面との交線である。右の反転では :math:`z` の符号も変わる。

同じ線形部分でも、回転軸や反転中心の位置によって並進部分が変わる。
例えば :math:`\boldsymbol c` を中心とする反転では、中心からの変位
:math:`\boldsymbol r-\boldsymbol c` の符号が変わる。移った先は
:math:`\boldsymbol c-(\boldsymbol r-\boldsymbol c)=2\boldsymbol c-\boldsymbol r`
なので、:math:`Q=-I`、:math:`\boldsymbol t=2\boldsymbol c` である。

操作の合成と逆操作
------------------

:math:`g_2` のあとに :math:`g_1` を施すと、位置は
:math:`Q_1(Q_2\boldsymbol r+\boldsymbol t_2)+\boldsymbol t_1` に移る。
後から行う線形変換 :math:`Q_1` は、先に行った並進 :math:`\boldsymbol t_2` にも作用する。
逆操作では、移った先の位置から :math:`\boldsymbol t` を引き、次に :math:`Q^{-1}` を作用させる。
合成と逆操作を式\ :eq:`crystal-symmetry-affine`\ と同じ表記で書くと、

.. math::
   :label: crystal-symmetry-composition

   g_1g_2=\{Q_1Q_2\mid Q_1\boldsymbol t_2+\boldsymbol t_1\},\qquad
   g^{-1}=\{Q^{-1}\mid -Q^{-1}\boldsymbol t\}

となる。
結晶を保つ操作を合成しても結晶は保たれ、どの操作にも逆操作がある。
これらの操作全体が結晶の\ :ref:`空間群<crystal-space-group>`\ をなす。

分率座標での対称操作
--------------------

格子行列 :math:`A` に対し、操作の前後の位置を分率座標でそれぞれ :math:`\boldsymbol s`、:math:`\boldsymbol s'` と書く。
式\ :eq:`crystal-symmetry-affine`\ は :math:`A\boldsymbol s'=QA\boldsymbol s+\boldsymbol t` となる。
両辺に左から :math:`A^{-1}` を掛けると、

.. math::
   :label: crystal-symmetry-fractional

   \boldsymbol s'=W\boldsymbol s+\boldsymbol u,\qquad
   W=A^{-1}QA,\qquad
   \boldsymbol u=A^{-1}\boldsymbol t

を得る。:math:`W` は線形部分、:math:`\boldsymbol u` は並進部分を分率座標で表したものである。

格子を保つ操作は、基本並進ベクトルを同じ格子のベクトルに移す。
:math:`A` の列に基本並進ベクトルを選ぶと、:math:`W` の各列は、移った先のベクトルをこの基底で表した整数の係数になる。
逆操作の行列 :math:`W^{-1}` も整数行列なので、:math:`\det W=\pm1` である。
また、距離を保つので、\ :ref:`計量行列<lattice-metric>` :math:`G=A^{\mathsf T}A` に対して
:math:`W^{\mathsf T}GW=G` が成り立つ。

これらの条件で線形部分の候補を絞れる。結晶の対称操作かどうかは、並進部分も含めた
式\ :eq:`crystal-symmetry-fractional`\ で全原子を移したとき、元素ごとの配置が周期像まで含めて重なるかで決まる。

例えば立方慣用単位胞の分率座標で、:math:`z` 軸まわりの90度回転を
:math:`(1/4,1/2,0)` に施すと :math:`(-1/2,1/4,0)` になる。第1成分に整数の1を足せば
:math:`(1/2,1/4,0)` となる。この位置に同じ元素の原子があり、他の原子も同様に対応する
とき、その回転は原子配置の対称操作である。

参考文献
--------

* IUCr, `Definition of symmetry elements in space groups and point groups <https://www.iucr.org/who-we-are/commissions/commission-on-crystallographic-nomenclature/published-reports/symel>`_.
* IUCr, `The structure of space groups <https://it.iucr.org/Ac/ch1o3v0001/sec1o3o3/>`_.
