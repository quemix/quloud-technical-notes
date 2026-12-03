.. _matrix_formula:

------------------------------------
行列および行列式の公式
------------------------------------

ガウス分布の共分散や規格化係数は、行列をブロックに分けると計算できる。最小二乗法では、長方形の計画行列にも使える一般化逆行列が解を与える。

**前提知識**: 行列の積、転置、逆行列、行列式と階数。

**学習目標**:

* 正則なブロックに応じて逆行列・行列式の公式を使い、列が線形独立な場合の最小二乗解を一般化逆行列で表す。

.. _matform1:

==========================================
行列の和の逆行列を含む恒等式
==========================================

同じ大きさの正方行列\ :math:`\boldsymbol{A},\boldsymbol{B}`\ について、その和が正則だとする。
単位行列\ :math:`\boldsymbol{I}`\ を「和の逆行列と和の積」と書けば、左から共通因子をくくれる。

.. math::
  \boldsymbol{I} - \left( \boldsymbol{A} + \boldsymbol{B} \right)^{-1} \boldsymbol{A}
  =  \left( \boldsymbol{A} + \boldsymbol{B} \right)^{-1}
  \left( \boldsymbol{A} + \boldsymbol{B} - \boldsymbol{A} \right)
  = \left( \boldsymbol{A} + \boldsymbol{B} \right)^{-1} \boldsymbol{B}
  :label: mat1


.. _matform_block:

==============================
ブロック行列の逆行列
==============================

