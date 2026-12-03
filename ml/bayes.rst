.. _bayes:

------------------------------------
ベイズ推定
------------------------------------

線形回帰の重みには、データを観測した後も不確かさが残る。
重みを一つの推定値に絞らず、事後分布として持っておくと、追加のデータで推定を更新できる。
また、新しい入力に対する観測値を、単一の値ではなく確率分布として予測できる。

**前提知識**: :ref:`map`、多変量ガウス分布、平方完成と行列の積。

**学習目標**:

* 重みの事後分布を求め、逐次学習とバッチ学習の等価性を示し、新しい出力の予測平均と共分散を読み取る。

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
パラメータの事後分布
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

線形回帰の\ :math:`M`\ 個の重み\ :math:`\boldsymbol{w}`\ に、平均\ :math:`\boldsymbol{m}_0`、共分散行列\ :math:`\boldsymbol{S}_0`\ の\ :ref:`ガウス事前分布<gaussian_dist>`\ を置く。

.. math::
    p(\boldsymbol{w})
    =
    \mathcal{N}(\boldsymbol{w} | \boldsymbol{m}_0, \boldsymbol{S}_0)
    =
    \frac{1}{\sqrt{(2\pi)^M\left|\boldsymbol{S}_0\right|}}
    \exp{\left(
    -\frac{1}{2}
    (\boldsymbol{w}-\boldsymbol{m}_0)^\top
    \boldsymbol{S}_0^{-1}
    (\boldsymbol{w}-\boldsymbol{m}_0)
    \right)} .
    :label: bayes1

入力\ :math:`\boldsymbol{X}`\ と重みを固定すると、各観測値の平均を並べたベクトルは計画行列\ :math:`\boldsymbol{\Phi}`\ と重みの積で与えられる。
ノイズはすべての観測点で独立とし、分散\ :math:`\sigma_\varepsilon^2`\ を共通にとる。
このときの\ :ref:`尤度関数<likelihood_function>`\ は式\ :eq:`ml3`\ である。

.. math::
  p(\boldsymbol{t} | \boldsymbol{X}, \boldsymbol{w})
  =
  \frac{1}{\sqrt{(2\pi)^N(\sigma_\varepsilon^2)^N}}
  \exp{\left(
  -\frac{1}{2\sigma_\varepsilon^2}
  (\boldsymbol{t}-\boldsymbol{\Phi}\boldsymbol{w})^\top
  (\boldsymbol{t}-\boldsymbol{\Phi}\boldsymbol{w})
  \right)}

ベイズの定理によれば、観測後の重みの事後密度は、尤度と事前密度の積に比例する。
分母はその積を重みの全範囲で積分した値であり、事後密度を積分すると1になるように規格化する。

.. math::
    p(\boldsymbol{w} | \boldsymbol{X}, \boldsymbol{t})
    = \frac{
    p(\boldsymbol{t} | \boldsymbol{X}, \boldsymbol{w})
    p(\boldsymbol{w})
    }{p(\boldsymbol{t} | \boldsymbol{X})} ,
    :label: bayes2

.. math::
    p(\boldsymbol{t} | \boldsymbol{X})
    =
    \int p(\boldsymbol{t} | \boldsymbol{X}, \boldsymbol{w})
    p(\boldsymbol{w})d\boldsymbol{w} .
    :label: bayes3

ノイズ分散の逆数（精度）を\ :math:`\beta=\sigma_\varepsilon^{-2}`\ と書く。
式\ :eq:`bayes2`\ の分子に尤度と事前密度を代入すると、指数にはどちらからも重みの二次式が現れる。


