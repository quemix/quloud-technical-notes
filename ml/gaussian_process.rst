.. _gaussian_process:

------------------------------------
ガウス過程回帰
------------------------------------

異なる入力での関数値がどう一緒に変動するかをカーネルで表すと、観測済みの出力から新しい入力での予測分布が求まる。
線形回帰の重みに置いた事前分布から出発し、関数値の同時分布を条件付けるところまでを導く。

**前提知識**: :ref:`bayes`、共分散行列と条件付き確率。

**学習目標**:

* 重みの分布からカーネルを導き、ノイズが共分散に加える項と、既知の出力を条件とした予測平均・共分散を求める。

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
線形回帰から関数値の共分散へ
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

重みの分布から、入力点での関数値\ :math:`\boldsymbol{y}`\ の分布を導く。
出発点として、式\ :eq:`pgp6`\ でデータ数と基底関数の数がともに\ :math:`N`\ であり、計画行列\ :math:`\boldsymbol{\Phi}`\ が正方行列になる場合を考える。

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
  \phi_0(\boldsymbol{x}_1) & \phi_1(\boldsymbol{x}_1) & \cdots & \phi_{N-1}(\boldsymbol{x}_1) \\
  \phi_0(\boldsymbol{x}_2) & \phi_1(\boldsymbol{x}_2) & \cdots & \phi_{N-1}(\boldsymbol{x}_2) \\
  \vdots & \cdots & \cdots & \vdots \\
  \phi_0(\boldsymbol{x}_N) & \phi_1(\boldsymbol{x}_N) & \cdots & \phi_{N-1}(\boldsymbol{x}_N) \\
  \end{pmatrix}
  \begin{pmatrix}
  w_0 \\
  w_1 \\
  \vdots \\
  w_{N-1}
  \end{pmatrix}
  \equiv
  \boldsymbol{\Phi}\boldsymbol{w} .
  :label: gp1

さらに計画行列が正則であれば、関数値から重みが一意に定まる。

.. math::
  \boldsymbol{w}
  = \boldsymbol{\Phi}^{-1} \boldsymbol{y} .
  :label: gp2

重み\ :math:`\boldsymbol{w}`\ には、平均ゼロ、各成分の分散\ :math:`\alpha^{-1}`\ の等方的なガウス事前分布を置く。

.. math::
    p(\boldsymbol{w})
    \propto
    \exp{\left(-\frac{\alpha}{2}\boldsymbol{w}^\top\boldsymbol{w}\right)}
    :label: gp3

式\ :eq:`gp2`\ を使うと、指数の二次形式を関数値で書き直せる。

.. math::
    \exp{\left(-\frac{\alpha}{2}\boldsymbol{w}^\top\boldsymbol{w}\right)}
    =
    \exp{\left(-\frac{\alpha}{2}\boldsymbol{y}^\top\boldsymbol{\Phi}^{-\top}\boldsymbol{\Phi}^{-1}\boldsymbol{y}\right)}
    =
    \exp{\left(-\frac{\alpha}{2}\boldsymbol{y}^\top
    \left(\boldsymbol{\Phi}\boldsymbol{\Phi}^\top\right)^{-1}\boldsymbol{y}\right)} .
    :label: gp4

変数変換のヤコビアンは一定なので、式\ :eq:`gp4`\ は関数値の事前密度の形を定める。
共分散行列は\ :math:`\alpha^{-1}\boldsymbol{\Phi}\boldsymbol{\Phi}^\top`\ である。
その各要素がどの入力に依存するかは、次の行列積から読み取れる。

