.. _bandstructure:

==============================
バンド構造と状態密度
==============================

本稿ではまず、孤立した原子の離散的な準位が、原子を並べることでエネルギーバンドになる仕組みを見る。
続いて、半導体や絶縁体の性質を特徴づける価電子帯・伝導帯・バンドギャップを定義する。最後に、許される
波数についての和をブリルアンゾーン（BZ）積分に置き換える方法を示し、状態数と状態密度を導く。

**前提知識**: :ref:`ブロッホの定理と周期境界条件<blochstheorem>`、:ref:`第1ブリルアンゾーン<first-brillouin-zone>`。

**学習目標**:

* 原子軌道の準位からバンドができることと、バンドの幅が軌道間の結びつきで決まることを説明する。
* 価電子帯・伝導帯・バンドギャップを定義する。
* 波数の和の積分極限から、1バンド・1スピン・単位胞あたりの状態数が1であることを示し、状態密度を定義する。

.. _atomic-levels-to-band:

------------------------------------
原子軌道からエネルギーバンドへ
------------------------------------

孤立した原子では、電子は離散的なエネルギーをもつ原子軌道に入る。同じ原子を
二つ近づけると、対応する軌道の重なりによって二つの準位が生じる。固体を
:math:`N` 個の原子で記述し、各原子から一つずつ軌道をとると、同じ考え方で
:math:`N` 個の準位ができる。巨視的な固体では :math:`N` が非常に大きいので、
準位はある幅をもった範囲に密に並ぶ。この準位の集まりがエネルギーバンドである。

この様子を1次元鎖の模型で示したものが :numref:`fig-atomic-levels-to-band`\ である。各原子から一つずつ
同じ種類の軌道をとると、原子数が1、2、6と増えるにつれて準位の数が増え、無限鎖では一定のエネルギー幅を
連続的に埋めるバンドになる。

.. figure:: images/atomic_levels_to_band.svg
   :name: fig-atomic-levels-to-band
   :alt: 一つの原子軌道から、原子数1、2、6に対応する1本、2本、6本の準位ができ、無限鎖では連続した帯になる。
   :width: 100%
   :align: center

   原子間隔を :math:`a`、孤立原子の軌道のエネルギーを :math:`\varepsilon_0`、隣り合う軌道間のホッピングを :math:`t` とした一次元模型。
   縦軸は :math:`\varepsilon_0` から測ったエネルギーを :math:`t` で割った値である。
   横線は開放端の :math:`N` 原子鎖の準位 :math:`E_j=\varepsilon_0-2t\cos\bigl(j\pi/(N+1)\bigr)`\ （:math:`j=1,\ldots,N`）、
   色をつけた帯は無限鎖のバンド :math:`E(k)=\varepsilon_0-2t\cos ka` を表す。模型には最近接のホッピングだけを含めた。
   開放端の鎖の準位は「\ :ref:`finite-chain`\ 」（式\ :eq:`tb-open-levels`）、無限鎖のバンドは「\ :ref:`tightbinding`\ 」（式\ :eq:`tb-band`）で導く。

軌道間の結びつきが強いほど、準位の広がりは大きくなる。原子の外殻軌道は、
内殻軌道より隣の原子の軌道と重なりやすい。1次元鎖の\ :ref:`タイト・バインディング模型<tightbinding>`\ では、
軌道間のホッピングからバンドの形と幅が決まる。

.. |band-gap| replace:: 価電子帯・伝導帯とバンドギャップ

.. _valence-conduction-band-gap:

--------------------
|band-gap|
--------------------

半導体や絶縁体では、絶対零度で満たされた最上部のバンドを価電子帯、そのすぐ上の空のバンドを伝導帯と呼ぶ。
価電子帯上端 :math:`E_{\mathrm v}` と伝導帯下端 :math:`E_{\mathrm c}` のエネルギー差
:math:`E_{\mathrm g}=E_{\mathrm c}-E_{\mathrm v}` がバンドギャップである。
構造の異なる計算で状態密度を比べるときは、価電子帯上端を\ :ref:`エネルギーの基準<pdos-energy-alignment>`\ に揃えることが多い。

熱や光で価電子帯の電子を伝導帯に励起すると、伝導帯に電子が移り、価電子帯には電子が抜けた状態（正孔）が残る。
:numref:`fig-band-gap-excitation`\ の縦の間隔 :math:`E_{\mathrm g}` は、電子を価電子帯上端から伝導帯下端へ移すのに必要なエネルギーである。
ギャップが大きいほど、同じ温度での熱励起は起こりにくい。

.. figure:: images/band_gap_excitation.svg
   :name: fig-band-gap-excitation
   :alt: 価電子帯の頂点Evから伝導帯の底Ecへの励起。価電子帯の白丸は正孔、伝導帯の塗った丸は励起された電子を示す。
   :width: 92%
   :align: center

   価電子帯上端と伝導帯下端が同じ波数にある場合の模式図。
   茶色の矢印はバンド端間の励起、塗りつぶした丸は電子、白抜きの丸は正孔を表す。

熱平衡での電子状態の占有数は\ :ref:`フェルミ–ディラック分布<fermi-dirac-distribution>`\ に従う。
励起された電子と正孔は電流を運び、その密度と移動度が\ :ref:`半導体の電気伝導率<semiconductor-conductivity>`\ を決める。

.. _bz-average:

------------------------------------
状態の和とBZ積分
------------------------------------

単位胞を :math:`N` 個並べて\ :ref:`周期境界条件<pbc-allowed-wavevectors>`\ を課すと、許される波数は
第1ブリルアンゾーンに一様に分布し、その個数は :math:`N` である（式\ :eq:`pbc-allowed`）。
波数の関数 :math:`A(\boldsymbol k)` の単位胞あたりの和を :math:`\bar A=\frac1N\sum_{\boldsymbol k}A(\boldsymbol k)` と書く。