.. math::
    p(\boldsymbol{t} | \boldsymbol{X}, \boldsymbol{w})
    p(\boldsymbol{w})
    =
    \frac{1}{
    \sqrt{(2\pi)^{N+M}(\beta^{-1})^N\left|\boldsymbol{S}_0\right|}
    }
    \exp{\left(
    -\frac{\beta}{2}
    \left( \boldsymbol{t} - \boldsymbol{\Phi}\boldsymbol{w} \right)^\top
    \left( \boldsymbol{t} - \boldsymbol{\Phi}\boldsymbol{w} \right)
    -\frac{1}{2}
    \left( \boldsymbol{w} - \boldsymbol{m}_0 \right)^\top
    \boldsymbol{S}^{-1}_0
    \left( \boldsymbol{w} - \boldsymbol{m}_0 \right)
    \right)} .
    :label: bayes4

二つの二次式を展開すると、重みの二次項には\ :math:`\boldsymbol{S}_0^{-1}+\beta\boldsymbol{\Phi}^\top\boldsymbol{\Phi}`、一次項には\ :math:`\boldsymbol{S}_0^{-1}\boldsymbol{m}_0+\beta\boldsymbol{\Phi}^\top\boldsymbol{t}`\ が現れる。
重みについて平方完成すると、次の形になる。

.. math::
    p(\boldsymbol{t} | \boldsymbol{X}, \boldsymbol{w})
    p(\boldsymbol{w})
    \propto
    \exp{\left(
    -\frac{1}{2}
    (\boldsymbol{w}-\boldsymbol{m}_1)^\top
    \boldsymbol{S}_1^{-1}
    (\boldsymbol{w}-\boldsymbol{m}_1)
    \right)} .
    :label: bayes5

平方完成後の二次項の行列を\ :math:`\boldsymbol{S}_1^{-1}`、二次式の中心を\ :math:`\boldsymbol{m}_1`\ と書くと、各係数から次の二式が得られる。

.. math::
    \boldsymbol{S}_1^{-1}
    \equiv
    \boldsymbol{S}_0^{-1}
    +
    \beta \boldsymbol{\Phi}^\top \boldsymbol{\Phi} ,
    :label: bayes6

.. math::
    \boldsymbol{m}_1
    \equiv
    \boldsymbol{S}_1
    \left(
    \boldsymbol{S}_0^{-1} \boldsymbol{m}_0
    + \beta \boldsymbol{\Phi}^\top \boldsymbol{t}
    \right)
    :label: bayes7

重みに依存しない因子は、分子とその積分である分母に共通なので打ち消し合う。
したがって、式\ :eq:`bayes2`\ は平均\ :math:`\boldsymbol{m}_1`、共分散\ :math:`\boldsymbol{S}_1`\ のガウス分布となる。

.. math::
    p(\boldsymbol{w} | \boldsymbol{X}, \boldsymbol{t})
    =
    \frac{1}{
    \sqrt{(2\pi)^{M} \left|\boldsymbol{S}_1\right|}
    }
    \exp{\left(
    -\frac{1}{2}
    (\boldsymbol{w}-\boldsymbol{m}_1)^\top
    \boldsymbol{S}_1^{-1}
    (\boldsymbol{w}-\boldsymbol{m}_1)
    \right)} .
    :label: bayes8

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
逐次学習
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

追加の観測を得たときには、それまでの重みの事後分布を事前分布として更新できる。
式\ :eq:`pgp3`\ の\ :math:`N`\ 組に続いて、新たに\ :math:`N_2`\ 組のデータを観測したとする。

.. math::
    \boldsymbol{D}_2
    \equiv
    \{(\boldsymbol{x}_{N+1}, t_{N+1}), \; (\boldsymbol{x}_{N+2}, t_{N+2}),
    \; \dots \; (\boldsymbol{x}_{N+N_2}, t_{N+N_2}) \} .
    :label: bayes9

追加分の入力を\ :math:`\boldsymbol{X}_2`、観測値を\ :math:`\boldsymbol{t}_2`\ とする。
計画行列\ :math:`\boldsymbol{\Phi}_2`\ には、式\ :eq:`pgp6`\ と同じ基底関数の値を追加の入力について並べる。