.. math::
  \boldsymbol{\Phi}\boldsymbol{\Phi}^\top
  =
  \begin{pmatrix}
  \phi_0(\boldsymbol{x}_1) & \phi_1(\boldsymbol{x}_1) & \cdots & \phi_{N-1}(\boldsymbol{x}_1) \\
  \phi_0(\boldsymbol{x}_2) & \phi_1(\boldsymbol{x}_2) & \cdots & \phi_{N-1}(\boldsymbol{x}_2) \\
  \vdots & \cdots & \cdots & \vdots \\
  \phi_0(\boldsymbol{x}_N) & \phi_1(\boldsymbol{x}_N) & \cdots & \phi_{N-1}(\boldsymbol{x}_N) \\
  \end{pmatrix}
  \begin{pmatrix}
  \phi_0(\boldsymbol{x}_1) & \phi_0(\boldsymbol{x}_2) & \cdots & \phi_0(\boldsymbol{x}_N) \\
  \phi_1(\boldsymbol{x}_1) & \phi_1(\boldsymbol{x}_2) & \cdots & \phi_1(\boldsymbol{x}_N) \\
  \vdots & \cdots & \cdots & \vdots \\
  \phi_{N-1}(\boldsymbol{x}_1) & \phi_{N-1}(\boldsymbol{x}_2) & \cdots & \phi_{N-1}(\boldsymbol{x}_N) \\
  \end{pmatrix}
  :label: gpmp

共分散行列の\ :math:`(i,j)`\ 要素は、二つの入力での基底関数の値の内積に\ :math:`\alpha^{-1}`\ を掛けたものである。
この二つの入力の関数をカーネルと呼び、次のように書く。

.. math::
  k(\boldsymbol{x}_i, \boldsymbol{x}_j)
  \equiv
  \alpha^{-1}\sum_{n=0}^{N-1} \phi_n(\boldsymbol{x}_i) \phi_n(\boldsymbol{x}_j)
  :label: gp_k

すべての入力対についてカーネルを並べた行列を\ :math:`\boldsymbol{K}`\ とする。

.. math::
  \boldsymbol{K}
  \equiv
  \begin{pmatrix}
  k(\boldsymbol{x}_1, \boldsymbol{x}_1) & k(\boldsymbol{x}_1, \boldsymbol{x}_2) & \cdots & k(\boldsymbol{x}_1, \boldsymbol{x}_N) \\
  k(\boldsymbol{x}_2, \boldsymbol{x}_1) & k(\boldsymbol{x}_2, \boldsymbol{x}_2) & \cdots & k(\boldsymbol{x}_2, \boldsymbol{x}_N) \\
  \vdots & \cdots & \cdots & \vdots \\
  k(\boldsymbol{x}_N, \boldsymbol{x}_1) & k(\boldsymbol{x}_N, \boldsymbol{x}_2) & \cdots & k(\boldsymbol{x}_N, \boldsymbol{x}_N) \\
  \end{pmatrix}
  :label: gp_kmat

入力を固定したときの関数値の事前分布は、平均ゼロ、共分散\ :math:`\boldsymbol{K}`\ のガウス分布となる。

.. math::
  p(\boldsymbol{y})
  =
  \frac{1}{\sqrt{(2\pi)^N\left| \boldsymbol{K} \right|}}
  \exp{\left(
  -\frac{1}{2}
  \boldsymbol{y}^\top \boldsymbol{K}^{-1} \boldsymbol{y}
  \right)} .
  :label: gp5

カーネルの値が与えられれば、各重みを陽に求めずに入力点での関数値の分布を扱える。
そうすることで、基底関数やパラメータの数の増大で計算が困難になる、いわゆる「次元の呪い」から解放される事になる。

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ガウス過程との関係
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

ガウス過程で分布を与える対象は関数である。任意の有限個の入力を選び、そこでの関数値を並べる。

.. math::
    \{y_1, y_2, \dots, y_N\} .
  :label: gp_ndat

どのように有限個の入力を選んでも、対応する関数値の同時分布が多変量ガウス分布になる確率過程をガウス過程という。
入力は時間に限らず、例えば空間座標でもよい。
ガウス過程回帰では、この関数値の同時分布を観測値で条件付け、新しい入力での出力を予測する。