BZの体積を :math:`\Omega_{\mathrm{BZ}}` とすると（式\ :eq:`OmegaBZ`）、波数1点が受け持つ体積は :math:`\Omega_{\mathrm{BZ}}/N` である。
:math:`N\to\infty` の極限では、各点での :math:`A(\boldsymbol k)` にこの体積を掛けて足し合わせた和がBZ上の積分に近づく。
そこで係数 :math:`\Omega_{\mathrm{BZ}}/N` を除いて考えると、和は :math:`\sum_{\boldsymbol k}\to(N/\Omega_{\mathrm{BZ}})\int_{\mathrm{BZ}}\mathrm d\boldsymbol k` と置き換えられ、
単位胞あたりの和は

.. math::
   :label: kps-integral

   \bar A=\frac{1}{\Omega_\mathrm{BZ}}\int_\mathrm{BZ}A(\boldsymbol k)\,\mathrm d\boldsymbol k

となる。巨視的な結晶では :math:`N` が非常に大きいので、この置き換えが使える。数値計算で積分を有限個の波数の和で
近似するときの誤差は、「\ :ref:`kpoint_sampling`\ 」で扱う。

.. _density-of-states:

------------------------------------
状態数と状態密度（DOS）
------------------------------------

1バンド・1スピンについて、エネルギー :math:`E` 以下の状態が単位胞あたりにいくつあるかを :math:`n(E)` と書く。
バンドのエネルギーを :math:`\varepsilon(\boldsymbol k)` とすると、単位ステップ関数 :math:`\Theta(E-\varepsilon(\boldsymbol k))` は
バンドのエネルギーが :math:`E` より低い波数には1、高い波数には0を与える。この関数を式\ :eq:`kps-integral`\ の
:math:`A(\boldsymbol k)` に選ぶと、求める状態数は

.. math::
   :label: state-count

   n(E)=\frac{1}{\Omega_{\mathrm{BZ}}}
        \int_{\mathrm{BZ}}\Theta(E-\varepsilon(\boldsymbol k))\,\mathrm d\boldsymbol k

となる。:math:`E` がバンド上端を超えると、すべての波数で被積分関数は1になり、積分は :math:`\Omega_{\mathrm{BZ}}` に等しい。
したがって単位胞あたりの状態数は1である。結晶全体では、1本のバンドに1スピンあたり
:math:`N` 個の状態があり、これは\ :ref:`独立な波数の個数<pbc-wavevector-count>`\ に等しい。

状態密度（density of states, DOS）は、単位エネルギー幅あたりの状態数である。
累積状態数 :math:`n(E)` を :math:`E` で微分すると、積分内のステップ関数の微分はディラックのデルタ関数 :math:`\delta` となり、

.. math::
   :label: rho(E)

   \rho(E)=\frac{\mathrm dn(E)}{\mathrm dE}
   =\frac{1}{\Omega_{\mathrm{BZ}}}
    \int_{\mathrm{BZ}}\delta(E-\varepsilon(\boldsymbol k))\,\mathrm d\boldsymbol k

を得る。式\ :eq:`rho(E)`\ は :math:`n(E)` と同じく1バンド・1スピン・単位胞あたりの規格化である。
複数のバンドやスピンを扱うときは、それぞれの状態密度を足す。

:numref:`fig-band-state-count-and-dos`\ は、1次元バンドにおける累積状態数 :math:`n(E)` （上段）と
状態密度 :math:`\rho(E)` （下段）の関係を示している。:math:`\rho(E)` は :math:`n(E)` の傾きなので、
累積状態数の曲線が急なエネルギー領域ほど状態密度が大きくなる。バンドの全状態を数え終えた上端より上では、
累積状態数は1で一定になり、状態密度はゼロになる。

.. figure:: images/band_state_count_and_dos.svg
   :name: fig-band-state-count-and-dos
   :alt: 一次元バンドの累積状態数がバンドの下端で0から増え、上端で1に達する。状態密度はバンドの両端の内側で大きく、外ではゼロ。
   :width: 100%
   :align: center

   一次元バンド :math:`\varepsilon(k)=\varepsilon_0-2t\cos ka`\ （最近接ホッピングだけのタイト・バインディング模型、
   式 :eq:`tb-band`）について、1スピン・単位胞あたりの累積状態数
   :math:`n(E)` とその傾き :math:`\rho(E)` を示す。縦の破線はバンド端で、
   下段の曲線はバンド端へ内側から近づくと発散する。

状態密度は「そのエネルギーに状態がいくつあるか」を表す量であり、そこから実際の電子数を求めるには、
各状態に電子が入る割合が必要になる。熱平衡では、エネルギー :math:`E` の1状態の平均占有数は\ :ref:`フェルミ–ディラック分布<fermi-dirac-distribution>` :math:`f(E)` で与えられる。
したがって、積 :math:`f(E)\rho(E)` が占有された状態の単位エネルギー幅あたりの数を表し、
これをエネルギーについて積分すると、同じ規格化（1バンド・1スピン・単位胞あたり）での電子数が得られる。

数値計算では、有限個の\ :ref:`k点のメッシュ<kpoint-meshes>`\ を使い、BZ積分を和で近似する。
状態密度を原子や軌道ごとに分けたものを\ :ref:`射影状態密度<projected-dos>`\ と呼ぶ。

.. _bandstructure-references:

------------------------------------
参考文献
------------------------------------

* MIT Materials Science, `Lecture 7 <https://wikis.mit.edu/confluence/display/MSEDG/Lecture%2B7>`_.

.. raw:: html

   <script src="../_static/js/bandstructure-redirects.js" defer></script>