.. math::
  \boldsymbol{\Phi}_2
  \equiv
  \begin{pmatrix}
  \phi_0(\boldsymbol{x}_{N+1}) & \cdots & \phi_{M-1}(\boldsymbol{x}_{N+1}) \\
  \phi_0(\boldsymbol{x}_{N+2}) & \cdots & \phi_{M-1}(\boldsymbol{x}_{N+2}) \\
  \vdots & \cdots & \vdots \\
  \phi_0(\boldsymbol{x}_{N+N_2}) & \cdots & \phi_{M-1}(\boldsymbol{x}_{N+N_2}) \\
  \end{pmatrix} .

追加分の尤度に、それまでの事後密度（式\ :eq:`bayes8`）を掛けて規格化する。

.. math::
    p(\boldsymbol{w} | \boldsymbol{X}_2, \boldsymbol{t}_2, \boldsymbol{X}, \boldsymbol{t})
    = \frac{
    p(\boldsymbol{t}_2 | \boldsymbol{X}_2, \boldsymbol{w})
    p(\boldsymbol{w} | \boldsymbol{X}, \boldsymbol{t})
    }{p(\boldsymbol{t}_2 | \boldsymbol{X}_2, \boldsymbol{X}, \boldsymbol{t})} .
    :label: bayes10

追加分も同じノイズモデルに従うので、平方完成の計算は最初の更新と同じである。
式\ :eq:`bayes6`、\ :eq:`bayes7`\ の事前平均と共分散を更新済みの値に置き換え、追加分のデータを入れる。

.. math::
    \boldsymbol{S}_2^{-1}
    \equiv
    \boldsymbol{S}_1^{-1}
    +
    \beta \boldsymbol{\Phi}_2^\top \boldsymbol{\Phi}_2 ,
    :label: bayes11

.. math::
    \boldsymbol{m}_2
    \equiv
    \boldsymbol{S}_2
    \left(
    \boldsymbol{S}_1^{-1} \boldsymbol{m}_1
    + \beta \boldsymbol{\Phi}_2^\top \boldsymbol{t}_2
    \right) .
    :label: bayes12

式\ :eq:`bayes10`\ の事後分布は、この平均と共分散で次のように書ける。

.. math::
    p(\boldsymbol{w} | \boldsymbol{X}_2, \boldsymbol{t}_2, \boldsymbol{X}, \boldsymbol{t})
    =
    \frac{1}{
    \sqrt{(2\pi)^{M} \left|\boldsymbol{S}_2\right|}
    }
    \exp{\left(
    -\frac{1}{2}
    (\boldsymbol{w}-\boldsymbol{m}_2)^\top
    \boldsymbol{S}_2^{-1}
    (\boldsymbol{w}-\boldsymbol{m}_2)
    \right)} .
    :label: bayes13

更新後の事後分布もガウス分布なので、得られた平均と共分散を次の更新で事前分布の平均と共分散として使える。
新しい観測が加わるたびに、同じ計算を繰り返せる。

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
逐次学習とバッチ学習の等価性
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

同じ\ :math:`N+N_2`\ 組を一度に使うバッチ学習では、最初の事前分布（式\ :eq:`bayes1`）に全データの尤度を掛ける。

.. math::
    p(\boldsymbol{w} | \boldsymbol{X}, \boldsymbol{X}_2, \boldsymbol{t}, \boldsymbol{t}_2)
    = \frac{
    p(\boldsymbol{t}, \boldsymbol{t}_2 | \boldsymbol{X}, \boldsymbol{X}_2, \boldsymbol{w})
    p(\boldsymbol{w})
    }{p(\boldsymbol{t}, \boldsymbol{t}_2 | \boldsymbol{X}, \boldsymbol{X}_2)}
    :label: bayes14