^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
出力にノイズがある場合
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

潜在的な関数値\ :math:`\boldsymbol{y}`\ に観測ノイズ\ :math:`\boldsymbol{\varepsilon}`\ が加わった値を\ :math:`\boldsymbol{t}`\ とする。

.. math::
  \boldsymbol{t} = \boldsymbol{y} + \boldsymbol{\varepsilon} .
  :label: gp_t

各観測のノイズが互いに独立で、平均ゼロ、共通の分散\ :math:`\sigma_\varepsilon^2`\ のガウス分布に従うとする。
関数値を与えたときの観測値の条件付き密度は次式である。

.. math::
  p(\boldsymbol{t} | \boldsymbol{y})
  =
  \frac{1}{\sqrt{(2\pi)^N(\sigma_\varepsilon^2)^N}}
  \exp{\left(
  -\frac{1}{2\sigma_\varepsilon^2}
  (\boldsymbol{t}-\boldsymbol{y})^\top (\boldsymbol{t}-\boldsymbol{y})
  \right)}
  :label: gp6

関数値そのものは直接観測されない。
そこで、関数値を固定したときの観測値の条件付き密度を、関数値の事前密度で重み付けし、関数値について積分する。
こうして観測値の周辺密度が得られる。

.. math::
  p(\boldsymbol{t})
  =
  \int
  p(\boldsymbol{t} | \boldsymbol{y})
  p(\boldsymbol{y})
  d\boldsymbol{y}
  :label: gp_merge

式\ :eq:`gp5`\ と式\ :eq:`gp6`\ を代入し、ノイズ分散の逆数を\ :math:`\beta=\sigma_\varepsilon^{-2}`\ と書くと、次式を得る。

.. math::
  p(\boldsymbol{t})
  =
  \frac{1}{\sqrt{(2\pi)^N\left| \boldsymbol{K} + \beta^{-1}\boldsymbol{I} \right|}}
  \exp{\left(
  -\frac{1}{2}
  \boldsymbol{t}^\top
  \left( \boldsymbol{K} + \beta^{-1}\boldsymbol{I} \right)^{-1}
  \boldsymbol{t}
  \right)}
  :label: gp_pt

観測値の周辺分布も平均ゼロのガウス分布であり、関数値の分布から変わるのは共分散である。

.. math::
  \boldsymbol{K} \longrightarrow \boldsymbol{K} + \beta^{-1}\boldsymbol{I}
  :label: gp_kmat2

独立なノイズは各観測点の分散に\ :math:`\beta^{-1}`\ を加える。異なる点の間の共分散はもとのカーネルの値である。

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
既知の出力を条件とする予測分布
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

予測したい\ :math:`N`\ 点を先に、すでに出力を知っている\ :math:`N_1`\ 点を後に並べる。先頭の\ :math:`N`\ 点の入力と未知の出力を次のように書く。

.. math::
  \boldsymbol{X}
  &\equiv
  \{\boldsymbol{x}_{1}, \boldsymbol{x}_{2}, \dots, \boldsymbol{x}_{N}\} ,\\\\
  \boldsymbol{t}
  &\equiv
  (t_{1}, t_{2}, \dots, t_{N})^\top
  :label: gp_x

続く観測済みの入力と出力を次のように書く。

.. math::
  \boldsymbol{X}_{N_1}
  &\equiv
  \{\boldsymbol{x}_{N+1}, \boldsymbol{x}_{N+2}, \dots, \boldsymbol{x}_{N+N_1}\} ,\\\\
  \boldsymbol{t}_{N_1}
  &\equiv
  (t_{N+1}, t_{N+2}, \dots, t_{N+N_1})^\top \\
  :label: gp_t1

この順序でカーネルを並べると、予測点どうし、予測点と既知点、既知点どうしの共分散が四つのブロックに分かれる。
次式は、観測ノイズを含まない関数値の共分散を表す。
ノイズを含む観測値の同時分布を求めるときは、式\ :eq:`gp_kmat2`\ に従い、該当する対角ブロックにノイズ分散を加えた共分散を使う。

