.. _likelihood:

------------------------------------
最尤推定と最小二乗法
------------------------------------

線形回帰で観測値と予測値の残差を二乗して足すのはなぜか。独立で分散の等しいガウスノイズを仮定すると、その和を最小にする重みが観測データの尤度を最大にする。

**前提知識**: 線形回帰の\ :ref:`尤度関数<likelihood_function>`、対数と微分。

**学習目標**:

* 対数尤度から最小二乗法を導き、残差からノイズ分散の最尤推定値を求める。

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
最尤推定法と最小二乗法の等価性
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

観測した\ :math:`N`\ 個の出力を列ベクトル\ :math:`\boldsymbol{t}`、各入力での予測値を\ :math:`\boldsymbol{\Phi}\boldsymbol{w}`\ と書く。
分散\ :math:`\sigma_\varepsilon^2`\ の独立なガウスノイズを仮定すると、観測データの\ :ref:`尤度関数<likelihood_function>`\ は式\ :eq:`ml3`\ で与えられる。

.. math::
  p(\boldsymbol{t} | \boldsymbol{X}, \boldsymbol{w})
  =
  \frac{1}{\sqrt{(2\pi)^N(\sigma_\varepsilon^2)^N}}
  \exp{\left(
  -\frac{1}{2\sigma_\varepsilon^2}
  (\boldsymbol{t}-\boldsymbol{\Phi}\boldsymbol{w})^\top (\boldsymbol{t}-\boldsymbol{\Phi}\boldsymbol{w})
  \right)}

最尤推定では、この尤度が最大になる重み\ :math:`\boldsymbol{w}`\ を選ぶ。対数は単調に増加するので、対数をとっても最大になる位置は変わらない。

.. math::
    \ln{p(\boldsymbol{t} | \boldsymbol{X}, \boldsymbol{w})}
    =
    - \frac{N\ln2\pi}{2} - \frac{N\ln\sigma_\varepsilon^2}{2}
    - \frac{1}{2\sigma_\varepsilon^2} \sum_{n=1}^N (t_n - y(\boldsymbol{x_n},\boldsymbol{w}) )^2 .
    :label: ml4

ノイズ分散を固定すると、式\ :eq:`ml4`\ の最初の二項は定数である。残差二乗和の係数は負なので、対数尤度を最大にするには、次の損失関数を重みについて最小にすればよい。

.. math::
    L(\boldsymbol{w}) = \frac{1}{2} \sum_{n=1}^N (t_n - y(\boldsymbol{x_n},\boldsymbol{w}) )^2 .
  :label: lsq

このモデルでは最尤推定と最小二乗法が同じ重みを与える。

.. _hyp_opt:

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ノイズ分散の最尤推定
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

ノイズ分散\ :math:`\sigma_\varepsilon^2`\ は、観測値の散らばりを定めるハイパーパラメータである。
今度は重みを固定し、式\ :eq:`ml4`\ を分散で微分してゼロとおく。

.. math::
    - \frac{N}{2\sigma_\varepsilon^2}
    + \frac{1}{\left(\sigma_\varepsilon^2\right)^2} L(\boldsymbol{w})
    = 0

.. math::
    \therefore
    \sigma_\varepsilon^2
    =
    \frac{2 L(\boldsymbol{w})}{N}
    :label: ml5

残差二乗和が正のとき、最小二乗法で求めた重みを式\ :eq:`ml5`\ に入れると、ノイズ分散の最尤推定値は残差二乗和をデータ数\ :math:`N`\ で割った値になる。