二組のデータの寄与を足すと、バッチ学習で得た精度行列\ :math:`\tilde{\boldsymbol{S}}_1^{-1}`\ と平均\ :math:`\tilde{\boldsymbol{m}}_1`\ を逐次学習の値で表せる。

.. math::
    \tilde{\boldsymbol{S}}_1^{-1}
    \equiv
    \boldsymbol{S}_0^{-1}
    +
    \beta \boldsymbol{\Phi}^\top \boldsymbol{\Phi}
    +
    \beta \boldsymbol{\Phi}_2^\top \boldsymbol{\Phi}_2
    =
    \boldsymbol{S}_1^{-1}
    +
    \beta \boldsymbol{\Phi}_2^\top \boldsymbol{\Phi}_2
    =
    \boldsymbol{S}_2^{-1}
    :label: bayes6b

.. math::
    \tilde{\boldsymbol{m}}_1
    \equiv
    \tilde{\boldsymbol{S}}_1
    \left(
    \boldsymbol{S}_0^{-1} \boldsymbol{m}_0
    + \beta \boldsymbol{\Phi}^\top \boldsymbol{t}
    + \beta \boldsymbol{\Phi}_2^\top \boldsymbol{t}_2
    \right)
    =
    \boldsymbol{S}_2
    \left(
    \boldsymbol{S}_1^{-1} \boldsymbol{m}_1
    + \beta \boldsymbol{\Phi}_2^\top \boldsymbol{t}_2
    \right)
    =
    \boldsymbol{m}_2
    :label: bayes7b

精度行列と平均がともに一致するので、同じモデルとデータなら、逐次学習でもバッチ学習でも同じ事後分布（式\ :eq:`bayes13`）が得られる。
以下では、学習に使った全\ :math:`N`\ 組の入力と出力を\ :math:`\boldsymbol{X}_N,\boldsymbol{t}_N`、その事後分布の平均と共分散を\ :math:`\boldsymbol{m}_N,\boldsymbol{S}_N`\ と書く。

.. math::
    p(\boldsymbol{w} | \boldsymbol{X}_N, \boldsymbol{t}_N)
    =
    \frac{1}{
    \sqrt{(2\pi)^{M} \left|\boldsymbol{S}_N\right|}
    }
    \exp{\left(
    -\frac{1}{2}
    (\boldsymbol{w}-\boldsymbol{m}_N)^\top
    \boldsymbol{S}_N^{-1}
    (\boldsymbol{w}-\boldsymbol{m}_N)
    \right)} .
    :label: bayes15

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
出力データの予測分布
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

学習後の重みの事後分布を使って、新しい\ :math:`N_{\rm new}`\ 個の入力\ :math:`\boldsymbol{X}_{\rm new}`\ に対する観測値\ :math:`\boldsymbol{t}_{\rm new}`\ を予測する。
重みを一つに固定すれば、その重みに対する出力の条件付き密度が得られる。
予測密度は、各重みでの条件付き密度を、その重みの事後密度で重み付けし、重みについて積分したものである。

.. math::
    p(\boldsymbol{t}_{\rm new} | \boldsymbol{X}_{\rm new}, \boldsymbol{X}_N, \boldsymbol{t}_N)
    =
    \int p(\boldsymbol{t}_{\rm new} | \boldsymbol{X}_{\rm new}, \boldsymbol{w})
    p(\boldsymbol{w} |  \boldsymbol{X}_N, \boldsymbol{t}_N) d\boldsymbol{w} .
    :label: bayes16

新しい入力での計画行列を\ :math:`\boldsymbol{\Phi}_{\rm new}`\ とする。
式\ :eq:`bayes16`\ の被積分関数のうち、指数関数の部分は次の形である。

.. math::
    \exp{\left(
    -\frac{\beta}{2}
    \left( \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new}\boldsymbol{w} \right)^\top
    \left( \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new}\boldsymbol{w} \right)
    -\frac{1}{2}
    \left( \boldsymbol{w} - \boldsymbol{m}_N \right)^\top
    \boldsymbol{S}^{-1}_N
    \left( \boldsymbol{w} - \boldsymbol{m}_N \right)
    \right)}