.. math::
  \begin{pmatrix}
  \boldsymbol{K}_{NN} & \boldsymbol{K}_{NN_1} \\
  \boldsymbol{K}_{N_1N} & \boldsymbol{K}_{N_1N_1} \\
  \end{pmatrix}
  \equiv
  \begin{pmatrix}
  k(\boldsymbol{x}_1, \boldsymbol{x}_1) & \cdots & k(\boldsymbol{x}_1, \boldsymbol{x}_{N}) & \cdots & k(\boldsymbol{x}_1, \boldsymbol{x}_{N+N_1}) \\
  \vdots & \vdots & \vdots & \vdots & \vdots \\
  k(\boldsymbol{x}_N, \boldsymbol{x}_1) & \cdots & k(\boldsymbol{x}_N, \boldsymbol{x}_{N}) & \cdots & k(\boldsymbol{x}_N, \boldsymbol{x}_{N+N_1}) \\
  \vdots & \vdots & \vdots & \vdots & \vdots \\
  k(\boldsymbol{x}_{N+N_1}, \boldsymbol{x}_1) & \cdots & k(\boldsymbol{x}_{N+N_1}, \boldsymbol{x}_N) & \cdots & k(\boldsymbol{x}_{N+N_1}, \boldsymbol{x}_{N+N_1}) \\
  \end{pmatrix} .
  :label: gp_kblock

以下の導出では、予測や条件付けの対象に合わせた共分散の各ブロックを\ :math:`\boldsymbol{K}_{NN}`\ などと書く。
観測値を表す対角ブロックにはノイズ分散を含め、ノイズを含まない関数値のブロックには加えない。
未知と既知の出力の同時密度の指数には、この共分散の逆行列が現れる。
この逆行列（精度行列）を\ :math:`\boldsymbol{L}`\ と置く。

.. math::
  -\frac{1}{2}
  \left(
  \boldsymbol{t}^\top \;\;
  \boldsymbol{t}_{N_1}^\top
  \right)
  \begin{pmatrix}
  \boldsymbol{K}_{N N} & \boldsymbol{K}_{N N_1} \\
  \boldsymbol{K}_{N_1 N} & \boldsymbol{K}_{N_1 N_1} \\
  \end{pmatrix}^{-1}
  \begin{pmatrix}
  \boldsymbol{t} \\
  \boldsymbol{t}_{N_1} \\
  \end{pmatrix}
  \equiv
  -\frac{1}{2}
  \left(
  \boldsymbol{t}^\top \;\;
  \boldsymbol{t}_{N_1}^\top
  \right)
  \begin{pmatrix}
  \boldsymbol{L}_{N N} & \boldsymbol{L}_{N N_1} \\
  \boldsymbol{L}_{N_1 N} & \boldsymbol{L}_{N_1 N_1} \\
  \end{pmatrix}
  \begin{pmatrix}
  \boldsymbol{t} \\
  \boldsymbol{t}_{N_1} \\
  \end{pmatrix} .
  :label: gp_exp1

既知点の共分散\ :math:`\boldsymbol{K}_{N_1N_1}`\ を使って\ :ref:`ブロック行列の逆行列の公式<matform_block>`\ を適用すると、精度行列の各ブロックは次の形になる。
  