右下の正方ブロック\ :math:`\boldsymbol{D}`\ が正則なら、\ :math:`\boldsymbol{D}`\ を使って消去でき、左上に\ :math:`\boldsymbol{D}`\ に関するシューア補行列\ :math:`\boldsymbol{A}-\boldsymbol{B}\boldsymbol{D}^{-1}\boldsymbol{C}`\ が残る。
この補行列も正則なら、ブロック行列全体の逆行列が求まる。
シューア補行列の逆行列を\ :math:`\boldsymbol{M}`\ と書く [#mf1]_\ 。

.. math::
    \begin{pmatrix}
    \boldsymbol{A} & \boldsymbol{B} \\
    \boldsymbol{C} & \boldsymbol{D} \\
    \end{pmatrix}^{-1}
    =
    \begin{pmatrix}
    \boldsymbol{M} & -\boldsymbol{MBD}^{-1} \\
    \boldsymbol{-D}^{-1}\boldsymbol{CM} & \boldsymbol{D}^{-1}+\boldsymbol{D}^{-1}\boldsymbol{CMBD}^{-1} \\
    \end{pmatrix}

.. math::
    \boldsymbol{M}
    =
    \left( \boldsymbol{A} - \boldsymbol{BD}^{-1}\boldsymbol{C}
    \right)^{-1}

ガウス分布の計算では、次の形の行列\ :math:`\boldsymbol{R}`\ が現れる。
右下の\ :math:`\boldsymbol{L}`\ を使って消去すると、左上の\ :math:`\boldsymbol{A}^\top\boldsymbol{L}\boldsymbol{A}`\ が打ち消され、\ :math:`\boldsymbol{\Lambda}`\ が残る。
このため逆行列の左上は\ :math:`\boldsymbol{\Lambda}^{-1}`\ となる。

.. math::
    \boldsymbol{R}
    =
    \begin{pmatrix}
    \boldsymbol{\Lambda} + \boldsymbol{A}^\top \boldsymbol{LA} &
    -\boldsymbol{A}^\top\boldsymbol{L} \\
    \boldsymbol{-LA} &
    \boldsymbol{L}
    \end{pmatrix}

.. math::
    \boldsymbol{R}^{-1}
    =
    \begin{pmatrix}
    \boldsymbol{\Lambda}^{-1} &
    \boldsymbol{\Lambda}^{-1} \boldsymbol{A}^\top \\
    \boldsymbol{A}\boldsymbol{\Lambda}^{-1} &
    \boldsymbol{L}^{-1} + \boldsymbol{A} \boldsymbol{\Lambda}^{-1}\boldsymbol{A}^\top \\
    \end{pmatrix}

.. [#mf1] C\. M\. ビショップ, パターン認識と機械学習, 丸善出版 2012.


.. _matform_blockdet:

==============================
ブロック行列の行列式
==============================

対角ブロック\ :math:`\boldsymbol{A},\boldsymbol{D}`\ を正方行列とする。
左上の\ :math:`\boldsymbol{A}`\ が正則なら、全体の行列式は、\ :math:`\boldsymbol{A}`\ の行列式と消去後の右下ブロックの行列式との積に分かれる。

.. math::
    \begin{vmatrix}
    \boldsymbol{A} & \boldsymbol{B} \\
    \boldsymbol{C} & \boldsymbol{D} \\
    \end{vmatrix}
    =
    \begin{vmatrix}
    \boldsymbol{A}
    \end{vmatrix}
    \begin{vmatrix}
    \boldsymbol{D-CA^{-1}B}
    \end{vmatrix}

右下の\ :math:`\boldsymbol{D}`\ が正則なら、今度は\ :math:`\boldsymbol{D}`\ と消去後の左上ブロックの行列式の積になる。

.. math::
    \begin{vmatrix}
    \boldsymbol{A} & \boldsymbol{B} \\
    \boldsymbol{C} & \boldsymbol{D} \\
    \end{vmatrix}
    =
    \begin{vmatrix}
    \boldsymbol{D}
    \end{vmatrix}
    \begin{vmatrix}
    \boldsymbol{A-BD^{-1}C}
    \end{vmatrix}

ガウス分布を周辺化するときに現れる行列の行列式も、左上のブロックを使う方法と右下のブロックを使う方法の二通りで分解できる。
ノイズの精度を\ :math:`\beta`、\ :math:`N`\ 行の計画行列を\ :math:`\boldsymbol{\Phi}`\ とし、更新前後の重みの共分散行列を\ :math:`\boldsymbol{S}_0,\boldsymbol{S}_1`\ と書く。

.. math::
    \begin{vmatrix}
    \boldsymbol{S}^{-1}_{1} & -\beta\boldsymbol{\Phi}^\top \\
    -\beta\boldsymbol{\Phi} & \beta\boldsymbol{I} \\
    \end{vmatrix}
    &=
    \begin{vmatrix}
    \boldsymbol{S}^{-1}_{1}
    \end{vmatrix}
    \begin{vmatrix}
    \beta\boldsymbol{I} - \beta^2\boldsymbol{\Phi} \boldsymbol{S}_{1} \boldsymbol{\Phi}^\top
    \end{vmatrix}\\
    &=
    \begin{vmatrix}
    \beta\boldsymbol{I}
    \end{vmatrix}
    \begin{vmatrix}
    \boldsymbol{S}^{-1}_0 + \beta\boldsymbol{\Phi}^\top\boldsymbol{\Phi}
    - \beta\boldsymbol{\Phi}^\top \beta^{-1} \beta\boldsymbol{\Phi}
    \end{vmatrix}
    =
    \beta^N 
    \begin{vmatrix}
    \boldsymbol{S}^{-1}_0
    \end{vmatrix}

右下ブロックを使って消去するとき、更新で加わった項が次の関係によって打ち消される。

.. math::
    \boldsymbol{S}^{-1}_{1}
    =
    \boldsymbol{S}^{-1}_0 + \beta\boldsymbol{\Phi}^\top\boldsymbol{\Phi}

したがって、行列式には右下ブロックからノイズ精度の\ :math:`N`\ 乗、左上から更新前の精度行列の行列式が残る。


.. _matform_penrose:

==============================
一般化逆行列
==============================

:math:`m \times n` 行列 :math:`\boldsymbol{A}` に対して、次の4つの条件をすべて満たす :math:`n \times m` 行列
:math:`\boldsymbol{A}^{+}` はただ1つ存在する。これをムーア・ペンローズの一般化逆行列（擬似逆行列）と呼ぶ。

.. math::
    &\boldsymbol{A}\boldsymbol{A}^{+}\boldsymbol{A} = \boldsymbol{A} , \qquad
    \boldsymbol{A}^{+}\boldsymbol{A}\boldsymbol{A}^{+} = \boldsymbol{A}^{+} , \\
    &\left( \boldsymbol{A}\boldsymbol{A}^{+} \right)^\top = \boldsymbol{A}\boldsymbol{A}^{+} , \qquad
    \left( \boldsymbol{A}^{+}\boldsymbol{A} \right)^\top = \boldsymbol{A}^{+}\boldsymbol{A}
    :label: mat_penrose

:math:`\boldsymbol{A}` が正方で正則なら :math:`\boldsymbol{A}^{+} = \boldsymbol{A}^{-1}` である。
:math:`\boldsymbol{A}` の列が線形独立（:math:`\mathrm{rank}\,\boldsymbol{A} = n`）なら
:math:`\boldsymbol{A}^\top\boldsymbol{A}`\ は正則であり、次の式で一般化逆行列を表せる。

.. math::
    \boldsymbol{A}^{+}
    =
    \left( \boldsymbol{A}^\top\boldsymbol{A} \right)^{-1} \boldsymbol{A}^\top
    :label: mat_pinv

この式では\ :math:`\boldsymbol{A}^{+}\boldsymbol{A} = \boldsymbol{I}` であることと、
:math:`\boldsymbol{A}\boldsymbol{A}^{+} = \boldsymbol{A}\left( \boldsymbol{A}^\top\boldsymbol{A} \right)^{-1}\boldsymbol{A}^\top` が対称であることから、
式\ :eq:`mat_penrose`\ の4条件が従う（たとえば :math:`\boldsymbol{A}\boldsymbol{A}^{+}\boldsymbol{A} = \boldsymbol{A}\boldsymbol{I} = \boldsymbol{A}`）。

最小二乗法では、一般化逆行列によって残差二乗和を最小にする重みが求まる。
\ :secref:`最尤推定と最小二乗法<likelihood>`\ で用いた損失\ :math:`L(\boldsymbol{w})=\frac12(\boldsymbol{t}-\boldsymbol{\Phi}\boldsymbol{w})^\top(\boldsymbol{t}-\boldsymbol{\Phi}\boldsymbol{w})`\ を重みで微分し、ゼロとおくと次の正規方程式を得る。

.. math::
    \boldsymbol{\Phi}^\top\boldsymbol{\Phi}\boldsymbol{w} = \boldsymbol{\Phi}^\top\boldsymbol{t}

計画行列の列が線形独立なら、グラム行列\ :math:`\boldsymbol{\Phi}^\top\boldsymbol{\Phi}`\ は正則である。
この場合、式\ :eq:`mat_pinv`\ を使うと、最小二乗解は次の形になる。

.. math::
    \boldsymbol{w}
    =
    \left( \boldsymbol{\Phi}^\top\boldsymbol{\Phi} \right)^{-1} \boldsymbol{\Phi}^\top \boldsymbol{t}
    =
    \boldsymbol{\Phi}^{+} \boldsymbol{t}

さらに計画行列が正方で正則なら、一般化逆行列は通常の逆行列となる。
観測値を厳密に再現するこの解は、\ :secref:`ガウス過程回帰<gaussian_process>`\ の式\ :eq:`gp2`\ で関数値から重みを求めた形に一致する。
