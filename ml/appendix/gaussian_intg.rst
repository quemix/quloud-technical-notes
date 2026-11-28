.. _gaussian_intg:

------------------------------------
ガウス積分
------------------------------------

ガウス分布の規格化には、指数関数を全空間で積分した値が必要になる。指数に現れる二次形式の行列が積分値にどう効くかを、一次元の公式からたどる。

**前提知識**: 変数変換とヤコビアン、正定値対称行列のコレスキー分解。

**学習目標**:

* 一次元の積分の積から多次元の公式を得て、変数変換で行列式の因子が現れる理由を説明する。

係数\ :math:`\alpha>0`\ のとき、一次元のガウス積分は次の値に収束する。

.. math::
  \int_{-\infty}^{\infty} dx
  \exp{\left(
  -\alpha x^2
  \right)}
  =
  \sqrt{
  \frac{\pi}{\alpha}
  }
  :label: gi1

実数の\ :math:`N`\ 次元ベクトル\ :math:`\boldsymbol{x}`\ では、\ :math:`\boldsymbol{x}^\top\boldsymbol{x}`\ は各成分の二乗和である。
指数関数が成分ごとの積に分かれるので、全空間での積分は式\ :eq:`gi1`\ を\ :math:`N`\ 個掛けた値になる。

.. math::
  \int d\boldsymbol{x}
  \exp{\left(
  -\alpha \boldsymbol{x}^\top \boldsymbol{x}
  \right)}
  =
  \sqrt{\left(
  \frac{\pi}{\alpha}
  \right)^N}
  :label: gi2

多次元ガウス分布の規格化では、指数に正定値対称行列\ :math:`\boldsymbol{K}`\ を含む二次形式が現れる。この場合の積分は次の形になる。

.. math::
  \int d\boldsymbol{x}
  \exp{\left(
  -\alpha \boldsymbol{x}^\top \boldsymbol{K} \boldsymbol{x}
  \right)}
  =
  \sqrt{\left|\boldsymbol{K}^{-1}\right|}
  \sqrt{\left(
  \frac{\pi}{\alpha}
  \right)^N}
  :label: gi3

この行列式の因子は変数変換から生じる。
\ :math:`\boldsymbol{K}=\boldsymbol{L}\boldsymbol{L}^\top`\ とコレスキー分解し、\ :math:`\boldsymbol{u}=\boldsymbol{L}^\top\boldsymbol{x}`\ と置くと、指数の二次形式は\ :math:`\boldsymbol{u}^\top\boldsymbol{u}`\ となる。
積分要素は\ :math:`d\boldsymbol{x}=|\det\boldsymbol{L}|^{-1}d\boldsymbol{u}`\ に変わる。
\ :math:`\det\boldsymbol{K}=(\det\boldsymbol{L})^2`\ なので、式\ :eq:`gi2`\ に掛かる因子は\ :math:`1/\sqrt{\det\boldsymbol{K}}=\sqrt{|\boldsymbol{K}^{-1}|}`\ である。