.. math::
  \boldsymbol{L}_{NN}
  &=
  \left(
    \boldsymbol{K}_{NN}
   -\boldsymbol{K}_{NN_1} \boldsymbol{K}^{-1}_{N_1N_1} \boldsymbol{K}_{N_1N}
  \right)^{-1} ,\\\\
  \boldsymbol{L}_{NN_1}
  &=
  -\left(
    \boldsymbol{K}_{NN}
    -\boldsymbol{K}_{NN_1} \boldsymbol{K}^{-1}_{N_1N_1} \boldsymbol{K}_{N_1N}
  \right)^{-1}
  \boldsymbol{K}_{NN_1} \boldsymbol{K}^{-1}_{N_1N_1} ,\\\\
  \boldsymbol{L}_{N_1N}
  &=
  -\boldsymbol{K}^{-1}_{N_1N_1} \boldsymbol{K}_{N_1N}
  \left(
    \boldsymbol{K}_{NN}
    -\boldsymbol{K}_{NN_1} \boldsymbol{K}^{-1}_{N_1N_1} \boldsymbol{K}_{N_1N}
  \right)^{-1} ,\\\\
  \boldsymbol{L}_{N_1N_1}
  &=
  \boldsymbol{K}^{-1}_{N_1N_1}
  +
  \boldsymbol{K}^{-1}_{N_1N_1}
  \boldsymbol{K}_{N_1N}
  \left(
    \boldsymbol{K}_{NN}
   -\boldsymbol{K}_{NN_1} \boldsymbol{K}^{-1}_{N_1N_1} \boldsymbol{K}_{N_1N}
  \right)^{-1}
  \boldsymbol{K}_{NN_1}
  \boldsymbol{K}^{-1}_{N_1N_1}

式\ :eq:`gp_exp1`\ を未知の出力\ :math:`\boldsymbol{t}`\ について平方完成する。
第1項に未知の出力を含む部分がまとまり、第2項には既知の出力だけが残る。

.. math::
  -\frac{1}{2}
  \left(
  \boldsymbol{t}^\top \;\;
  \boldsymbol{t}_{N_1}^\top
  \right)
  \begin{pmatrix}
  \boldsymbol{L}_{N N} & \boldsymbol{L}_{N N_1} \\
  \boldsymbol{L}_{N_1 N} & \boldsymbol{L}_{N_1 N_1} \\
  \end{pmatrix}
  \begin{pmatrix}
  \boldsymbol{t} \\
  \boldsymbol{t}_{N_1} \\
  \end{pmatrix}
  &=
  -\frac{1}{2}
  \left(
  \boldsymbol{t}^\top \boldsymbol{L}_{NN} \boldsymbol{t}
  + \boldsymbol{t}^\top \boldsymbol{L}_{NN_1} \boldsymbol{t}_{N_1}
  + \boldsymbol{t}_{N_1}^\top \boldsymbol{L}_{N_1N} \boldsymbol{t}
  + \boldsymbol{t}_{N_1}^\top \boldsymbol{L}_{N_1N_1} \boldsymbol{t}_{N_1}
  \right) \\
  &=
  -\frac{1}{2}
  \left(
  \boldsymbol{t}^\top + \boldsymbol{t}_{N_1}^\top \boldsymbol{L}_{N_1N} \boldsymbol{L}^{-1}_{NN}
  \right)
  \boldsymbol{L}_{NN}
  \left(
  \boldsymbol{t} + \boldsymbol{L}^{-1}_{NN} \boldsymbol{L}_{NN_1} \boldsymbol{t}_{N_1} 
  \right)
  -\frac{1}{2}
  \boldsymbol{t}_{N_1}^\top
  \left(  
  \boldsymbol{L}_{N_1N_1} - \boldsymbol{L}_{N_1N} \boldsymbol{L}^{-1}_{NN} \boldsymbol{L}_{NN_1}
  \right)
  \boldsymbol{t}_{N_1} .

平方完成で現れた行列積は、対称性とブロック逆行列の式を用いて共分散のブロックに戻せる。

