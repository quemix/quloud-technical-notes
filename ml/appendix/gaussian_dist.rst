.. _gaussian_dist:

------------------------------------
ガウス分布の確率密度
------------------------------------

ガウス分布では、平均が分布の中心を、分散がその広がりを表す。複数の変数を同時に扱うときは、各変数の分散と変数間の共分散を一つの行列にまとめる。

**前提知識**: 確率密度、ベクトル、逆行列と行列式。

**学習目標**:

* 一次元と多次元のガウス分布の密度式から、平均、分散または共分散行列、規格化係数を読み取る。

一次元では、変数\ :math:`x`\ の平均を\ :math:`\mu`、分散を\ :math:`\sigma^2>0`\ と書く。
次式は各点での確率密度であり、全実数上での積分が1になる。

.. math::
  \mathcal{N}(x|\mu, \sigma^2)
  = \frac{1}{\sqrt{2\pi\sigma^2}}
  \exp{\left( -\frac{(x-\mu)^2}{2\sigma^2} \right)}
  :label: gd1

実数成分をもつ\ :math:`N`\ 次元の確率列ベクトル\ :math:`\boldsymbol{x}`\ では、平均も同じ次元のベクトル\ :math:`\boldsymbol{\mu}`\ になる。
共分散行列\ :math:`\boldsymbol{\Sigma}`\ の対角成分は各変数の分散、非対角成分は異なる変数どうしの共分散を表す。
次式は共分散行列が正定値の場合の同時確率密度である。

.. math::
  \mathcal{N}(\boldsymbol{x}|\boldsymbol{\mu}, \boldsymbol{\Sigma})
  =
  \frac{1}{\sqrt{(2\pi)^N\left|\boldsymbol{\Sigma}\right|}}
  \exp{\left(
  -\frac{1}{2}(\boldsymbol{x}-\boldsymbol{\mu})^\top
  \boldsymbol{\Sigma}^{-1}
  (\boldsymbol{x}-\boldsymbol{\mu})
  \right)}
  :label: gd2

指数の二次形式には、平均からのずれと、共分散行列の逆行列\ :math:`\boldsymbol{\Sigma}^{-1}`\ が現れる。
手前の規格化係数に含まれる\ :math:`|\boldsymbol{\Sigma}|`\ は共分散行列の行列式である。
この係数で、全空間での密度の積分を1にそろえる。
\ :math:`N=1`\ とすれば、行列の唯一の成分は\ :math:`\sigma^2`\ となり、式\ :eq:`gd1`\ に一致する。

