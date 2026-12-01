.. _problem_gp:

------------------------------------
線形回帰の問題設定
------------------------------------

観測した入出力から、回帰モデルの重みを決めたい。
モデル出力と観測値のずれをノイズとして表すと、重みの候補ごとに、同じ観測データがどの程度得られやすいかを尤度で比較できる。

**前提知識**: ベクトルの内積、行列とベクトルの積、確率密度。

**学習目標**:

* 線形回帰を行列で表し、独立なガウスノイズの仮定から観測データの尤度を組み立てる。

======================
線形回帰
======================

入力\ :math:`\boldsymbol{x}`\ に対し、あらかじめ選んだ\ :math:`M`\ 個の基底関数の値を列ベクトル\ :math:`\boldsymbol{\phi}(\boldsymbol{x})`\ に並べる。
線形回帰では、それぞれの値に重み\ :math:`w_i`\ を掛けて足し合わせ、モデルの出力とする。
「線形」とは、重み\ :math:`\boldsymbol{w}`\ に対して線形という意味で、基底関数自体が入力に対して線形である必要はない。

.. math::
  y(\boldsymbol{x},\boldsymbol{w})
  =
  \sum_{i=0}^{M-1} w_i \phi_i(\boldsymbol{x})
  =
  \boldsymbol{w}^\top \boldsymbol{\phi}(\boldsymbol{x}) .
  :label: pgp1

入力\ :math:`\boldsymbol{x}`\ での実測値\ :math:`t=y_{\rm true}(\boldsymbol{x})`\ を、以下では\ :math:`t`\ と書く。
モデルの値\ :math:`y(\boldsymbol{x},\boldsymbol{w})`\ で説明しきれないずれをノイズ\ :math:`\varepsilon`\ として、観測値を次のように表す。

.. math::
  t
  =
  y(\boldsymbol{x},\boldsymbol{w}) + \varepsilon .
  :label: pgp2

観測した\ :math:`N`\ 組の入力と出力をデータ集合\ :math:`\boldsymbol{D}`\ とする。

.. math::
  \boldsymbol{D}
  \equiv
  \{(\boldsymbol{x}_1, t_1), \; (\boldsymbol{x}_2, t_2),
  \; \dots \; (\boldsymbol{x}_N, t_N) \} .
  :label: pgp3

同じ観測順に入力をまとめたものを\ :math:`\boldsymbol{X}`、対応する観測値を並べた列ベクトルを\ :math:`\boldsymbol{t}`\ と書く。

.. math::
  \boldsymbol{X} \equiv \{\boldsymbol{x}_1, \boldsymbol{x}_2, \dots, \boldsymbol{x}_N\} ,
  :label: pgp4

.. math::
  \boldsymbol{t} \equiv (t_1, t_2, \dots, t_N)^\top .
  :label: pgp5

各入力でのモデルの値\ :math:`y_n=y(\boldsymbol{x}_n,\boldsymbol{w})`\ を同じ順に並べると、式\ :eq:`pgp1`\ は一つの行列積になる。
計画行列\ :math:`\boldsymbol{\Phi}`\ の各行は一つの入力に、各列は一つの基底関数に対応する。

.. math::
  \boldsymbol{y}
  \equiv
  \begin{pmatrix}
  y_1 \\
  y_2 \\
  \vdots \\
  y_N
  \end{pmatrix}
  =
  \begin{pmatrix}
  \phi_0(\boldsymbol{x}_1) & \phi_1(\boldsymbol{x}_1) & \cdots & \phi_{M-1}(\boldsymbol{x}_1) \\
  \phi_0(\boldsymbol{x}_2) & \phi_1(\boldsymbol{x}_2) & \cdots & \phi_{M-1}(\boldsymbol{x}_2) \\
  \vdots & \cdots & \cdots & \vdots \\
  \phi_0(\boldsymbol{x}_N) & \phi_1(\boldsymbol{x}_N) & \cdots & \phi_{M-1}(\boldsymbol{x}_N) \\
  \end{pmatrix}
  \begin{pmatrix}
  w_0 \\
  w_1 \\
  \vdots \\
  w_{M-1}
  \end{pmatrix}
  \equiv
  \boldsymbol{\Phi}\boldsymbol{w} .
  :label: pgp6


.. _likelihood_function:

==================================
データ分布のモデル：尤度関数
==================================

式\ :eq:`pgp2`\ のノイズ\ :math:`\varepsilon`\ に、平均ゼロ、分散\ :math:`\sigma_\varepsilon^2`\ の\ :ref:`ガウス分布<gaussian_dist>`\ を仮定する。

.. math::
  p(\varepsilon)
  =
  \mathcal{N}(\varepsilon | 0,\sigma_\varepsilon^2)
  =
  \frac{1}{\sqrt{2\pi\sigma_\varepsilon^2}}
  \exp{\left(
  -\frac{\varepsilon^2}{2\sigma_\varepsilon^2}
  \right)}
  :label: ml1

観測値\ :math:`t`\ はこのノイズにモデルの値を足したものなので、入力と重みを固定すると、平均だけが\ :math:`y(\boldsymbol{x},\boldsymbol{w})`\ に移る。

.. math::
  p(t | \boldsymbol{x}, \boldsymbol{w})
  =
  \mathcal{N}(t | y(\boldsymbol{x},\boldsymbol{w}), \sigma_\varepsilon^2)
  =
  \frac{1}{\sqrt{2\pi\sigma_\varepsilon^2}}
  \exp{\left(
  -\frac{\left(
  t - y(\boldsymbol{x},\boldsymbol{w})
  \right)^2}{2\sigma_\varepsilon^2}
  \right)} .
  :label: ml2

式\ :eq:`ml2`\ は、一つの入力に対してどのような観測値が得られるかを表す確率密度である。
同じ式で観測値を固定し、重み\ :math:`\boldsymbol{w}`\ を動かしたときの関数を尤度関数と呼ぶ。
これを使ってデータへの重みの当てはまりを評価する。

すべての観測でノイズ分散が等しく、入力と重みを固定したときに各観測が互いに独立なら、全観測値の同時確率密度は個々の確率密度の積になる。
式\ :eq:`pgp6`\ のベクトル表記を使うと、この積は次の多変量ガウス分布となる。

.. math::
  p(\boldsymbol{t} | \boldsymbol{X}, \boldsymbol{w})
  =
  \prod_{n=1}^N \mathcal{N}(t_n | y(\boldsymbol{x_n},\boldsymbol{w}), \sigma_\varepsilon^2)
  &=
  \frac{1}{\sqrt{(2\pi)^N(\sigma_\varepsilon^2)^N}}
  \exp{\left(
  -\frac{1}{2\sigma_\varepsilon^2}
  (\boldsymbol{t}-\boldsymbol{y})^\top (\boldsymbol{t}-\boldsymbol{y})
  \right)} \\
  &=
  \frac{1}{\sqrt{(2\pi)^N(\sigma_\varepsilon^2)^N}}
  \exp{\left(
  -\frac{1}{2\sigma_\varepsilon^2}
  (\boldsymbol{t}-\boldsymbol{\Phi}\boldsymbol{w})^\top (\boldsymbol{t}-\boldsymbol{\Phi}\boldsymbol{w})
  \right)} .
  :label: ml3

式\ :eq:`ml3`\ の指数に現れる内積は、観測値とモデルの値の残差二乗和である。以降はこの式を重みの尤度関数として用いる。