.. math::
  \boldsymbol{L}_{N_1N} \boldsymbol{L}^{-1}_{NN}
  &=
  -\boldsymbol{K}^{-1}_{N_1N_1} \boldsymbol{K}_{N_1N} ,\\
  \\
  \boldsymbol{L}^{-1}_{NN} \boldsymbol{L}_{NN_1}
  &=
  \left( \boldsymbol{L}_{N_1N} \boldsymbol{L}^{-1}_{NN} \right)^\top
  =
  -\boldsymbol{K}_{NN_1} \boldsymbol{K}^{-1}_{N_1N_1} ,\\
  \\
  \boldsymbol{L}_{N_1N_1} - \boldsymbol{L}_{N_1N} \boldsymbol{L}^{-1}_{NN} \boldsymbol{L}_{NN_1}
  &=
  \boldsymbol{K}^{-1}_{N_1N_1} .\\

これらを代入すると、第1項の二次式の中心を既知点の出力と共分散のブロックで表せる。

.. math::
  -\frac{1}{2}
  \left(
  \boldsymbol{t}^\top \;\;
  \boldsymbol{t}_{N_1}^\top
  \right)
  \begin{pmatrix}
  \boldsymbol{L}_{N N} & \boldsymbol{L}_{N N_1} \\
  \boldsymbol{L}_{N_1 N} & \boldsymbol{L}_{N_1 N_1} \\
  \end{pmatrix}
  \begin{pmatrix}
  \boldsymbol{t}\\
  \boldsymbol{t}_{N_1}\\
  \end{pmatrix}
  &=
  -\frac{1}{2}
  \left(
  \boldsymbol{t}^\top - \boldsymbol{t}_{N_1}^\top \boldsymbol{K}^{-1}_{N_1N_1} \boldsymbol{K}_{N_1N}
  \right)
  \boldsymbol{L}_{NN}
  \left(
  \boldsymbol{t} -\boldsymbol{K}_{NN_1} \boldsymbol{K}^{-1}_{N_1N_1} \boldsymbol{t}_{N_1} 
  \right)
  -\frac{1}{2}
  \boldsymbol{t}_{N_1}^\top
  \boldsymbol{K}^{-1}_{N_1N_1}
  \boldsymbol{t}_{N_1}
  :label: gp_merge2

同時密度は、予測点での条件付き密度と既知点での周辺密度との積に分解できる。

.. math::
  p(\boldsymbol{t}, \boldsymbol{t}_{N_1})
  =
  p(\boldsymbol{t} | \boldsymbol{t}_{N_1}) p(\boldsymbol{t}_{N_1})
  :label: gp_merge_cond

式\ :eq:`gp_merge2`\ の第2項は既知の出力だけで決まるので、条件付き密度では規格化定数に含まれる。未知の出力への依存性は第1項に残る。

.. math::
  p(\boldsymbol{t} | \boldsymbol{t}_{N_1})
  \propto
  \exp{
  \left(
    -\frac{1}{2}
    \left(
    \boldsymbol{t}^\top - \boldsymbol{t}_{N_1}^\top \boldsymbol{K}^{-1}_{N_1N_1} \boldsymbol{K}_{N_1N}
    \right)
    \boldsymbol{L}_{NN}
    \left(
    \boldsymbol{t} -\boldsymbol{K}_{NN_1} \boldsymbol{K}^{-1}_{N_1N_1} \boldsymbol{t}_{N_1} 
    \right)
  \right)
  }
  :label: gp_t_t1

この条件付き分布の共分散は、二次項の係数の逆行列\ :math:`\boldsymbol{L}_{NN}^{-1}=\boldsymbol{K}_{NN}-\boldsymbol{K}_{NN_1}\boldsymbol{K}_{N_1N_1}^{-1}\boldsymbol{K}_{N_1N}`\ である。
右辺第2項が、既知点で観測したことによる予測共分散の減少分である。

^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
カーネルの和で表す予測平均
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

式\ :eq:`gp_t_t1`\ のガウス分布の中心が、未知の出力に対する予測平均である。

.. math::
  \boldsymbol{m}
  \equiv
  \boldsymbol{K}_{NN_1} \boldsymbol{K}^{-1}_{N_1N_1} \boldsymbol{t}_{N_1}
  :label: gp_ave