今回は積分後に予測密度そのものが必要なので、規格化係数も求める。まず重みと新しい出力の同時分布を考え、この二つを縦に並べたベクトルについて指数を平方完成する。

.. math::
    -\frac{1}{2}
    \left( \boldsymbol{w}^\top \;\; \boldsymbol{t}_{\rm new}^\top \right)
    \begin{pmatrix}
    \boldsymbol{S}_N^{-1} + \beta\boldsymbol{\Phi}_{\rm new}^\top\boldsymbol{\Phi}_{\rm new} &
    -\beta\boldsymbol{\Phi}_{\rm new}^\top \\
    -\beta\boldsymbol{\Phi}_{\rm new} &
    \beta\boldsymbol{I} \\
    \end{pmatrix}
    \begin{pmatrix}
    \boldsymbol{w} \\
    \boldsymbol{t}_{\rm new} \\
    \end{pmatrix}
    +\left( \boldsymbol{w}^\top \;\; \boldsymbol{t}_{\rm new}^\top \right)
    \begin{pmatrix}
    \boldsymbol{S}_N^{-1}\boldsymbol{m}_N \\
    \boldsymbol{0} \\
    \end{pmatrix}
    -\frac{1}{2}
    \boldsymbol{m}_N^\top\boldsymbol{S}_N^{-1}\boldsymbol{m}_N

.. math::
    = -\frac{1}{2}
    \left[
    \left( \boldsymbol{w}^\top \;\; \boldsymbol{t}_{\rm new}^\top \right)
    -\left( \boldsymbol{m}_N^\top\boldsymbol{S}_N^{-1} \;\; \boldsymbol{0} \right)
    \boldsymbol{R}^\top
    \right]
    \boldsymbol{R}^{-1}
    \left[
    \begin{pmatrix}
    \boldsymbol{w} \\
    \boldsymbol{t}_{\rm new} \\
    \end{pmatrix}
    -\boldsymbol{R}
    \begin{pmatrix}
    \boldsymbol{S}_N^{-1}\boldsymbol{m}_N \\
    \boldsymbol{0} \\
    \end{pmatrix}
    \right]
    +\frac{1}{2}
    \left( \boldsymbol{m}_N^\top\boldsymbol{S}_N^{-1} \;\; \boldsymbol{0} \right)
    \boldsymbol{R}
    \begin{pmatrix}
    \boldsymbol{S}_N^{-1}\boldsymbol{m}_N \\
    \boldsymbol{0} \\
    \end{pmatrix}
    -\frac{1}{2}
    \boldsymbol{m}_N^\top\boldsymbol{S}_N^{-1}\boldsymbol{m}_N .
    :label: bayes18

この平方完成で使った精度行列\ :math:`\boldsymbol{R}^{-1}`\ は、同時分布の二次項の係数である。

.. math::
    \boldsymbol{R}^{-1}
    \equiv
    \begin{pmatrix}
    \boldsymbol{S}_N^{-1} + \beta\boldsymbol{\Phi}_{\rm new}^\top\boldsymbol{\Phi}_{\rm new} &
    -\beta\boldsymbol{\Phi}_{\rm new}^\top \\
    -\beta\boldsymbol{\Phi}_{\rm new} &
    \beta\boldsymbol{I} \\
    \end{pmatrix}
    :label: bayes19

同時分布の共分散行列\ :math:`\boldsymbol{R}`\ は、\ :secref:`ブロック行列の逆行列の公式<matform_block>`\ で求まる。

