.. _map:

---------------------------------------------
MAP推定と正則化最小二乗法
---------------------------------------------

観測データだけでは複数の重みが同程度によく当てはまることがある。MAP推定では、重みの事前密度と観測データの尤度を掛け合わせ、事後の確率密度が最大となる重みを選ぶ。

**前提知識**: :ref:`likelihood`、条件付き確率とベイズの定理。

**学習目標**:

* 平均ゼロの等方的なガウス事前分布からリッジ回帰の正則化項を導き、その係数を二つの分散で表す。

MAPは *maximum a posteriori* （最大事後確率）の略である。
重みに関する事前知識を確率分布で表すと、観測データの尤度から\ :ref:`ベイズの定理<bayes_theorem>`\ によって事後分布が求まる。

重み\ :math:`\boldsymbol{w}`\ が\ :math:`M`\ 成分の線形回帰モデル（式\ :eq:`pgp1`）を考える。

.. math::
  y(\boldsymbol{x},\boldsymbol{w})
  =
  \boldsymbol{w}^\top \boldsymbol{\phi}(\boldsymbol{x})


ここでは、重みベクトルの長さが大きいほど、事前の確率密度が低いと仮定する。
この仮定を、平均がゼロで、各成分の分散が\ :math:`\sigma_\boldsymbol{w}^2`\ と等しく、成分間の相関がない等方的な\ :ref:`ガウス分布<gaussian_dist>`\ で表す [#map1]_\ 。

.. math::
    p(\boldsymbol{w})
    =
    \mathcal{N}(\boldsymbol{w} | \boldsymbol{0}, \sigma_\boldsymbol{w}^2\boldsymbol{I})
    =
    \frac{1}{\sqrt{(2\pi)^M(\sigma_\boldsymbol{w}^2)^M}}
    \exp{\left(-\frac{\boldsymbol{w}^\top\boldsymbol{w}}{2\sigma_\boldsymbol{w}^2}\right)} .
    :label: map1

一方、入力\ :math:`\boldsymbol{X}`\ と重みを与えたときの観測値\ :math:`\boldsymbol{t}`\ の密度には、式\ :eq:`ml3`\ の\ :ref:`尤度関数<likelihood_function>`\ を用いる。

.. math::
  p(\boldsymbol{t} | \boldsymbol{X}, \boldsymbol{w})
  =
  \frac{1}{\sqrt{(2\pi)^N(\sigma_\varepsilon^2)^N}}
  \exp{\left(
  -\frac{1}{2\sigma_\varepsilon^2}
  (\boldsymbol{t}-\boldsymbol{\Phi}\boldsymbol{w})^\top (\boldsymbol{t}-\boldsymbol{\Phi}\boldsymbol{w})
  \right)}


尤度と事前密度の積を重みについて積分し、その値を規格化定数\ :math:`C`\ とする。
積をこの定数で割ると、全体で積分した値が1になり、観測後の重みの事後密度が得られる。

.. math::
    p(\boldsymbol{w} | \boldsymbol{X}, \boldsymbol{t})
    = \frac{
    p(\boldsymbol{t} | \boldsymbol{X}, \boldsymbol{w})
    p(\boldsymbol{w})
    }{C} ,
    :label: map2

.. math::
  C
  =
  p(\boldsymbol{t} | \boldsymbol{X})
  =
  \int p(\boldsymbol{t} | \boldsymbol{X}, \boldsymbol{w})
  p(\boldsymbol{w})d\boldsymbol{w} .
  :label: map3

式\ :eq:`map2`\ の対数をとると、尤度に由来する残差二乗和と、事前分布に由来する重みの二乗和が別々の項に現れる。

.. math::
    \ln{p(\boldsymbol{w} | \boldsymbol{X}, \boldsymbol{t})}
    =
    - \frac{1}{2\sigma_\varepsilon^2} \sum_{n=1}^N (t_n - y(\boldsymbol{x_n},\boldsymbol{w}) )^2
    - \frac{1}{2\sigma_\boldsymbol{w}^2} \boldsymbol{w}^\top\boldsymbol{w}
    - \frac{(N+M)\ln2\pi}{2}
    - \frac{N\ln\sigma_\varepsilon^2}{2}
    - \frac{M\ln\sigma_\boldsymbol{w}^2}{2}
    - \ln{C} .
    :label: map4

二つの分散を固定すれば、規格化定数\ :math:`C`\ も重みに依存しない。式\ :eq:`map4`\ を最大にする重みは、重みを含む二項の符号を反転した次の関数を最小にする。

.. math::
    L(\boldsymbol{w})
    =
    \frac{1}{\sigma_\varepsilon^2}
    \left(
    \frac{1}{2} \sum_{n=1}^N (t_n - y(\boldsymbol{x}_n,\boldsymbol{w}) )^2
    + \frac{\lambda}{2} \boldsymbol{w}^\top\boldsymbol{w}
    \right),
    \qquad
    \lambda
    =
    \frac{\sigma_\varepsilon^2}{\sigma_\boldsymbol{w}^2} .
    :label: map5

これは、重みの二乗和を罰則とする二次正則化を最小二乗法に加えたもので、リッジ回帰と呼ばれる。
ノイズ分散が同じなら、事前分布の分散が小さいほど\ :math:`\lambda`\ が大きくなり、大きな重みに対する罰則が強くなる。

分散もデータから推定する場合には、\ :ref:`hyp_opt`\ のように分散を変数として扱う。式\ :eq:`map4`\ で重みについては定数だった項も、分散には依存する。

.. [#map1] 事前分布の規格化係数に現れる\ :math:`M`\ は重みの個数、尤度に現れる\ :math:`N`\ は観測データの個数である。