式\ :eq:`gp_ave`\ の平均は出力の点予測を与え、式\ :eq:`gp_t_t1`\ の分布は予測の不確かさも表す。
次式は、平均を入力点ごとに書き下したものである。
ここでの\ :math:`k^{-1}(\boldsymbol{x}_i,\boldsymbol{x}_j)`\ は、既知点の共分散行列を逆行列にしたときの対応する要素であり、カーネルの値を個別に逆数にしたものではない。

.. math::
  \begin{pmatrix}
  m(\boldsymbol{x}_{1}) \\
  m(\boldsymbol{x}_{2}) \\
  \vdots \\
  m(\boldsymbol{x}_{N}) \\
  \end{pmatrix}
  =
  \begin{pmatrix}
  \sum_{i=N+1}^{N+N_1} \sum_{j=N+1}^{N+N_1}
  k(\boldsymbol{x}_{1}, \boldsymbol{x}_i) k^{-1}(\boldsymbol{x}_i, \boldsymbol{x}_j) t(\boldsymbol{x}_j) \\
  \sum_{i=N+1}^{N+N_1} \sum_{j=N+1}^{N+N_1}
  k(\boldsymbol{x}_{2}, \boldsymbol{x}_i) k^{-1}(\boldsymbol{x}_i, \boldsymbol{x}_j) t(\boldsymbol{x}_j) \\
  \vdots \\
  \sum_{i=N+1}^{N+N_1} \sum_{j=N+1}^{N+N_1}
  k(\boldsymbol{x}_{N}, \boldsymbol{x}_i) k^{-1}(\boldsymbol{x}_i, \boldsymbol{x}_j) t(\boldsymbol{x}_j) 
  \end{pmatrix}
  :label: gp_ave_mat

既知点の添字をここから\ :math:`1,\ldots,N_1`\ に振り直すと、任意の予測点\ :math:`\boldsymbol{x}`\ での平均を次の形にまとめられる。

.. math::
  m(\boldsymbol{x}) = \sum_{i=1}^{N_1} c_i k(\boldsymbol{x}, \boldsymbol{x}_i)
  :label: gp_m

各カーネルに掛かる係数は、既知の出力とその共分散だけで決まる。

.. math::
    c_i
    \equiv
    \sum_{j=1}^{N_1} k^{-1}(\boldsymbol{x}_i, \boldsymbol{x}_j) t(\boldsymbol{x}_j)
    :label: gp_c

式\ :eq:`gp_m`\ と同じカーネルの線形結合は、\ :ref:`再生核ヒルベルト空間<rkhs>`\ での正則化にも現れる。
以下に、\ :ref:`ヒルベルト空間<hilbert>`\ における再生核と、この形を与える定理を挙げる。


.. admonition:: 再生核（定義）

  関数 :math:`f(x)` と、ヒルベルト空間の要素としての :math:`f`
  をあまり区別せず、おおらかに定義を述べると、

  .. math::
    \int k(x,x') f(x') dx' = f(x)

  となるような関数 :math:`k(x,x')` を「再生核」と呼ぶ。


.. admonition:: ムーア・アロンシャインの定理

  正定値対称な関数 :math:`k(x,x')` があれば、これに付随するヒルベルト空間（再生核ヒルベルト空間）が一意に定まる


.. admonition:: Representer定理

  次のような正則化項付きの損失関数を考える

  .. math::
    L
    =
    E\left[ (x_1, y_1, f(x_1)), (x_2, y_2, f(x_2)), \dots, (x_N, y_N, f(x_N)) \right]
    +
    \Phi(\|f\|^2) ,
  
  ここで正則化項 :math:`\Phi` は単調増加関数であるとする。このとき、上式を最小化する :math:`f(x)` は、次の形に書ける

  .. math::
    f(x) = \sum_{i=1}^N c_i k(x, x_i) .