.. math::
    \boldsymbol{R}
    =
    \begin{pmatrix}
    \boldsymbol{S}_N &
    \boldsymbol{S}_N \boldsymbol{\Phi}_{\rm new}^\top \\
    \boldsymbol{\Phi}_{\rm new} \boldsymbol{S}_N &
    \beta^{-1}\boldsymbol{I} + \boldsymbol{\Phi}_{\rm new}\boldsymbol{S}_N\boldsymbol{\Phi}^\top_{\rm new} \\
    \end{pmatrix}
    :label: bayes20

一次項の係数にこの共分散行列を掛けると、重みと出力の平均が順に現れる。

.. math::
    \boldsymbol{R}
    \begin{pmatrix}
    \boldsymbol{S}_N^{-1}\boldsymbol{m}_N \\
    \boldsymbol{0} \\
    \end{pmatrix}
    =
    \begin{pmatrix}
    \boldsymbol{m}_N \\
    \boldsymbol{\Phi}_{\rm new}\boldsymbol{m}_N \\
    \end{pmatrix}
    :label: bayes21

式\ :eq:`bayes21`\ を代入すると、式\ :eq:`bayes18`\ の右辺第2項と第3項は打ち消し合う。
残った二次式を重みについてもう一度平方完成し、重みを含む項と出力だけの項に分ける。

.. math::
    -\frac{1}{2}
    \begin{pmatrix}
    \boldsymbol{w}^\top - \boldsymbol{m}_N^\top &
    \boldsymbol{t}_{\rm new}^\top - \boldsymbol{m}_N^\top\boldsymbol{\Phi}_{\rm new}^\top \\
    \end{pmatrix}
    \boldsymbol{R}^{-1}
    \begin{pmatrix}
    \boldsymbol{w} - \boldsymbol{m}_N \\
    \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new}\boldsymbol{m}_N \\
    \end{pmatrix} \\

.. math::
    =
    -\frac{1}{2}
    \left( \boldsymbol{w} - \boldsymbol{m}_N - \boldsymbol{S}_{N+1}\boldsymbol{m}^{\prime}_{N+1} \right)^\top
    \boldsymbol{S}^{-1}_{N+1}
    \left( \boldsymbol{w} - \boldsymbol{m}_N - \boldsymbol{S}_{N+1}\boldsymbol{m}^{\prime}_{N+1} \right)
    -\frac{1}{2}
    \left( \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new}\boldsymbol{m}_N \right)^\top
    \boldsymbol{A}_{N+1}^{-1}
    \left( \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new}\boldsymbol{m}_N \right)
    :label: bayes22

.. math::
    =
    -\frac{1}{2}
    \left( \boldsymbol{w} - \boldsymbol{m}_{N+1} \right)^\top
    \boldsymbol{S}^{-1}_{N+1}
    \left( \boldsymbol{w} - \boldsymbol{m}_{N+1} \right)
    -\frac{1}{2}
    \left( \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new}\boldsymbol{m}_N \right)^\top
    \boldsymbol{A}_{N+1}^{-1}
    \left( \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new}\boldsymbol{m}_N \right)

ここで使う\ :math:`\boldsymbol{S}_{N+1}^{-1}`\ は重みの二次項の係数、\ :math:`\boldsymbol{A}_{N+1}^{-1}`\ は重みについて平方完成した後に残る出力の二次項の係数である。
添字\ :math:`N+1`\ は新しい入力をまとめて用いる更新を表し、その組に含まれる予測点数は\ :math:`N_{\rm new}`\ である。

.. math::
    \boldsymbol{S}_{N+1}^{-1}
    \equiv
    \boldsymbol{S}_N^{-1} + \beta\boldsymbol{\Phi}_{\rm new}^\top\boldsymbol{\Phi}_{\rm new} ,
    :label: bayes23

.. math::
    \boldsymbol{A}_{N+1}^{-1}
    \equiv
    \beta\boldsymbol{I} - \beta^2\boldsymbol{\Phi}_{\rm new}  \boldsymbol{S}_{N+1} \boldsymbol{\Phi}^\top_{\rm new} ,
    :label: bayes24

