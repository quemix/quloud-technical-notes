.. _fermi-level-and-occupation:

フェルミ準位と占有数
====================

熱平衡にある\ :ref:`エネルギーバンド<bandstructure>`\ の各状態に電子がどれだけ入るかは、温度と電子の化学ポテンシャルで決まる。
本稿ではまずこの占有数をフェルミ–ディラック分布として表し、続いて絶対零度の金属で占有状態と空状態の境界を
求める。さらに有限温度の半導体を対象に、電子や正孔が生じる確率を近似的に求める方法を見る。

**前提知識**: :ref:`バンド構造と状態密度<bandstructure>`、:ref:`半充填<half-filling>`。

**学習目標**:

* フェルミ–ディラック分布で占有数を表し、電子数から化学ポテンシャルが決まることを説明する。
* 絶対零度でのフェルミ面と、金属と半導体でのフェルミ準位の意味を説明する。
* ボルツマン近似が使える条件と、そのときの占有数の形を導く。

.. _fermi-dirac-distribution:

フェルミ–ディラック分布
------------------------

波数・バンド・スピンで区別した一つの状態には、電子が最大1個入る。
エネルギー :math:`E` の状態に電子が入る確率が、熱平衡での平均占有数 :math:`f(E)` である。
電子の化学ポテンシャルを :math:`\mu`、温度を :math:`T`、ボルツマン定数を :math:`k_{\mathrm B}` とすると、
:math:`f(E)` は次のフェルミ–ディラック分布に従う。

.. math::
   :label: f(E)

   f(E)=\frac{1}{1+\exp[(E-\mu)/(k_{\mathrm B}T)]}

有限温度で電子数を指定すると、全状態の平均占有数の和がその電子数に等しくなるように :math:`\mu` が決まる。
状態を :math:`\alpha`、そのエネルギーを :math:`E_\alpha` と書くと、この和は :math:`\sum_\alpha f(E_\alpha)` である。
:ref:`状態密度<density-of-states>`\ が分かれば、各エネルギーの状態密度に :math:`f(E)` を掛けて積分することでも電子数が得られる。

化学ポテンシャルは、占有数が1から0へ変わるエネルギー範囲の中心にあたる。実際、有限温度で :math:`E=\mu` と
置くと式\ :eq:`f(E)`\ の指数項は1になるため、そのエネルギーに状態があれば平均占有数は :math:`1/2` である。
:numref:`fig-fermi-occupation-temperature`\ を見ると、温度が高いほど占有数が1に近い値から0に近い値へ移る
エネルギー範囲が広がり、変化がなだらかになることがわかる。

.. figure:: images/fermi_occupation_temperature.svg
   :name: fig-fermi-occupation-temperature
   :alt: 化学ポテンシャルを中心に1から0へ変化する占有数。絶対零度では段差があり、有限温度では温度が高いほど変化がなだらかになる。
   :width: 100%
   :align: center

   横軸は化学ポテンシャルから測ったエネルギー :math:`E-\mu` を共通の尺度 :math:`k_{\mathrm B}T_1` で割った値である。
   実線と一点鎖線はそれぞれ温度 :math:`T_1` と :math:`2.5T_1` での式\ :eq:`f(E)`、灰色の破線は絶対零度に近づけた極限を示す。
   黒丸は、どちらの有限温度の曲線も :math:`E=\mu` で :math:`f(\mu)=1/2` をとることを示す。

.. _fermi-surface:

絶対零度とフェルミ面
--------------------

:math:`T\to0` では、:math:`E<\mu` の状態の占有数は1に、:math:`E>\mu` の状態の占有数は0に近づく。
絶対零度での化学ポテンシャルをフェルミエネルギーと呼ぶが、半導体では有限温度の :math:`\mu` も
フェルミ準位と呼ぶことが多い。なお、絶対零度で :math:`\mu` が\ :ref:`バンドギャップ<valence-conduction-band-gap>`\ 内にあるとき、
ギャップ内には許容される状態がないため、その中で :math:`\mu` を動かしても電子数と各状態の占有は変わらない。

金属では、少なくとも一つのバンドがフェルミ準位を横切る。バンド :math:`j` の波数 :math:`\boldsymbol k` でのエネルギーを
:math:`E_j(\boldsymbol k)` とすると、絶対零度で占有状態と空状態を分ける境界は :math:`E_j(\boldsymbol k)=\mu` である。
波数空間でこの条件を満たす面をフェルミ面と呼ぶ。

一次元ではこの境界は点になる。原子間隔 :math:`a` の等間隔な\ :ref:`タイト・バインディング鎖<tightbinding>`\ で、
1原子1軌道、最近接ホッピングだけを考える。スピンを含めたバンドの状態数は原子数の2倍なので、
原子あたり電子1個の鎖ではちょうど半分の状態が埋まる（:ref:`半充填<half-filling>`）。
無限鎖では、エネルギーが最低の :math:`k=0` を中心に、幅 :math:`2\pi/a` のブリルアンゾーンの半分が占有される。
その両端 :math:`k=\pm\pi/(2a)` がフェルミ点である。金属では、このように波数に対して\ :ref:`占有数に段差がある<kpoint-fermi-surface>`\ ため、
k点メッシュによる積分誤差がその境界の位置に左右される。

.. _fermi-boltzmann-limit:

ボルツマン近似
--------------

ボルツマン近似は、フェルミ–ディラック分布をもとに、まれに占有される電子状態や、まれに空になる状態の
確率を簡潔な指数関数で求める近似である。まず伝導帯の電子について :math:`E-\mu\gg k_{\mathrm B}T` が成り立つ場合、
式\ :eq:`f(E)`\ の分母では指数項に比べて1を無視できる。このときの占有数は

.. math::
   :label: f(E)_2

   f(E)\simeq \exp\!\left[-\frac{E-\mu}{k_{\mathrm B}T}\right]

と近似できる。一方、価電子帯の正孔について求めるのは、電子状態が空である確率 :math:`1-f(E)` である。
:math:`\mu-E\gg k_{\mathrm B}T` の領域では、逆に式\ :eq:`f(E)`\ の分母にある指数項
:math:`x=\exp[(E-\mu)/(k_{\mathrm B}T)]` が1よりずっと小さい。
そこで :math:`1/(1+x)\simeq1-x` と展開すると、電子の平均占有数は

.. math::
   :label: f(E)_3

   f(E)\simeq 1-\exp\!\left[-\frac{\mu-E}{k_{\mathrm B}T}\right]

となり、正孔の確率は

.. math::
   :label: 1-f(E)

   1-f(E)\simeq \exp\!\left[-\frac{\mu-E}{k_{\mathrm B}T}\right]

となる。対応するバンドの状態密度にこれらの確率を掛けて積分すると、
:ref:`伝導帯の電子密度<conduction-band-electrons>`\ と\ :ref:`価電子帯の正孔密度<valence-band-holes>`\ が得られる。
フェルミ準位がバンド端に近づき、端付近の状態で上の不等式が成り立たなくなる場合は、
式\ :eq:`f(E)`\ の分布を使って電子と正孔の確率を求める。

参考文献
--------

* Jesús A. del Alamo, MIT OpenCourseWare, `Integrated Microelectronic Devices, Lecture 3 <https://ocw.mit.edu/courses/6-720j-integrated-microelectronic-devices-spring-2007/1bccffbfa7b4487be99b8af8b46186ef_lecture3.pdf>`_.