.. math::
    \boldsymbol{m}^{\prime}_{N+1}
    \equiv
    \beta\boldsymbol{\Phi}_{\rm new}^\top
    \left(
    \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new} \boldsymbol{m}_{N}
    \right) ,
    :label: bayes25

.. math::
    \boldsymbol{m}_{N+1}
    \equiv
    \boldsymbol{S}_{N+1}
    \left(
    \boldsymbol{S}_N^{-1} \boldsymbol{m}_N
    + \beta \boldsymbol{\Phi}^\top_{\rm new} \boldsymbol{t}_{\rm new}
    \right) ,
    :label: bayes26

式\ :eq:`bayes22`\ で重みの中心を\ :math:`\boldsymbol{m}_{N+1}`\ とまとめるには、\ :ref:`matform1`\ を使う。
式\ :eq:`bayes16`\ に戻ると、重みを含む項だけを\ :ref:`ガウス積分<gaussian_intg>`\ すればよい。

.. math::
    \int d\boldsymbol{w}
    \exp{\left(
    -\frac{1}{2}
    \left( \boldsymbol{w} - \boldsymbol{m}_{N+1} \right)^\top
    \boldsymbol{S}^{-1}_{N+1}
    \left( \boldsymbol{w} - \boldsymbol{m}_{N+1} \right)
    \right)}
    =
    \sqrt{ \left( 2\pi \right)^M \left| \boldsymbol{S}_{N+1} \right| }

この積分値に、もとの尤度と事後分布の規格化係数および出力だけの指数関数を掛けると、予測密度が得られる。

.. math::
    p(\boldsymbol{t}_{\rm new} | \boldsymbol{X}_{\rm new}, \boldsymbol{X}_N, \boldsymbol{t}_N)
    =
    \frac{\sqrt{(2\pi)^M\left| \boldsymbol{S}_{N+1} \right|}}
    {\sqrt{(2\pi)^{N_{\rm new}}\beta^{-N_{\rm new}}} \sqrt{(2\pi)^M\left| \boldsymbol{S}_N \right|}}
    \exp{\left(
    -\frac{1}{2}
    \left( \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new}\boldsymbol{m}_N \right)^\top
    \boldsymbol{A}_{N+1}^{-1}
    \left( \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new}\boldsymbol{m}_N \right)
    \right)}

最後に\ :secref:`ブロック行列の行列式の公式<matform_blockdet>`\ で係数を整理すると、予測密度は次のガウス分布となる。

.. math::
    p(\boldsymbol{t}_{\rm new} | \boldsymbol{X}_{\rm new}, \boldsymbol{X}_N, \boldsymbol{t}_N)
    =
    \frac{1}{\sqrt{(2\pi)^{N_{\rm new}} \left| \boldsymbol{A}_{N+1} \right|}}
    \exp{\left(
    -\frac{1}{2}
    \left( \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new}\boldsymbol{m}_N \right)^\top
    \boldsymbol{A}^{-1}_{N+1}
    \left( \boldsymbol{t}_{\rm new} - \boldsymbol{\Phi}_{\rm new}\boldsymbol{m}_N \right)
    \right)} .
    :label: bayes30

予測平均\ :math:`\boldsymbol{\Phi}_{\rm new}\boldsymbol{m}_N`\ は、重みの事後平均を線形回帰モデルに入れた値である。
予測共分散\ :math:`\boldsymbol{A}_{N+1}`\ は式\ :eq:`bayes20`\ の右下ブロックである。
そこには観測ノイズの共分散\ :math:`\beta^{-1}\boldsymbol{I}`\ と、重みの不確かさが出力に伝わる分\ :math:`\boldsymbol{\Phi}_{\rm new}\boldsymbol{S}_N\boldsymbol{\Phi}_{\rm new}^\top`\ が足し合わされている。
